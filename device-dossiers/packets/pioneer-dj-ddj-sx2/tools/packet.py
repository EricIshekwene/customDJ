"""Pioneer DDJ-SX2 (2014) packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from types import SimpleNamespace

P = Packet("pioneer-dj-ddj-sx2", raw=os.environ.get("RAW", "/home/user/raw/pioneer-dj-ddj-sx2"), kit=KIT)
MAN, QS, SVC = "manual/DDJ-SX2_DRI1228A_manual.pdf", "manual/DDJ-SX2_DRH1272A_quickstart_manual.pdf", "service/ddjsx2.pdf"
for k, p, t in (
    ("M7", 7, "rear view drawing"),
    ("M8", 8, "front view drawing"),
    ("M10", 10, "deck from above"),
    ("M11", 11, "mixer from above"),
    ("M12", 12, "effect keys and jog display from above"),
):
    P.source(k, MAN, page=p, title=f"Operating instructions DRI1228A p.{p}: {t}", tag="drw", tol=0.2)
P.source("M13", MAN, page=13, title="Operating instructions DRI1228A p.13: what the keys do")
P.source("Q16", QS, page=16, title="Quick start guide DRH1272A p.16: specifications")
for k, p, t in (
    ("S1", 1, "exploded view, upper half"),
    ("S2", 2, "exploded view, lower half"),
    ("S3", 3, "parts list, first half"),
    ("S4", 4, "parts list, second half"),
):
    P.source(k, SVC, page=p, title=f"DDJ-SX2 spare parts sheet p.{p}: {t}", tag="drw", tol=0.4)
for k, f, t in (
    ("TOP", "photo/pioneerdj_ddj-sx2_1.png", "Maker picture, black unit from straight above, 4649 px"),
    ("ANG", "photo/pioneerdj_ddj-sx2_2.png", "Maker picture, three-quarter view with the right end, 4934 px"),
    ("FRONT", "photo/pioneerdj_ddj-sx2_3.png", "Maker picture, front wall straight on, 3191 px"),
    ("REAR", "photo/pioneerdj_ddj-sx2_4.png", "Maker picture, rear wall straight on, 3189 px"),
    ("ANG2", "photo/pioneerdj_ddj-sx2_5.webp", "Maker picture, strong three-quarter view, 4723 px"),
    (
        "CTEMPO",
        "photo/microcms-assets_062E6942-8976-4283-BAE8-1C2091BCE75A.jpg",
        "Maker close-up: KEY LOCK, SLIP and the tempo slider",
    ),
    ("CREAR", "photo/microcms-assets_09395B57-334A-43FE-A363-46E1575A0BCF.jpg", "Maker close-up: outputs at the rear"),
    ("CFRONT", "photo/microcms-assets_312328C1-682D-4981-B374-A6A494B39BAF.jpg", "Maker close-up: left end of the front wall"),
    ("CFLIP", "photo/microcms-assets_4A837CD7-EA50-44A6-B052-7C02BACD51A1.jpg", "Maker close-up: FLIP group and loop keys"),
    ("CFADER", "photo/microcms-assets_5BF29A9A-EC2F-45FD-B0CF-6093B29579D2.jpg", "Maker close-up: channel faders and jog"),
    ("CMIX", "photo/microcms-assets_7B12E425-E4CA-4819-9591-C9D34258DE7A.jpg", "Maker close-up: mixer knobs"),
    ("CJOG", "photo/microcms-assets_B54C6E0A-FFDB-4D03-8071-A9E132DB9198.jpg", "Maker close-up: jog wheel"),
    ("CPAD", "photo/microcms-assets_E5676F04-C99F-4EC1-B218-5A265389E32A.jpg", "Maker close-up: pads and pad mode keys"),
    ("GOLD", "photo/microcms-assets_761029C0-B53C-46FE-BAEB-A846811DF378.jpg", "Maker picture of the gold DDJ-SX2-N"),
    ("SHERO", "photo/sera_pioneer-ddj-sx2-hero-shot-xl.jpg", "Serato hardware page: three-quarter view"),
    ("SANGLE", "photo/sera_pioneer-ddj-sx2-top-down-angle-xl.jpg", "Serato hardware page: high front view"),
    ("SREAR", "photo/sera_pioneer-ddj-sx2-reverse-xl.jpg", "Serato hardware page: rear view"),
    ("SFRONT", "photo/sera_pioneer-ddj-sx2-front-xl.jpg", "Serato hardware page: front wall"),
    ("STOP", "photo/sera_pioneer-dj-ddj-sx2-top-down-xl.jpg", "Serato hardware page: from above"),
    ("DTOP", "photo/djworx_DDJ-SX2_top_high.jpg", "News photo: from above"),
    ("DANG", "photo/djworx_DDJ-SX2_angle_high.jpg", "News photo: three-quarter view"),
    ("DFRONT", "photo/djworx_DDJ-SX2_front_high.jpg", "News photo: front"),
    ("DREAR", "photo/djworx_DDJ-SX2_rear_high.jpg", "News photo: rear"),
    ("RWHOLE", "photo/bonedo_01_Pioneer_DDJ-SX_2_Teaser-2048x1204.jpg", "Review photo: whole real unit"),
    ("RREAR", "photo/bonedo_03_Pioneer_DDJ_SX_2_Backpanel-2048x1205.jpg", "Review photo: rear wall of a real unit"),
    ("RFRONT", "photo/bonedo_04_Pioneer_DDJ-SX2_Frontpanel-2048x1205.jpg", "Review photo: front wall of a real unit"),
    (
        "RJOG",
        "photo/bonedo_10_Pioneer_DDJSX2_Jogwheel-2048x1205.jpg",
        "Review photo: jog wheel, deck keys and keys of the right deck",
    ),
    ("RDARK", "photo/bonedo_11_Pioneer_DDJSX2_Jogwheel_dunkel-2048x1205.jpg", "Review photo: jog wheel lit in the dark"),
    (
        "RFLIP",
        "photo/bonedo_15_Pioneer_DDJSX2_Flip_Mode-2048x1205.jpg",
        "Review photo: FLIP keys, clear jog ring, unlit pads and keys",
    ),
    ("RMIX", "photo/bonedo_16_Pioneer_DDJ-SX_2_Standalone_Mixer-2048x1205.jpg", "Review photo: mixer of a real unit"),
    ("RCURVE", "photo/bonedo_17_Pioneer_DDJ-SX_2_Curve_Control-2048x1365.jpg", "Review photo: CROSS FADER CURVE knob popped out"),
    ("UTOP", "photo/yimg_i-img1200x1200-17976632049191b3v0zi34.jpg", "Used unit in daylight: from above, lights off"),
    ("UFRONT", "photo/yimg_i-img1200x1200-17976632053547nyxrn234.jpg", "Used unit: front wall"),
    ("UEND", "photo/yimg_i-img1200x1200-17976632056181fqwl2534.jpg", "Used unit: right end"),
    ("UBACK", "photo/yimg_i-img1200x1200-17976632060997gvxssu34.jpg", "Used unit: from behind with the left end"),
    ("UU", "photo/yimg_i-img1200x1200-17976632066456ilehut34.jpg", "Used unit: the whole underside"),
    ("UTEXT", "photo/yimg_i-img1080x1080-17976632050168cdclu534.jpg", "Used unit: words and label on the underside"),
    ("UEDGE", "photo/yimg_i-img1080x1080-179766320504277cmhws34.jpg", "Used unit: edges and LOAD keys"),
    ("UJACK", "photo/yimg_i-img1080x1080-17976632051023zujpga34.jpg", "Used unit: sockets of the rear wall"),
):
    P.source(k, f, title=t)
# pictures of the sister unit DDJ-SX: used only for pieces that carry the same maker part number in both parts lists, or the same shape in both manuals (checked shape by shape, 0.35 mm)
for k, u, t in (
    (
        "xANG2",
        "https://www.pioneerdj.com/product-images/1332/8c3068b0-0fbd-4b96-8cdf-cb9dc67616cb/ddj-sx_5.webp",
        "Sister unit DDJ-SX: Maker photo, strong three-quarter view, 5127 px",
    ),
    (
        "xCFX",
        "https://images.microcms-assets.io/assets/3b9e29ce734e49babfedb3f8d1e728e3/d85281e31d2842ea97c5c6115032bd7a/C307CAFD-429A-4554-BC88-965AA3B00F41.jpg",
        "Sister unit DDJ-SX: Maker close-up: effect knobs, ON keys and the needle strip",
    ),
    (
        "xHIGH",
        "https://www.pioneerdj.com/product-images/1330/6a70d880-f1be-445e-925c-c9fc87615b12/ddj-sx_3.png",
        "Sister unit DDJ-SX: Maker photo, high front view, 4200 px",
    ),
    (
        "xIN1",
        "https://i45.servimg.com/u/f45/15/55/91/00/img_2712.jpg",
        "Sister unit DDJ-SX: Opened unit: top sheet lifted off in one piece",
    ),
    (
        "xIN2",
        "https://i45.servimg.com/u/f45/15/55/91/00/img_2713.jpg",
        "Sister unit DDJ-SX: Opened unit: frame without the sheet, shafts, pads, jogs",
    ),
    (
        "xIN3",
        "https://i45.servimg.com/u/f45/15/55/91/00/img_2714.jpg",
        "Sister unit DDJ-SX: Opened unit: bay of the crossfader, fader stems",
    ),
    (
        "xIN4",
        "https://i45.servimg.com/u/f45/15/55/91/00/img_2715.jpg",
        "Sister unit DDJ-SX: Opened unit from below, bottom case off",
    ),
    ("xIN5", "https://i45.servimg.com/u/f45/15/55/91/00/img_2718.jpg", "Sister unit DDJ-SX: Jog wheel from below"),
    (
        "xLEND",
        "https://img.kleinanzeigen.de/api/v1/prod-ads/images/4d/4def2b0a-5357-4b4e-9b78-fdfe83afc2d8?rule=$_59.JPG",
        "Sister unit DDJ-SX: Used white unit: left end",
    ),
    (
        "xLENDB",
        "https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2012/12/Pioneer_DDJ-SX_1_Intro.jpg",
        "Sister unit DDJ-SX: Review photo: whole left end and front wall",
    ),
    (
        "xRDECK",
        "https://djtechtools.com/wp-content/uploads/2012/11/ddj-sx-decks.jpg",
        "Sister unit DDJ-SX: Review photo: jog, deck keys, SHIFT, SYNC, CUE",
    ),
    (
        "xREAR",
        "https://www.pioneerdj.com/product-images/1331/d75cb457-afc8-40b6-a52a-cbb19ea02ff0/ddj-sx_4.png",
        "Sister unit DDJ-SX: Maker photo, rear wall straight on, 4997 px",
    ),
    (
        "xRFX",
        "https://djtechtools.com/wp-content/uploads/2012/11/pioneer-ddj-sx-effects-section.jpg",
        "Sister unit DDJ-SX: Review photo: effect section and chrome jog ring",
    ),
    (
        "xRLOAD",
        "https://djtechtools.com/wp-content/uploads/2012/11/ddj-sx-loading-section.jpg",
        "Sister unit DDJ-SX: Review photo: browse knob, BACK, LOAD PREPARE",
    ),
    (
        "xRLOOP",
        "https://djworx.com/wp-content/uploads/2013/03/ddj-sx_19.jpg",
        "Sister unit DDJ-SX: Review photo: loop keys lit and unlit, shiny bridges",
    ),
    (
        "xRPHONES",
        "https://djtechtools.com/wp-content/uploads/2012/11/booth-headphones-ddj-sx.jpg",
        "Sister unit DDJ-SX: Review photo: booth and headphones knobs",
    ),
    (
        "xTOP",
        "https://www.pioneerdj.com/product-images/1328/347a7ba2-da71-4bad-bbc5-2cdf99bb035e/ddj-sx_1.png",
        "Sister unit DDJ-SX: Maker photo, black unit from straight above, 5513 px",
    ),
    (
        "xUA",
        "https://img.kleinanzeigen.de/api/v1/prod-ads/images/6e/6e287d0c-7d34-4b78-8e66-d0380a3f7a93?rule=$_59.JPG",
        "Sister unit DDJ-SX: Used white unit: the whole underside",
    ),
    (
        "xUB",
        "https://img.kleinanzeigen.de/api/v1/prod-ads/images/0a/0ada725e-0517-4b83-9d9f-1419a4b158d3?rule=$_59.JPG",
        "Sister unit DDJ-SX: Used white unit: underside and rear wall",
    ),
    (
        "xWANG",
        "https://www.pioneerdj.com/product-images/199/0f93653a-3783-495a-8532-2b3f9e39fe45/ddj-sx-w_2.png",
        "Sister unit DDJ-SX: Maker photo of the white DDJ-SX-W, three-quarter view with the right end",
    ),
    (
        "xWFRONT",
        "https://www.pioneerdj.com/product-images/200/9e3bbd40-4b18-48e7-b708-244ba199e92b/ddj-sx-w_3.png",
        "Sister unit DDJ-SX: Maker photo of the white DDJ-SX-W, front wall straight on, 4996 px",
    ),
    (
        "xWHIGH",
        "https://www.pioneerdj.com/product-images/203/2511dbba-bf22-463b-9e04-1691f5d5b878/ddj-sx-w_6.png",
        "Sister unit DDJ-SX: Maker photo of the white DDJ-SX-W, high front view",
    ),
    (
        "xWREAR",
        "https://www.pioneerdj.com/product-images/201/c4c10f02-30c6-4b48-a2ca-77af8b4e0994/ddj-sx-w_4.png",
        "Sister unit DDJ-SX: Maker photo of the white DDJ-SX-W, rear wall straight on, 4997 px",
    ),
    (
        "xWSIDE",
        "https://www.pioneerdj.com/product-images/202/a788d9bf-8ec5-4f4e-8e71-db8147c97787/ddj-sx-w_5.png",
        "Sister unit DDJ-SX: Maker photo of the white DDJ-SX-W from the right, with the right end",
    ),
    (
        "xX3",
        "https://instrumentalparts.com/content/pdf/DDJSX.pdf",
        "Sister unit DDJ-SX: DDJ-SX spare parts sheet p.3: exploded view, upper half",
    ),
    (
        "xX4",
        "https://instrumentalparts.com/content/pdf/DDJSX.pdf",
        "Sister unit DDJ-SX: DDJ-SX spare parts sheet p.4: exploded view, lower half",
    ),
):
    P.source(k, url=u, title=t)
T, X, F, R = (
    P.drawing("work/deck.json", "M10"),
    P.drawing("work/mixer.json", "M11"),
    P.drawing("work/front.json", "M8"),
    P.drawing("work/rear.json", "M7"),
)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(664, "Q16"), drw(340.0, "M10", "case outline; the same in both plan drawings", 0.4)
H, FOOT = drw(50.0, "M7", "top face line F44; 50.05 on the front drawing", 0.15), drw(
    2.04, "M8", "lower edge of the case, F9", 0.15
)
DX = drw(
    431.57,
    "M10+xTOP",
    "the right deck is the left deck moved: 50 printed fields on the photo agree within 0.15 mm on average",
    0.1,
)
Z = lambda v, how, tol=0.2: drw(v, "M8+M7", how, tol)  # a height above the top face, read in the elevations
AW = lambda v, how, tol=0.3: photo(v, "xWREAR+xREAR", how, tol)
AF = lambda v, how, tol=0.3: photo(v, "xWFRONT", how, tol)
BLACK, WHITE, GREY = "#262627", "#e4e4e4", "#a9a9a8"
RED, BLUE, KEYW = "#ff2e35", "#00b4ff", "#f4f8ff"


def fillet(poly, step=15):
    """corner points [x, z, radius] -> the outline with its round corners"""
    out, n = [], len(poly)
    for i, (x, z, r) in enumerate(poly):
        a, b = poly[i - 1], poly[(i + 1) % n]
        u, v = [(a[0] - x), (a[1] - z)], [(b[0] - x), (b[1] - z)]
        lu, lv = math.hypot(*u), math.hypot(*v)
        u, v = [q / lu for q in u], [q / lv for q in v]
        ang = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1])))
        if r < 0.01 or ang > math.pi - 1e-3:
            out.append([round(x, 2), round(z, 2)])
            continue
        t = r / math.tan(ang / 2)
        m = [u[0] + v[0], u[1] + v[1]]
        lm = math.hypot(*m)
        c = [x + m[0] / lm * r / math.sin(ang / 2), z + m[1] / lm * r / math.sin(ang / 2)]
        p, q = [x + u[0] * t, z + u[1] * t], [x + v[0] * t, z + v[1] * t]
        a0, a1 = math.atan2(p[1] - c[1], p[0] - c[0]), math.atan2(q[1] - c[1], q[0] - c[0])
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        k = max(2, round(abs(math.degrees(d)) / step))
        out += [
            [round(c[0] + r * math.cos(a0 + d * j / k), 2), round(c[1] + r * math.sin(a0 + d * j / k), 2)] for j in range(k + 1)
        ]
    return out


def inside(poly, t):
    """the same corners moved inward by t (points run clockwise seen from the front, z up)"""
    n, out = len(poly), []
    line = lambda a, b: (lambda dx, dz, L: (a[0] + dz / L * t, a[1] - dx / L * t, dx, dz))(
        b[0] - a[0], b[1] - a[1], math.hypot(b[0] - a[0], b[1] - a[1])
    )
    for i in range(n):
        x1, z1, dx1, dz1 = line(poly[i - 1], poly[i])
        x2, z2, dx2, dz2 = line(poly[i], poly[(i + 1) % n])
        det = dx1 * dz2 - dz1 * dx2
        if abs(det) < 1e-6:
            out.append([x2, z2, poly[i][2]])
            continue
        s = ((x2 - x1) * dz2 - (z2 - z1) * dx2) / det
        out.append([x1 + dx1 * s, z1 + dz1 * s, max(0, poly[i][2] - t)])
    return out


HW = 332.0  # half of the width: outlines below are centred on x
half = [[-HW + 1.03, 50.0, 3.0], [-HW, 21.55, 0], [-HW, 18.07, 5.0], [-HW + 25.10, 2.04, 10.0]]
CASE = half[::-1] + [[-x, z, r] for x, z, r in half]  # clockwise seen from the front, starting at the lower left
CASE = [CASE[i] for i in (0, 1, 2, 3, 4, 5, 6, 7)]
own = lambda pts: [[round(x, 2), round(z - 2.04, 2)] for x, z in pts]  # heights from the underside of the case
wall = lambda f: own([[x - HW, z] for x, z in R[f].pts])
SINK = photo(
    1.5,
    "xWANG+xWHIGH",
    "same case as the DDJ-SX: the print of its front sheet lies at y 338.5 on the solved pictures (337.8 to 338.7 on six of them)",
    0.35,
)
RIMF, RIMR = drw(2.02, "M10", "line at y 337.98 to the front edge 340.0", 0.15), drw(
    2.30, "M10", "rear edge to the first line at y 2.30", 0.15
)
SHEET = drw(1.0, "M8", "second line inside the outline, F34 and F56", 0.15)

P.identity = dict(
    brand="Pioneer",
    model="DDJ-SX2",
    maker="Pioneer Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=4,
    year_released=pub(2014, "Q16", "printed (c) 2014 in the manual"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black DDJ-SX2", "gold DDJ-SX2-N"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.6, "xTOP", "corners seen from above", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=pub(353.4, "Q16", "with the cord hook at the rear (6.3) and the two front knobs popped out (7.0)"),
        height_mm=pub(70.4, "Q16", "desk to the pointer of the tall knobs"),
        weight_kg=pub(5.8, "Q16"),
    ),
    measured=dict(
        case_depth_mm=D,
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=drw(70.40, "M7+M8", "desk to the pointer of the HI, MID, LOW and FX knobs", 0.1),
        end_shape=dict(
            top_radius_mm=drw(3.0, "M7", "F184", 0.2),
            lean_mm=drw(0.93, "M7", "the end leans out by this much from z 47.15 to z 21.55", 0.1),
            cut_start_z_mm=drw(16.57, "M7", "F184", 0.2),
            cut_run_mm=drw(25.1, "M7", "F184", 0.3),
            cut_low_radius_mm=drw(10, "M7", "F184", 0.5),
        ),
        wall_panel=dict(
            x0_mm=drw(4.70, "M7", "F57", 0.15),
            x1_mm=drw(659.30, "M7", "F57", 0.15),
            z0_mm=drw(6.71, "M7", "F57", 0.15),
            z1_mm=drw(45.29, "M7", "F57", 0.15),
            sunk_mm=SINK,
        ),
    ),
    feet=dict(
        count=6,
        shape="flat rubber mats with round ends, 25.1 x 8.1 mm, each in a shallow recess 26.6 x 9.8 mm",
        centres_mm=[[54.05, 27.4], [331.95, 27.4], [609.95, 27.4], [54.05, 313.4], [331.95, 313.4], [609.95, 313.4]],
        note="x from the front drawing, the two rows from the solved underside photo of this unit and two of the DDJ-SX; stuck on by hand, up to 1 mm off",
    ),
    underside=dict(
        shape="plain black plastic base, 335.7 mm deep, let in between the front and the rear frame; seams at y 2.30 and 337.98",
        screws=21,
        printed="block diagram, words, approval lines: see bottom_panel",
        serial_label_centre_mm=[60.8, 158.5],
        src="UU",
    ),
    engine=dict(
        body_color="#1a1a1b",
        face_color="#141415",
        top_color=BLACK,
        legend_color=WHITE,
        legend_dim_color=GREY,
        top_roughness=0.38,
        top_metalness=0.6,
    ),
)
P.materials = [
    dict(part="top sheet", material="metal, 1.0 mm", finish="black, brushed left to right", color=BLACK, src="xTOP"),
    dict(part="case", material="ABS (est)", finish="fine leather grain", color="#1a1a1b", src="xREAR"),
    dict(part="front and rear panel", material="printed sheet", finish="smooth, matt black", color="#141415", src="xREAR"),
    dict(part="jog plate", material="spun aluminium (est)", finish="circular hairlines, silver", color="#cfcfcf", src="xTOP"),
]
P.specs = dict(
    power="AC adapter, DC 5 V 3 A",
    audio="USB audio interface with line, phono and microphone inputs",
    weight_kg=5.8,
    jog="touch top with a round display in the hub",
    pads="16, velocity sensitive",
    software="Serato DJ",
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC IN, 5 V", count=1),
    dict(panel="rear", what="CD line inputs, RCA pairs (CH3, CH4)", count=2),
    dict(panel="rear", what="PHONO/LINE inputs, RCA pairs (CH1, CH2)", count=2),
    dict(panel="rear", what="MIC1, XLR and 6.35 mm combo jack", count=1),
    dict(panel="rear", what="MIC2, 6.35 mm jack", count=1),
    dict(panel="rear", what="MASTER OUT1, XLR", count=2),
    dict(panel="rear", what="MASTER OUT2, RCA pair", count=1),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm TRS jacks", count=2),
    dict(panel="front", what="HEADPHONES, 6.35 mm and 3.5 mm", count=2),
]
P.check("overall height: drawing, desk to the pointer of the tall knobs", 70.40, 70.4, "Q16", 0.3)
P.check("overall depth: case 340.0 + cord hook 6.3 + front knobs popped out 7.0", 340.0 + 6.30 + 6.96, 353.4, "Q16", 0.5)
P.check(
    "depth of the top on the straight-on picture, scaled by 45 printed tags of the drawing: between the outer edges of both rims (340.0 less 0.96 at each side)",
    338.3,
    338.08,
    "TOP",
    0.6,
)
P.check("height of the front view drawing, desk to the pointer of the tall knobs", 70.46, 70.4, "Q16", 0.3)
P.check("case bottom above the desk on the straight front picture", 2.1, 2.04, "FRONT", 0.4)

POSTS = (
    (32.6, 24.3),
    (146.3, 26.6),
    (270.7, 28.6),
    (393.2, 28.6),
    (517.5, 26.6),
    (631.4, 24.3),
    (37.6, 112.9),
    (193.7, 113.0),
    (469.9, 112.9),
    (626.4, 112.8),
    (331.9, 159.1),
    (41.4, 221.7),
    (189.6, 221.5),
    (474.1, 221.3),
    (622.4, 221.7),
    (273.7, 311.6),
    (390.3, 311.4),
    (41.8, 327.4),
    (189.5, 327.8),
    (474.8, 327.6),
    (622.1, 327.5),
)  # screw holes of the underside on the solved photo UU; the exploded view gives the same within 1 to 2 mm. Two rows differ from the DDJ-SX by up to 6 mm

# openings in the walls: outline in x (to the right on the plan), z (above the desk); each a little wider than its piece, which fills it
ring_ = lambda x, z, dia, n=40: [
    [round(x + dia / 2 * math.cos(2 * math.pi * i / n), 2), round(z + dia / 2 * math.sin(2 * math.pi * i / n), 2)]
    for i in range(n)
]


def oblong(x, z, w, h, r=0.5, k=4):
    return [
        [
            round(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / k)), 2),
            round(z + sz * (h / 2 - r) + r * math.sin(math.radians(a + 90 * i / k)), 2),
        ]
        for sx, sz, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(k + 1)
    ]


OPEN_F = (
    [ring_(115.9, 23.0, 11.5), ring_(141.0, 23.0, 12.0), ring_(206.8, 23.0, 23.1), ring_(457.5, 23.0, 23.1)]
    + [oblong(x, 21.55, 18.1, 13.7, 3.0) for x in (250.0, 291.0, 373.0, 414.0)]
    + [ring_(x, 21.14, 6.8) for x in (102.1, 332.07)]
)
OPEN_R = (
    [
        ring_(613.5, 19.8, 19.5),
        ring_(577.0, 19.8, 19.5),
        ring_(504.5, 18.9, 11.5),
        ring_(485.5, 18.9, 11.5),
        ring_(441.5, 18.9, 11.5),
        ring_(332.0, 18.9, 11.0),
        ring_(212.0, 27.1, 24.1),
        oblong(164.55, 23.8, 5.4, 9.3, 1.4),
        oblong(129.05, 18.0, 15.0, 13.9, 0.9),
        oblong(129.05, 25.9, 7.0, 5.0, 2.4),
        oblong(89.8, 19.0, 23.5, 18.1, 1.0),
        oblong(60.1, 17.95, 12.1, 14.1, 0.4),
    ]
    + [oblong(x, 19.9, 5.2, 7.9, 0.4) for x in (601.95, 565.45)]
    + [ring_(x + d, 18.9, 15.1) for x in (532.0, 414.0, 373.0, 291.0, 250.0) for d in (-7, 7)]
    + [oblong(x, 19.3, 9.0, 7.2, 0.1) for x in (532.0, 414.0, 373.0, 291.0, 250.0)]
    + [ring_(x, 14.52, 7.2) for x in (116.07, 230.89, 346.89, 461.97)]
)

# ---- case pieces ---------------------------------------------------------------------------------------------------------
slab = lambda poly, y0, y1, **k: dict(pts=own(fillet(poly)), d=round(y1 - y0, 2), at=[0, round((y0 + y1) / 2 - 170.0, 2), 0], **k)
MID = [CASE[0], CASE[1], [-HW, 21.3, 0], [-HW + 1.0, 21.3, 0], [-HW + 2.03, 49.0, 2.0]]
MID = MID + [[-x, z, r] for x, z, r in MID[::-1]]
P.part(
    "bottom_case",
    "Case (rear rim, front rim and the frame under the sheet)",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        front_rim_d=RIMF,
        rear_rim_d=RIMR,
        rim_edge_r=drw(1.0, "M10", "lines at y 0.96 and 339.02", 0.15),
        wall_panel_sink=SINK,
        end_top_r=drw(3.0, "M7", "F184", 0.2),
        end_low_r=drw(5.0, "M7", "F184", 0.4),
        base_r=drw(10, "M7", "F184", 0.5),
        room_under_sheet=est(6, "enough to make the openings look deep", 3),
        screw_well_dia=photo(7.8, "xUA+xUB+UU", "21 round holes", 0.5),
        screw_well_mouth_dia=photo(8.4, "xUA+xUB", "with the rounded edge", 0.5),
        screw_well_depth=drw(19, "xX4", "posts drawn 22.8 mm high, floor of the post about 2 mm", 3),
        hand_hollow_len=photo(
            107, "xUA", "y 111.2 to 218.2 at the outside, 123 to 206 inside, as drawn in the exploded view", 1.5
        ),
        foot_recess_w=photo(26.6, "xUA+xUB", "dark line round the mats", 0.5),
        foot_recess_d=photo(9.8, "xUA+xUB", "dark line round the mats", 0.5),
        foot_recess_deep=est(0.3, "shallow, the edge throws a thin shadow", 0.2),
        base_seam_rear_y=photo(2.3, "xUA+xUB", "dark line under the rear frame", 0.4),
        base_seam_front_y=photo(337.98, "xUA+xUB", "dark line under the front frame", 0.4),
        hand_hollow_deep=drw(27, "xX4", "inner wall, from the end", 3),
        hand_slot_w=photo(2.4, "UU", "three dark slots in the roof of each hollow", 0.6),
        hand_slot_len=photo(68.5, "UU", "y 136 to 204.5", 1.5),
        hand_slot_pitch=photo(5.0, "UU", "x 13.5, 18.5, 23.5", 0.4),
        hand_hollow_h=drw(18, "xX4", "roof above the desk", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[slab(MID, 2.30, 337.98)]
        + [
            dict(
                cut=True,
                rz=[[0, -1.0], [4.2, -1.0], [4.2, 0], [3.9, 0.5], [3.9, 18.5], [0, 18.5], [0, -1.0]],
                at=[round(x - HW, 2), round(y - 170.0, 2), 0],
            )
            for x, y in POSTS
        ]
        + [
            dict(
                cut=True,
                xy=[[s * 333.0, -59.0], [s * 304.8, -47.0], [s * 304.8, 36.3], [s * 333.0, 48.3]],
                h=17.0,
                at=[0, 0, -1.0],
            )
            for s in (-1, 1)
        ]
        + [dict(cut=True, box=[2.4, 68.5, 6.0], at=[s * (332.0 - x), 0.25, 14.9]) for s in (-1, 1) for x in (13.5, 18.5, 23.5)]
        + [
            dict(cut=True, xy=oblong(round(x - HW, 2), round(y - 170.0, 2), 26.6, 9.8, 4.9, 8), h=1.3, at=[0, 0, -1.0])
            for x in (54.05, 331.95, 609.95)
            for y in (27.4, 313.4)
        ]
        + [dict(cut=True, box=[612.0, 0.35, 0.9], at=[0, round(y - 170.0, 2), -0.4]) for y in (2.30, 337.98)]
        + [
            slab(CASE, 0.96, 2.30),
            slab(CASE, 337.98, 339.04),
            slab(inside(CASE, 0.12), 0.5, 0.96),
            slab(inside(CASE, 0.5), 0, 0.5),
            slab(inside(CASE, 0.12), 339.04, 339.5),
            slab(inside(CASE, 0.5), 339.5, 340.0),
            dict(cut=True, box=[655.5, 333.5, 8.0], at=[0, 0, 40.96]),
            dict(box=[655.4, 333.4, 0.3], at=[0, 0, 40.9], colour="#030303"),
            dict(cut=True, pts=wall("F178"), d=4, at=[0, round(-170 - 2 + float(SINK), 2), 0]),
            dict(cut=True, pts=wall("F178"), d=4, at=[0, round(170 + 2 - float(SINK), 2), 0]),
        ]
        + [dict(cut=True, pts=own([[x - HW, z] for x, z in q]), d=24, at=[0, -159.0, 0]) for q in OPEN_R]
        + [dict(cut=True, pts=own([[x - HW, z] for x, z in q]), d=24, at=[0, 159.0, 0]) for q in OPEN_F],
        what="front elevation of the case pulled along the depth; all heights from the underside",
        c="drw",
        src="M7+M8+M10",
        tol=0.2,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1a1a1b",
    finish="fine leather grain on the rims and walls",
    maker_part="705-SXMK2-1592",
    detail=[
        "A 2.0 mm rim of the case shows at the front and a 2.3 mm rim at the rear of the metal sheet; their outer edges are rounded 1 mm.",
        "Front and rear wall each carry a sunk, smooth, printed panel that follows the outline.",
        "Both lower ends are cut away in a slope with a hand hollow in it: about 105 mm long outside, 83 inside, 27 mm deep, its roof at 18 mm, ends leaning. Unlike the DDJ-SX its roof carries three long slots, 5 mm apart, y 136 to 204.5.",
        "21 screw posts rise from the bottom, in their own places on this model; seen from below they are deep round wells, 7.8 mm wide with a rounded edge, the screw head at the end.",
        "The base is a piece of its own between the front and the rear frame: thin seams at y 2.30 and 337.98.",
        "Six shallow recesses hold the foot mats.",
        "The underside carries a printed block diagram, words and approval lines: every place is in bottom_panel of dossier.json.",
        "A blind opening behind every socket, knob and switch of the walls (measured with those pieces).",
    ],
    refs=[
        ("M8", "front outline"),
        ("M7", "rear outline and wall panel"),
        ("S2", "bottom case from inside, posts and feet"),
        ("UU", "the whole underside"),
        ("UTEXT", "print on the underside"),
        ("UEND", "right end"),
        ("UBACK", "left end and rear wall"),
        ("ANG", "right end and front wall"),
        ("REAR", "rear wall"),
        ("FRONT", "front wall"),
        ("xIN2", "sister unit DDJ-SX, same piece: the frame without the metal sheet"),
        ("xIN4", "sister unit DDJ-SX, same piece: unit from below without the base"),
    ],
    build=[
        "Pull the front outline along the depth: full outline for the rims, 1.0 mm smaller under the sheet.",
        "Sink the front and rear wall panels.",
        "Round the outer edges of the rims by 1 mm.",
        "Cut the openings of the wall pieces, the two hand hollows, the 21 screw wells and the six foot recesses.",
        "Print the underside (bottom_panel), light grey on black, seen from below with the rear edge up.",
        "Fine leather grain on every plastic face outside the wall panels.",
    ],
    unknown=["wall thickness", "rounding inside the hand hollows"],
)
P.part(
    "top_cover",
    "Top cover: brushed metal sheet with every opening",
    "plate",
    dict(w=drw(656.18, "M8", "F56, flat part between the two bends", 0.2), d=D - RIMF - RIMR, h=SHEET),
    dims=dict(edge_line=photo(0.3, "xTOP", "bright line where the sheet meets the rim", 0.15)),
    look=dict(type="plate"),
    material="metal (est steel)",
    colour=BLACK,
    finish="brushed left to right, black, satin; white print",
    maker_part="703-SXMK2-1434",
    detail=[
        "One sheet with the two folded ends (piece cover_end).",
        "The brushing is fine: hairlines run along x.",
        "White on black; the second functions stand dark on light grey fields.",
    ],
    refs=[
        ("S1", "the sheet with all its holes"),
        ("M10", "outline and openings of the deck"),
        ("M11", "openings of the mixer"),
        ("TOP", "brushing and print"),
    ],
    build=[
        "Flat plate, 1.0 mm.",
        "Cut one opening for every piece from assembly.json.",
        "Brushed texture along x, then the print.",
        "Fold both ends down (cover_end).",
    ],
    unknown=["kind of metal"],
)
arc = lambda r, z0=50.0: [
    [round(-HW + 3.95 - r * math.sin(math.radians(a)) + 0, 2), round(47.0 + r * math.cos(math.radians(a)), 2)]
    for a in (0, 15, 30, 45, 60, 75, 88)
]
END = arc(3.0) + [[-HW, 21.55], [-HW + 1.0, 21.55]] + arc(2.0)[::-1]
xm = (min(q[0] for q in END) + max(q[0] for q in END)) / 2
P.part(
    "cover_end",
    "Top cover, end folded down",
    "panel",
    dict(
        w=drw(3.95, "M7", "F184, bend and lean together", 0.15),
        d=D - RIMF - RIMR,
        h=drw(
            28.45,
            "M7",
            "from the top face to z 21.55, where the leaning line of the end stops; the dark line under the sheet lies at 22.0 on the mean of three solved pictures",
            0.8,
        ),
    ),
    dims=dict(sheet=SHEET, bend_r=drw(3.0, "M7", "F184", 0.2)),
    profile=dict(kind="outline_xz", pts=[[round(x - xm, 2), round(z - 21.55, 2)] for x, z in END], c="drw", src="M7", tol=0.2),
    look=dict(type="plate"),
    material="metal (est steel)",
    colour=BLACK,
    finish="brushed, black, satin",
    maker_part="703-SXMK2-1434",
    detail=["One sheet with the top cover: no seam at the bend."],
    refs=[
        ("M7", "end outline"),
        ("S1", "the sheet with its folded ends"),
        ("xWANG", "sister unit DDJ-SX, same piece: right end"),
    ],
    build=[
        "Bend the sheet by 3.0 mm outer radius, then straight down, leaning out by 0.93 mm.",
        "Join it to the top cover without a seam.",
    ],
    unknown=["exact lower edge of the fold"],
)
for side, f, n in (("front", "F178", "705-SXMK2-1592"), ("rear", "F178", "705-SXMK2-1592")):
    q = R[f]
    P.part(
        f"{side}_panel",
        f"Printed {side} panel sheet",
        "panel",
        dict(w=q.w, d=est(0.4, "usual printed plastic sheet", 0.2), h=q.h),
        dims=dict(gap_to_step=drw(1.8, "M7", "F178 to F57", 0.2)),
        profile=dict(
            kind="solids",
            solids=[dict(pts=[[round(x - HW, 2), round(z - 8.50, 2)] for x, z in simplify(q.pts, 0.03)], d=0.4, at=[0, 0, 0])]
            + [
                dict(cut=True, pts=[[round(x - HW, 2), round(z - 8.50, 2)] for x, z in o], d=2, at=[0, 0, 0])
                for o in (OPEN_F if side == "front" else OPEN_R)
            ],
            c="drw",
            src="M7+M8+xWFRONT+xWREAR",
            tol=0.2,
        ),
        look=dict(type="plate"),
        material="printed plastic sheet (est)",
        colour="#141415",
        finish="smooth, half gloss: it mirrors bright things softly; white print",
        maker_part=n,
        refs=[
            ("M8" if side == "front" else "M7", "sheet outline"),
            ("FRONT" if side == "front" else "xWREAR", "sheet straight on"),
            ("S2", "the sheet in the exploded view"),
        ]
        + (
            [("RFRONT", "sheet on a real unit"), ("RCURVE", "right half close up")]
            if side == "front"
            else [("RREAR", "sheet on a real unit"), ("UJACK", "sockets of a real unit"), ("DREAR", "rear wall")]
        ),
        build=["Flat sheet in the sunk wall panel.", "Cut the openings of the sockets, knobs and switches.", "White print."],
        unknown=["thickness"],
    )
P.part(
    "foot",
    "Rubber foot mat",
    "foot",
    dict(
        w=drw(25.1, "M8", "foot in the front drawing", 0.5),
        d=drw(8.1, "xX4", "width of the mat in the exploded view; 8.0 on the underside photos", 0.4),
        h=drw(2.34, "M8", "2.04 below the case, F9, and about 0.3 in its recess", 0.3),
        corner_r=drw(4.0, "xX4", "round ends", 0.5),
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0e0e0e",
    finish="matt",
    maker_part="612-S1-445",
    detail=["Six flat mats with half-round ends, long side left to right."],
    refs=[
        ("S2", "six mats"),
        ("M8", "three across, 25.1 mm wide"),
        ("UU", "all six mats from below"),
        ("FRONT", "feet from the front"),
        dict(
            source="spare part",
            url="https://instrumentalparts.com/foot-mat/",
            shows="spare part 612-S1-445: foot mat, shop page without a picture",
        ),
    ],
    build=["Flat rounded slab, 0.4 mm edge radius."],
    unknown=["draft of the sides"],
)


# ---- plates let into the sheet -------------------------------------------------------------------------------------------
def rr(w, d, r, cx=0.0, cy=0.0, k=6):
    return [
        [
            round(cx + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / k)), 2),
            round(cy + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / k)), 2),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(k + 1)
    ]


circ = lambda dia, cx=0.0, cy=0.0, n=48: [
    [round(cx + dia / 2 * math.cos(2 * math.pi * i / n), 2), round(cy + dia / 2 * math.sin(2 * math.pi * i / n), 2)]
    for i in range(n)
]
q = T["F208"]
pw, pd = photo(19.9, "xTOP", "grey plate inside the dark gap", 0.2), photo(59.8, "xTOP", "grey plate inside the dark gap", 0.2)
P.part(
    "deck_plate",
    "Gloss plate under the deck keys",
    "panel",
    dict(w=pw, d=pd, h=est(1.5, "plate let into the sheet", 0.7), corner_r=photo(5.0, "TOP", "corner of the plate", 0.3)),
    dims=dict(
        opening_w=q.w,
        opening_d=q.h,
        opening_corner_r=q.r,
        key_hole_dia=est(11.6, "the keys fill their holes: no gap shows on the close pictures", 0.3),
        printed_ring_outer_dia=T["F209"].dia,
        printed_ring_inner_dia=T["F8"].dia,
    ),
    profile=dict(
        kind="xy", xy=rr(19.9, 59.8, 5.0), holes=[circ(11.6, 0, -19.0), circ(11.6, 0, 19.0)], c="drw", src="M10+TOP", tol=0.2
    ),
    look=dict(type="plate"),
    material="plastic sheet (est)",
    colour="#0c0c0d",
    finish="gloss black: it mirrors the room",
    maker_part="705-SXMK2-1592",
    detail=[
        "A dark gap 0.35 mm wide runs round it.",
        "Two round keys stand in it; the word DECK in a thin ring between them is only printed. There is no DUAL DECK key on this model: DUAL is printed beside the plate, with a bracket to both keys.",
    ],
    refs=[
        ("M10", "outline F208 and both keys"),
        ("TOP", "plate from above"),
        ("S1", "the deck in the exploded view"),
        ("RJOG", "plate on a real unit"),
        ("UTOP", "plate in daylight"),
    ],
    build=["Rounded plate with two round holes.", "Lies in its opening, level with the sheet.", "White ring and DECK are print."],
    unknown=["true thickness"],
)
q = X["F226"]
P.part(
    "fader_plate",
    "Crossfader plate",
    "plate",
    dict(w=q.w - 0.5, d=q.h - 0.5, h=SHEET, corner_r=photo(1.0, "xTOP", "rear corners", 0.3)),
    dims=dict(
        opening_w=q.w,
        opening_d=q.h,
        opening_corner_r=photo(1.2, "xTOP", "rear corners", 0.3),
        slot_w=X["F760"].w,
        slot_d=X["F760"].h,
    ),
    profile=dict(kind="xy", xy=rr(122.16, 34.07, 1.0), holes=[rr(52.0, 3.0, 0.3, 0.06, -0.22)], c="drw", src="M11", tol=0.2),
    look=dict(type="plate"),
    material="metal (est), as the sheet",
    colour=BLACK,
    finish="brushed left to right, black",
    detail=[
        "Held by two screws; taken off to change the crossfader.",
        "A narrow dark gap runs round it; the front edge lies at the case rim.",
    ],
    refs=[("M11", "outline F226, slot and lines"), ("S1", "plate over the crossfader"), ("TOP", "plate from above")],
    build=["Rounded plate with the crossfader slot.", "Level with the sheet, 0.25 mm gap round it."],
    unknown=["thickness"],
)
q, u, v = T["F222"], T["F223"], T["F220"]
STRIP = photo(-2.4, "xTOP", "the marks lie 0.6 mm nearer to the middle of the picture on both decks", 0.8)
SY0, SY1 = photo(60.5, "xTOP", "rear edge of the panel", 0.2), photo(70.2, "xTOP", "foot of the front slope", 0.2)
ST = float(STRIP)
wedge = lambda n, long, x, y, turn: dict(
    pts=[[0, ST - 0.6], [-n, ST - 0.6], [-n, ST], [-0.35, 0.05], [0, 0.1]], d=long, at=[x, y, 0], turn=turn
)
hx, y0, y1 = 72.10, 57.85 - 66.40, 74.95 - 66.40  # half length, rear and front edge from the middle of the opening
P.part(
    "strip_tray",
    "Tray of the needle search strip",
    "bezel",
    dict(w=q.w, d=q.h, h=est(0.1, "its edge is level with the sheet", 0.15), corner_r=q.r),
    dims=dict(
        opening_w=q.w,
        opening_d=q.h,
        opening_corner_r=q.r,
        inner_w=u.w,
        inner_d=u.h,
        rear_wall=photo(2.65, "xTOP", "y 57.85 to 60.5", 0.25),
        front_slope=photo(4.75, "xTOP", "y 70.2 to 74.95", 0.25),
        end_wall=drw(3.0, "M10", "F222 to F220", 0.15),
        floor_below_top_face=-STRIP,
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[
            wedge(2.65, 144.2, 0, y0, 270),
            wedge(4.75, 144.2, 0, y1, 90),
            wedge(3.0, 17.1, hx, 0, 0),
            wedge(3.0, 17.1, -hx, 0, 180),
        ],
        c="photo",
        src="M10+xTOP",
        tol=0.4,
    ),
    material="black plastic (est ABS)",
    colour="#0f0f10",
    finish="satin; the front slope catches the light",
    refs=[
        ("M10", "plan F222, F223"),
        ("xCFX", "sister unit DDJ-SX, same piece: strip close up"),
        ("xRFX", "sister unit DDJ-SX, same piece: strip on a real unit"),
        ("TOP", "tray from above"),
    ],
    build=["Rounded opening in the sheet.", "Four sloping walls down to the panel; the front one is the widest."],
    unknown=["whether the panel leans"],
)
P.part(
    "needle_strip",
    "Needle search strip, touch panel",
    "strip",
    dict(w=v.w, d=SY1 - SY0, h=est(1.0, "touch panel", 0.5), corner_r=photo(1.0, "xTOP", "corners of the panel", 0.4)),
    dims=dict(
        below_top_face=-STRIP,
        drawn_d=v.h,
        tick_count=drw(31, "M10", "shapes counted", 0),
        tick_pitch=drw(3.913, "M10", "the 31 marks", 0.02),
    ),
    look=dict(type="touch_strip"),
    material="printed sheet over a touch sensor",
    colour="#2f2f30",
    finish="fine matt grain; white marks",
    maker_part="705-SXMK2-1592",
    detail=[
        "31 white lines between two white wedges.",
        "The drawing shows it 10.5 mm deep; from above 9.7 mm of it can be seen in front of the front slope.",
    ],
    refs=[
        ("M10", "panel and marks"),
        ("TOP", "strip from above"),
        ("xCFX", "sister unit DDJ-SX, same piece: strip close up"),
        ("xRFX", "sister unit DDJ-SX, same piece: strip on a real unit"),
    ],
    build=["Flat panel at the bottom of the tray with the white marks."],
    unknown=["slope of the panel"],
)


# ---- knobs ---------------------------------------------------------------------------------------------------------------
def fluted(rz, r0, z0, r1, z1, dia, turn=0.0, n=12, colour="#0b0b0c", skip=(), top=None):
    """turned body, n round grooves (their floor at radius r0 at height z0 and r1 at z1), disc on top"""
    L = math.hypot(r1 - r0, z1 - z0)
    s = [dict(rz=rz, colour=colour)]
    for i in range(n):
        if i in skip:
            continue
        a = math.radians(turn + 360 / n * i)
        q = r0 + dia / 2
        s.append(
            dict(
                cut=True,
                cyl=[dia, round(L + 3, 2)],
                at=[round(q * math.sin(a), 3), round(-q * math.cos(a), 3), z0],
                axis=[round((r1 - r0) / L * math.sin(a), 4), round(-(r1 - r0) / L * math.cos(a), 4), round((z1 - z0) / L, 4)],
            )
        )
    return s + ([top] if top else [])


rib = lambda pts, w=1.2: dict(pts=[[round(-a, 2), b] for a, b in pts], d=w, at=[0, 0, 0], turn=90, colour="#f2f2f2")
SKIRT = [[0, 1.2], [8.0, 1.2], [7.98, 2.39], [6.78, 3.0]]
BODY = [[6.68, 4.0], [6.51, 5.0], [6.41, 6.0], [6.26, 8.0], [6.12, 10.0], [5.99, 12.0], [5.88, 14.0]]
kd = lambda **k: dict(
    dict(
        shaft_dia=AW(5.9, "shaft between knob and sheet", 0.15),
        skirt_bottom_h=Z(1.2, "F1011"),
        skirt_h=Z(2.39, "F1011"),
        groove_count=drw(12, "M10", "one every 30 degrees", 0),
        groove_w=drw(2.05, "M10", "F2072", 0.15),
        groove_start_h=Z(4.15, "F1008"),
        pointer_w=drw(1.2, "M10", "F2125", 0.1),
    ),
    **k,
)
KREF = [("S1", "knobs in the exploded view"), ("REAR", "knob from the side")]
P.part(
    "knob",
    "Tall rotary knob (FX 1 to 3, HI, MID, LOW)",
    "knob",
    dict(
        dia=drw(12.24, "M7", "F1246 at 10 mm height", 0.15),
        skirt_dia=T["F2130"].w,
        h=Z(19.89, "F924 and F2476"),
        top_dia=drw(10.2, "M7+M8", "flat top", 0.15),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2a2a2a", body_color="#0b0b0c", ribs=12),
    dims=kd(
        pointer_rises_above_cap=Z(0.5, "F924, 20.38 to 19.88", 0.1),
        pointer_len_on_top=T["F2125"].h,
        body_dia_bottom=drw(13.5, "M7", "F1032", 0.15),
        body_dia_top=drw(11.24, "M8", "F1772 at 19.4 mm", 0.1),
        groove_depth_bottom=drw(0.3, "M10", "F2072", 0.15),
        groove_depth_top=drw(1.0, "M10", "F2073 and F2094", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=fluted(
            SKIRT + BODY + [[5.71, 17.43], [5.62, 19.40], [5.10, 19.89], [0, 19.89]], 6.28, 4.15, 4.62, 19.89, 2.1, skip=(0,)
        )
        + [
            dict(cyl=[5.9, 2.0], at=[0, 0, 0], colour="#1c1c1d"),
            rib(
                [
                    (6.4, 2.9),
                    (6.95, 2.9),
                    (6.75, 4.2),
                    (6.3, 8),
                    (6.0, 13),
                    (5.78, 19.5),
                    (5.45, 20.2),
                    (5.1, 20.39),
                    (-0.8, 20.39),
                    (-0.8, 19.7),
                    (4.6, 19.7),
                    (5.2, 12),
                ]
            ),
        ],
        c="drw",
        src="M7+M8+M10",
        tol=0.2,
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="satin black, white pointer",
    detail=[
        "Round skirt 16.0 mm wide that floats 1.2 mm above the sheet; only the shaft shows under it.",
        "12 grooves; the white pointer stands where the first one would be and runs over the top edge down to the skirt.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M10", "end marks at 210 and 150 degrees", 3)),
    mount="push fit on the shaft",
    maker_part="100-S1-3006",
    refs=[
        ("M7", "side outline"),
        ("M10", "plan with grooves and pointer"),
        ("xCFX", "sister unit DDJ-SX, same piece: three knobs close up"),
    ]
    + KREF,
    build=[
        "Turn the outline.",
        "Cut 12 grooves with round lower ends, leave out the one under the pointer.",
        "Add the pointer rib.",
    ],
    unknown=["bore"],
)
P.part(
    "knob_beats",
    "BEATS dial knob (no pointer)",
    "encoder",
    dict(
        dia=drw(12.4, "M7", "F1210 at 10 mm height", 0.15),
        skirt_dia=T["F2203"].w,
        h=Z(19.88, "F2422"),
        top_dia=drw(10.4, "M8", "F1621 flat top", 0.15),
    ),
    look=dict(type="encoder", style="encoder fluted", cap_color="#2a2a2a", ribs=12),
    dims={
        k: v
        for k, v in kd(
            body_dia_bottom=drw(13.5, "M7", "F1210", 0.15), body_dia_top=drw(11.46, "M8", "F1621 at 19.4 mm", 0.1)
        ).items()
        if k != "pointer_w"
    },
    profile=dict(
        kind="solids",
        solids=fluted(
            SKIRT
            + [
                [6.66, 4.0],
                [6.49, 6.0],
                [6.34, 8.0],
                [6.20, 10.0],
                [6.07, 12.0],
                [5.96, 14.0],
                [5.79, 17.5],
                [5.73, 19.38],
                [5.20, 19.88],
                [0, 19.88],
            ],
            6.28,
            4.15,
            4.62,
            19.88,
            2.1,
            turn=15,
        )
        + [dict(cyl=[5.9, 2.0], at=[0, 0, 0], colour="#1c1c1d")],
        c="drw",
        src="M7+M8+M10",
        tol=0.2,
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="satin black, plain top",
    detail=["As the FX knob, but turns without end and has 12 grooves and no pointer."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    mount="push fit on the shaft",
    maker_part="100-S1-3007",
    refs=[("M7", "side outline"), ("M10", "plan"), ("xCFX", "sister unit DDJ-SX, same piece: knob close up")] + KREF,
    build=["Turn the outline.", "Cut 12 grooves."],
    unknown=["detents per turn"],
)
P.part(
    "knob_level",
    "Short rotary knob (TRIM, MASTER LEVEL, BOOTH, HEADPHONES MIX; front wall: LEVEL, CROSS FADER CURVE)",
    "knob",
    dict(
        dia=drw(12.6, "M7", "F846 at 9 mm height", 0.15),
        skirt_dia=X["F1438"].w,
        h=Z(16.18, "F831"),
        top_dia=drw(10.6, "M7", "F852 flat top", 0.2),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2a2a2a", body_color="#0b0b0c", ribs=12),
    dims=kd(
        pointer_rises_above_cap=Z(0.5, "F848, 16.68 to 16.18", 0.1),
        pointer_len_on_top=drw(7.6, "M11", "F1433", 0.3),
        body_dia_bottom=drw(13.8, "M7", "F846", 0.15),
        body_dia_top=drw(11.82, "M7", "F846 at 15.7 mm", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=fluted(
            [
                [0, 1.2],
                [8.0, 1.2],
                [7.99, 2.38],
                [6.90, 2.88],
                [6.79, 4.08],
                [6.62, 5.28],
                [6.48, 6.86],
                [6.34, 8.83],
                [6.25, 10.07],
                [6.13, 11.93],
                [6.03, 13.8],
                [5.91, 15.68],
                [5.35, 16.18],
                [0, 16.18],
            ],
            6.35,
            4.09,
            4.75,
            16.18,
            2.1,
            skip=(0,),
        )
        + [
            dict(cyl=[5.9, 2.0], at=[0, 0, 0], colour="#1c1c1d"),
            rib(
                [
                    (6.4, 2.8),
                    (7.05, 2.8),
                    (6.85, 4.2),
                    (6.45, 8),
                    (6.0, 15.8),
                    (5.7, 16.5),
                    (5.35, 16.68),
                    (-0.8, 16.68),
                    (-0.8, 16.0),
                    (4.9, 16.0),
                    (5.5, 10),
                ]
            ),
        ],
        c="drw",
        src="M7+M11",
        tol=0.2,
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="satin black, white pointer",
    detail=["As the tall knob, 3.7 mm shorter."],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M11", "end marks at 210 and 150 degrees", 3)),
    mount="push fit on the shaft",
    maker_part="100-S1-3008",
    refs=[("M7", "side outline"), ("M11", "plan"), ("xRPHONES", "sister unit DDJ-SX, same piece: knobs on a real unit")] + KREF,
    build=["Turn the outline.", "Cut 12 grooves, leave out the one under the pointer.", "Add the pointer rib."],
    unknown=["bore"],
)
P.part(
    "knob_filter",
    "FILTER knob with a spun top",
    "knob",
    dict(
        dia=drw(14.24, "M7", "F923 at 2.8 mm height", 0.2),
        h=Z(17.73, "F1759"),
        top_dia=photo(10.7, "xWFRONT", "flat top from the front", 0.3),
    ),
    look=dict(type="knob", style="knob_pointer fluted metal_top", cap_color="#77787a", body_color="#0b0b0c", ribs=12),
    dims=dict(
        edge_dia=drw(12.76, "M7", "F881 at 16.7 mm", 0.15),
        edge_h=Z(16.73, "F902"),
        groove_count=drw(12, "M11", "one every 30 degrees", 0),
        groove_w=drw(1.3, "M11", "F449 to F514", 0.2),
        pointer_w=drw(1.2, "M11", "F570", 0.1),
        pointer_rises_above_cap=Z(0.5, "pointer 18.2 to 18.3", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=fluted(
            [[0, 0.5], [7.23, 0.5], [7.11, 2.81], [6.39, 16.73], [6.06, 17.0], [5.71, 17.21], [5.36, 17.73], [0, 17.73]],
            6.75,
            1.0,
            5.6,
            16.6,
            1.9,
            skip=(0,),
        )
        + [
            dict(cyl=[10.4, 0.06], at=[0, 0, 17.7], colour="#8d8e90", metal=True),
            dict(cyl=[5.9, 2.0], at=[0, 0, 0], colour="#1c1c1d"),
            rib(
                [
                    (6.9, 2.0),
                    (7.5, 2.0),
                    (6.75, 16.6),
                    (6.1, 17.7),
                    (5.6, 18.2),
                    (-1.0, 18.2),
                    (-1.0, 17.5),
                    (5.0, 17.5),
                    (5.8, 10),
                ]
            ),
        ],
        c="drw",
        src="M7+M8+M11",
        tol=0.3,
    ),
    material="plastic with a spun metal-look top",
    colour="#0b0b0c",
    finish="satin black side, spun dark silver top, white pointer",
    detail=["No skirt.", "The top is spun: a bright fan turns with the light."],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M11", "ends of the red scale", 3)),
    mount="push fit on the shaft",
    maker_part="100-S1-3009",
    refs=[
        ("M7", "side outline"),
        ("M11", "plan"),
        ("RMIX", "FILTER knobs on a real unit"),
        dict(
            source="spare part",
            url="https://instrumentalparts.com/filter-rotate-knob/",
            shows="spare part 100-S1-3009: FILTER knob, shop page without a picture",
        ),
    ]
    + KREF,
    build=["Turn the outline.", "Cut 12 shallow grooves that end under the top chamfer.", "Spun disc on top, pointer over it."],
    unknown=["bore", "height of its lower edge"],
)
P.part(
    "browse_knob",
    "Browse dial, turns and pushes",
    "encoder",
    dict(dia=X["F1226"].w, h=Z(14.10, "F1277"), top_dia=X["F1227"].w, ring_dia=X["F1191"].w),
    look=dict(type="encoder", style="encoder fluted metal_top", cap_color="#3a3b3d", ribs=12),
    dims=dict(
        edge_h=Z(12.57, "F1293"),
        edge_dia=drw(18.14, "M7", "F1298", 0.1),
        groove_count=drw(12, "M11", "one every 30 degrees", 0),
        groove_w=drw(2.8, "M11", "F1220", 0.2),
        groove_floor_r=drw(8.35, "M11", "F1206", 0.1),
        groove_top_h=Z(13.45, "F1276"),
    ),
    profile=dict(
        kind="solids",
        solids=fluted(
            [[0, 0.1], [9.42, 0.1], [9.07, 12.57], [8.98, 12.89], [8.80, 13.10], [7.53, 14.10], [0, 14.10]],
            8.35,
            -0.5,
            8.2,
            11.6,
            2.8,
            turn=15,
        )
        + [dict(cyl=[15.0, 0.06], at=[0, 0, 14.07], colour="#55565a", metal=True)],
        c="drw",
        src="M7+M11",
        tol=0.2,
    ),
    material="plastic with a spun metal-look top",
    colour="#101011",
    finish="satin black side, spun dark top",
    detail=["It stands in a 23.6 mm black dished ring, deep enough that the foot of the knob is not seen."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    maker_part="100-S1-3010",
    refs=[
        ("M7", "side outline"),
        ("M11", "plan with its ring"),
        ("xRLOAD", "sister unit DDJ-SX, same piece: knob on a real unit"),
    ]
    + KREF,
    build=["Turn the outline.", "Cut 12 grooves with round upper ends.", "Spun disc on top."],
    unknown=["detents per turn"],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
PG, KU = "https://instrumentalparts.com/", "#1b1b1d"  # page of the parts shop; black print on a key
page = lambda slug, no, what: dict(
    source="spare part", url=f"{PG}{slug}/", shows=f"spare part {no}: {what}, shop page without a picture"
)
KH = lambda v=1.5, how="keys in both elevations: straight to 1.0, then a bevel to the flat top": Z(v, how, 0.15)


def lit(w, d, r, opening, top, colour, glow=0.6, h=1.5, run=0.8, ink=KU, deep=1.6):
    """milky clear key: light in the gap round it, body with a bevel, black print on the flat top"""
    s = (
        [
            dict(
                box=[round(opening[0] - 0.04, 2), round(opening[1] - 0.04, 2), 0.4],
                r=opening[2],
                at=[0, 0, -deep],
                colour=colour,
                glow=glow,
            )
        ]
        if opening
        else []
    )
    return (
        s
        + [dict(inset=[[0, -deep + 0.2], [0, h - 0.5], [run, h]], w=w, d=d, r=r, colour=colour, glow=glow)]
        + ([dict(box=[top[0], top[1], 0.05], r=0.35, at=[0, 0, h - 0.02], colour=ink)] if top else [])
    )


MILK, KLOOK = "milky clear plastic with a black printed top (est ABS)", "gloss sides, satin black print"
KBUILD = [
    "Milky clear block with a flat top and a bevel all round.",
    "Black print over the flat top; the letters are left clear.",
    "Light from below: letters, bevel and the gap round the key glow.",
]


def key(
    id,
    name,
    body,
    opening,
    top,
    colour,
    light,
    refs,
    maker=None,
    detail=(),
    h=None,
    glow=0.6,
    unknown=("height of the travel",),
    same_as=None,
    **k,
):
    """body, opening: drawing shapes; top: black field [w, d] with its source"""
    h = h or KH()
    hole = (
        dict(half_opening_w=opening.w)
        if id == "key_loop"
        else dict(opening_w=opening.w, opening_d=opening.h, opening_corner_r=opening.r)
    )
    P.part(
        id,
        name,
        "button",
        dict(w=body.w, d=body.h, h=h, corner_r=body.r),
        look=dict(type="button", style="framed", light=light, top_color=KU),
        dims=dict(
            **hole,
            top_print_w=top[0],
            top_print_d=top[1],
            bevel_h=Z(0.5, "last step of the outline", 0.1),
            bevel_run=Z(0.8, "last step of the outline", 0.1),
        ),
        profile=dict(
            kind="solids",
            solids=lit(
                float(body.w),
                float(body.h),
                float(body.r),
                (float(opening.w), float(opening.h), float(opening.r)),
                (float(top[0]), float(top[1])),
                colour,
                glow,
                float(h),
            ),
            c="drw",
            src="M10+M8",
            tol=0.2,
        ),
        material=MILK,
        colour=colour,
        finish=KLOOK,
        detail=list(detail),
        light=dict(colour=colour, where="letters, bevel and the gap round the key"),
        mount="snaps in from below, dome or tact switch under it",
        maker_part=maker,
        refs=refs,
        build=KBUILD,
        unknown=list(unknown),
        same_as=same_as,
    )
    return id


TW, TD = photo(24.35, "xTOP", "black field, mean of 20 keys", 0.15), photo(4.33, "xTOP", "black field, mean of 20 keys", 0.1)
K27 = (T["F2205"], T["F2204"], (TW, TD))
key(
    "key_fx",
    "Effect keys ON and TAP",
    *K27,
    RED,
    "red",
    [
        ("M10", "plan F2204 to F2206"),
        ("xCFX", "sister unit DDJ-SX, same piece: ON keys close up"),
        ("TOP", "keys from above"),
        ("M8", "height"),
    ],
    detail=["On the picture the light fills the opening to its edge: 27.4 x 7.4 mm."],
)
key(
    "key_mode",
    "Pad mode key",
    T["F1876"],
    T["F1878"],
    (drw(24.0, "M10", "F1879, black field", 0.1), drw(4.0, "M10", "F1879, black field", 0.1)),
    BLUE,
    "blue",
    [
        ("M10", "plan F1876, F1878, F1879"),
        ("CPAD", "keys and pads close up"),
        ("RFLIP", "keys unlit on a real unit: black top, grey edge"),
        ("RDARK", "HOT CUE lit on a real unit"),
        ("TOP", "keys from above"),
    ],
    maker="100-SX2-3156, 100-SX2A-3156",
    detail=[
        "Black top, clear edge; unlit the edge looks grey.",
        "Lit from below by lights of every colour; the pictures show blue. Its own part, 0.5 mm smaller than the ON keys.",
    ],
)
key(
    "key_autoloop",
    "AUTO LOOP key",
    T["F1894"],
    T["F1892"],
    (TW, TD),
    RED,
    "red",
    [("M10", "plan F1892 to F1895"), ("TOP", "key from above"), ("ANG", "key at an angle")],
    same_as="key_fx",
)
key(
    "key_hcue",
    "Headphones CUE and MASTER CUE keys",
    X["F1158"],
    X["F1157"],
    (TW, TD),
    RED,
    "red",
    [("M11", "plan F1157 to F1160"), ("RMIX", "keys on a real unit"), ("TOP", "keys from above")],
    same_as="key_fx",
)
key(
    "key_load",
    "LOAD key of channels 3 and 4 (white)",
    X["F1178"],
    X["F1177"],
    (TW, TD),
    KEYW,
    "white",
    [
        ("M11", "plan F1177 to F1179"),
        ("xRLOAD", "sister unit DDJ-SX, same piece: keys on a real unit"),
        ("TOP", "keys from above"),
    ],
    glow=0.8,
    same_as="key_fx",
)
key(
    "key_load_blue",
    "LOAD key of channels 1 and 2 (blue)",
    X["F1181"],
    X["F1180"],
    (TW, TD),
    BLUE,
    "blue",
    [
        ("M11", "plan F1180 to F1182"),
        ("xRLOAD", "sister unit DDJ-SX, same piece: keys on a real unit"),
        ("TOP", "keys from above"),
    ],
    same_as="key_load",
)
key(
    "key_fxassign",
    "FX assign key 1 or 2",
    X["F1232"],
    X["F1231"],
    (photo(8.4, "xTOP", "black field", 0.2), photo(4.4, "xTOP", "black field", 0.15)),
    RED,
    "red",
    [
        ("M11", "plan F1231 to F1233"),
        ("RMIX", "keys on a real unit"),
        ("TOP", "keys from above"),
        page("button-1-2", "100-S1-2994", "1 and 2 key"),
    ],
    maker="100-S1-2994",
)
GRW, GRD = photo(9.4, "xTOP", "black field", 0.2), photo(4.4, "xTOP", "black field", 0.15)
key(
    "key_grid",
    "Small key with a light bar (ADJUST, SLIDE)",
    T["F156"],
    T["F154"],
    (GRW, GRD),
    RED,
    "red",
    [("M10", "plan F154 to F161"), ("TOP", "keys from above"), ("UTOP", "keys unlit in daylight")],
    detail=["No letters: a clear bar 5.0 x 1.0 mm with round ends glows in the black top."],
)
key(
    "key_loop",
    "Small loop and parameter key",
    T["F1900"],
    SimpleNamespace(
        w=drw(10.4, "M10", "half of the common opening, F1896, up to the saddle", 0.3), h=T["F1896"].h, r=T["F1896"].r
    ),
    (photo(8.43, "xTOP", "black field, F2070", 0.1), photo(4.42, "xTOP", "black field, F2070", 0.1)),
    RED,
    "red",
    [
        ("M10", "plan F1896 to F1916"),
        ("TOP", "keys from above"),
        ("ANG", "keys at an angle"),
        page("button-in-out", "100-S1A-2994", "IN and OUT keys, one piece"),
        page("button-2x", "100-S1B-2994", "1/2X and 2X keys, one piece"),
    ],
    maker="100-S1A-2994, 100-S1B-2994, 100-S1C-2994",
    detail=["Two keys share one opening of 27.2 x 7.2 mm; a sunk black bridge lies between them."],
)


def dark(id, name, body, opening, top, refs, maker=None, detail=(), h=None):
    h = h or KH()
    P.part(
        id,
        name,
        "button",
        dict(w=body.w, d=body.h, h=h, corner_r=body.r),
        look=dict(type="button", style="plain black", top_color="#2b2b2d"),
        dims=dict(
            opening_w=opening.w,
            opening_d=opening.h,
            opening_corner_r=opening.r,
            flat_top_w=top[0],
            flat_top_d=top[1],
            bevel_h=Z(0.5, "last step of the outline", 0.1),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    inset=[[0, -1.4], [0, float(h) - 0.5], [0.8, float(h)]],
                    w=float(body.w),
                    d=float(body.h),
                    r=float(body.r),
                    colour="#0d0d0e",
                ),
                dict(box=[float(top[0]), float(top[1]), 0.05], r=0.3, at=[0, 0, float(h) - 0.02], colour="#2b2b2d"),
            ],
            c="drw",
            src="M10+M7",
            tol=0.2,
        ),
        material="black plastic (est ABS)",
        colour="#0d0d0e",
        finish="gloss bevel, satin top",
        detail=list(detail),
        mount="tact switch under it",
        maker_part=maker,
        refs=refs,
        build=["Black block with a flat top and a bevel all round."],
        unknown=["height of the travel"],
    )


dark(
    "key_back",
    "BACK and LOAD PREPARE keys",
    X["F1244"],
    X["F1243"],
    (photo(12.6, "xTOP", "flat top", 0.2), photo(4.7, "xTOP", "flat top", 0.2)),
    [
        ("M11", "plan F1243 to F1246"),
        ("xRLOAD", "sister unit DDJ-SX, same piece: keys on a real unit"),
        ("TOP", "keys from above"),
    ],
    maker="100-S1-2992S",
    detail=["Not lit, no letters on the key."],
)
dark(
    "key_panel",
    "PANEL SELECT key",
    T["F1924"],
    T["F1"],
    (photo(9.9, "xTOP", "flat top", 0.2), photo(4.7, "xTOP", "flat top", 0.2)),
    [("M10", "plan F1, F1924"), ("TOP", "key from above"), ("REAR", "side of the key, 1.5 mm high")],
    maker="100-SX-2989S",
    detail=["Not lit, no letters on the key."],
)
q, u = T["F149"], T["F150"]
P.part(
    "key_well",
    "Dished frame of the CENSOR, KEY LOCK and SHIFT keys",
    "bezel",
    dict(w=q.w, d=q.h, h=est(0.3, "its lip stands just proud of the sheet", 0.2), corner_r=q.r),
    dims=dict(
        opening_w=q.w,
        opening_d=q.h,
        opening_corner_r=q.r,
        crest_w=u.w,
        crest_d=u.h,
        crest_r=u.r,
        key_hole_w=est(12.6, "the key and a thin gap", 0.3),
        key_hole_d=est(7.6, "the key and a thin gap", 0.3),
        depth=est(1.2, "dark slopes, no side view", 0.6),
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(20.5, 12.5, 2.26), h=0.8, holes=[rr(18.7, 10.9, 2.0)], at=[0, 0, -0.5]),
            dict(xy=rr(19.2, 11.4, 2.1), h=0.5, holes=[rr(16.4, 9.2, 1.6)], at=[0, 0, -0.7], colour="#1c1c1e"),
            dict(xy=rr(17.0, 9.8, 1.7), h=0.4, holes=[rr(12.6, 7.6, 1.1)], at=[0, 0, -1.2], colour="#232325"),
        ],
        c="est",
        src="M10",
        tol=0.4,
    ),
    material="black plastic (est ABS)",
    colour="#111112",
    finish="satin; the lip shines",
    refs=[
        ("M10", "plan F149, F150"),
        ("CTEMPO", "KEY LOCK key in its frame"),
        ("TOP", "three frames from above"),
        ("UTOP", "frames in daylight"),
    ],
    build=["Rounded frame with a thin raised lip.", "Slope down to a flat floor with the opening of the key."],
    unknown=["true depth and slope"],
)
for id, name, f, g, no, sign, src in (
    (
        "key_censor",
        "CENSOR key",
        "F146",
        "F148",
        "100-SX2A-2989",
        "a small crossed-out dial: an arc of dots with a slanting line",
        "TOP",
    ),
    ("key_keylock", "KEY LOCK key", "F2217", "F2219", "100-SX2-2989", "a small note", "CTEMPO"),
):
    b = T[f]
    e = T[g]
    P.part(
        id,
        name,
        "button",
        dict(w=b.w, d=b.h, h=KH(1.5, "as the VINYL key of the DDJ-SX seen from the rear"), corner_r=b.r),
        look=dict(type="button", style="framed", light="red", top_color=KU),
        dims=dict(
            inner_line_w=e.w,
            inner_line_d=e.h,
            inner_line_r=e.r,
            top_print_w=photo(8.6, src, "black field", 0.3),
            top_print_d=photo(4.3, src, "black field", 0.3),
        ),
        profile=dict(
            kind="solids",
            solids=lit(float(b.w), float(b.h), float(b.r), None, (8.6, 4.3), RED, 0.6, 1.5, run=0.64),
            c="drw",
            src="M10+" + src,
            tol=0.3,
        ),
        material=MILK,
        colour=RED,
        finish=KLOOK,
        light=dict(colour=RED, where="sign, bevel and edge"),
        detail=["A lit red edge round a black field; in it " + sign + ", cut clear.", "It stands in the dished frame key_well."],
        mount="tact switch under it",
        maker_part=no,
        refs=[
            ("M10", f"plan {f}, {g}"),
            (src, "key close up"),
            ("UTOP", "key unlit in daylight"),
            ("RJOG", "key on a real unit"),
        ],
        build=KBUILD,
        unknown=["height of the travel"],
        same_as=None if id == "key_censor" else "key_censor",
    )
b = T["F203"]
P.part(
    "key_shift",
    "SHIFT key",
    "button",
    dict(w=b.w, d=b.h, h=KH(1.5, "as the VINYL key of the DDJ-SX seen from the rear"), corner_r=b.r),
    look=dict(type="button", style="plain"),
    dims=dict(
        bevel_h=est(0.5, "as the other keys", 0.2),
        inner_line_w=T["F205"].w,
        inner_line_d=T["F205"].h,
        field_w=photo(9.6, "TOP", "light field", 0.2),
        field_d=photo(3.4, "TOP", "light field", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -1.6], [0, 1.0], [0.64, 1.5]], w=float(b.w), d=float(b.h), r=float(b.r), colour="#0c0c0d")],
        c="drw",
        src="M10",
        tol=0.3,
    ),
    material="black plastic (est ABS)",
    colour="#0c0c0d",
    finish="satin, printed field",
    detail=["Black with a light grey field 9.6 x 3.4 mm; dark letters SHIFT in it.", "Not lit."],
    mount="tact switch under it",
    maker_part="100-S1-2989",
    refs=[
        ("M10", "plan F203, F205"),
        ("TOP", "key close up"),
        ("RJOG", "key on a real unit"),
        page("button-shift", "100-S1-2989", "SHIFT key"),
    ],
    build=["Rounded block with a bevel.", "Light field with printed letters."],
    unknown=["height of the travel"],
)
a, c, d, e, f = (T[i] for i in ("F194", "F197", "F200", "F202", "F198"))
P.part(
    "key_slip",
    "SLIP key, small round",
    "button",
    dict(dia=c.dia, h=est(0.8, "low dome in its dish", 0.5)),
    dims=dict(dark_centre_dia=d.dia, dome_dia=e.dia, light_dot_dia=drw(2.5, "M10", "smallest circle", 0.1)),
    look=dict(type="button", style="round_icon", light="red"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -1.5], [4.25, -1.5], [4.25, 0], [3.5, 0.55], [0, 0.55]], colour=RED, glow=0.6),
            dict(rz=[[0, 0.4], [3.51, 0.4], [3.04, 0.75], [1.6, 0.82], [0, 0.82]], colour="#161617"),
            dict(cyl=[2.5, 0.05], at=[0, 0, 0.8], colour=RED, glow=1.0),
        ],
        c="drw",
        src="M10",
        tol=0.3,
    ),
    material="clear plastic with a black dome (est)",
    colour=RED,
    finish="gloss",
    light=dict(colour=RED, where="ring and dot"),
    detail=["Red ring, black centre that shines, red dot 2.5 mm.", "It sits in a black dish 13 mm wide."],
    maker_part="100-S1-2991",
    refs=[
        ("M10", "plan"),
        ("CTEMPO", "key close up"),
        ("xRDECK", "sister unit DDJ-SX, same piece: key on a real unit"),
        page("button-little-round", "100-S1-2991", "small round key"),
    ],
    build=["Clear round key, black dome, clear dot in the middle."],
    unknown=["height"],
)
b, c, d = (T[i] for i in ("F213", "F210", "F214"))


def deck(id, name, col, light, no, slug, same=None):
    P.part(
        id,
        name,
        "button",
        dict(dia=b.dia, h=photo(1.2, "xANG2+xHIGH", "as the key beside it on the DDJ-SX, the same part", 0.3)),
        dims=dict(flat_top_dia=c.dia, black_disc_dia=d.dia),
        look=dict(type="button", style="round_icon", light=light),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[12.2, 0.3], at=[0, 0, -1.4], colour=col, glow=0.6),
                dict(rz=[[0, -1.2], [5.6, -1.2], [5.6, 0.5], [4.5, 1.2], [0, 1.2]], colour=col, glow=0.7),
                dict(cyl=[8.0, 0.05], at=[0, 0, 1.18], colour=KU),
            ],
            c="drw",
            src="M10",
            tol=0.3,
        ),
        material=MILK,
        colour=col,
        finish=KLOOK,
        light=dict(colour=col, where="ring and figure"),
        detail=[
            "Black disc with a clear figure, glowing ring round it.",
            "Only the chosen deck is lit; the other one is dark grey.",
        ],
        maker_part=no,
        refs=[
            ("M10", "plan F213 to F214"),
            ("xRDECK", "sister unit DDJ-SX, same piece: keys on a real unit"),
            ("TOP", "keys from above"),
            page(slug, no.split(",")[0], name),
        ],
        build=["Clear round key with a bevel, black disc on it, clear figure."],
        unknown=["height"],
        same_as=same,
    )


deck("key_deck", "DECK 1 or DECK 2 key (blue)", BLUE, "blue", "100-S1-2990, 100-S1A-2990", "deck-1-button")
deck("key_deck_white", "DECK 3 or DECK 4 key (white)", KEYW, "white", "100-S1B-2990, 100-S1C-2990", "button-deck-3", "key_deck")
arcs = lambda r, a0, a1, n=24: [
    [round(r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3), round(-r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3)]
    for i in range(n + 1)
]
for id, name, col, light, what in (
    ("key_flip_rec", "FLIP REC key", RED, "red", "a round red dot"),
    ("key_flip_start", "FLIP START key", "#efeaff", "white", "a white triangle"),
):
    b, o, k = (T["F2989"], T["F2988"], T["F2991"]) if id == "key_flip_rec" else (T["F2994"], T["F2993"], T["F2996"])
    P.part(
        id,
        name,
        "button",
        dict(w=T["F2989"].w, d=T["F2989"].h, h=est(1.5, "as the other lit keys; no side view", 0.4), corner_r=T["F2989"].r),
        look=dict(type="button", style="framed", light=light, top_color=KU),
        dims=dict(
            opening_w=T["F2988"].w,
            opening_d=T["F2988"].h,
            opening_corner_r=est(1.5, "half way between the two drawn corners", 0.3),
            top_print_w=T["F2991"].w,
            top_print_d=T["F2991"].h,
            printed_frame_w=T["F2987"].w,
            printed_frame_d=T["F2987"].h,
        ),
        profile=dict(
            kind="solids",
            solids=lit(
                float(T["F2989"].w),
                float(T["F2989"].h),
                float(T["F2989"].r),
                (12.0, 10.52, 1.5),
                (float(T["F2991"].w), float(T["F2991"].h)),
                col,
                0.6,
                1.5,
                run=1.05,
            ),
            c="drw",
            src="M10+TOP",
            tol=0.25,
        ),
        material=MILK,
        colour=col,
        finish=KLOOK,
        light=dict(colour=col, where="sign, wide bevel and edge"),
        detail=[
            "Nearly square clear key with a wide bevel round a black field; in the field " + what + ".",
            "A line 0.5 mm wide is printed round its opening, " + ("red." if id == "key_flip_rec" else "white."),
        ],
        mount="tact switch under it",
        maker_part="100-SX2-3159",
        refs=[
            ("M10", "plan F2987 to F2996"),
            ("CFLIP", "group close up"),
            ("RFLIP", "both keys on a real unit"),
            ("TOP", "keys from above"),
            ("UTOP", "keys in daylight"),
        ],
        build=KBUILD,
        unknown=["height"],
        same_as=None if id == "key_flip_rec" else "key_flip_rec",
    )
P.part(
    "key_slot",
    "FLIP SLOT key, round",
    "button",
    dict(dia=T["F2955"].dia, h=photo(1.6, "RFLIP", "low dome that stands just above its dish", 0.7)),
    look=dict(type="button", style="plain black", top_color="#1a1a1b"),
    dims=dict(top_dia=T["F2956"].dia),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -1.6], [3.77, -1.6], [3.77, 0.9], [3.48, 1.3], [2.2, 1.5], [0, 1.6]], colour="#101011")],
        c="drw",
        src="M10+RFLIP",
        tol=0.4,
    ),
    material="black plastic (est ABS)",
    colour="#101011",
    finish="satin, slightly domed",
    detail=["Black, not lit; a soft highlight shows a low dome.", "It stands in a gloss black dish 13.6 mm wide (slot_ring)."],
    mount="tact switch under it",
    maker_part="100-SXMK2-3160",
    refs=[("M10", "plan F2951 to F2956"), ("CFLIP", "key close up"), ("RFLIP", "key on a real unit"), ("TOP", "key from above")],
    build=["Turned black key with a low dome."],
    unknown=["height"],
)


def disc(id, name, key_dia, top_dia, letters, no, refs, tol=0.15):
    r, t = float(key_dia) / 2, float(top_dia) / 2
    P.part(
        id,
        name,
        "button",
        dict(dia=key_dia, h=Z(1.55, "F603, F604: straight to 0.55, bevel to 1.55", 0.15), top_dia=top_dia),
        dims=dict(bevel_h=Z(1.0, "F603 to F604", 0.1)),
        look=dict(type="button", style="round_icon metal_top", light=letters, top_finish="spun"),
        profile=dict(
            kind="solids",
            solids=[dict(rz=[[0, -1.6], [r, -1.6], [r, 0.55], [t, 1.55], [0, 1.55]], colour="#c9cacc", metal=True)],
            c="drw",
            src="M8+M10",
            tol=tol,
        ),
        material="plastic with a spun aluminium face (est)",
        colour="#c9cacc",
        finish="spun, bright fan; polished bevel",
        light=dict(colour=letters, where="the letters only"),
        maker_part=no,
        detail=["The letters are cut out of the metal face and lit from below."],
        mount="tact switch under it",
        refs=refs,
        build=["Turn the disc with its bevel.", "Spun face with the letters cut out, clear plastic in them."],
        unknown=["height of the travel"],
    )


disc(
    "key_play",
    "PLAY/PAUSE key",
    T["F178"].dia,
    T["F177"].dia,
    "#b6e600",
    "100-S1-2995",
    [("M10", "plan F173 to F178"), ("M8", "side, F418"), ("ANG2", "key at an angle"), ("TOP", "key from above")],
)
disc(
    "key_cue",
    "CUE key",
    T["F170"].dia,
    T["F169"].dia,
    "#ff9a1e",
    "100-S1-2995",
    [("M10", "plan F167 to F170"), ("ANG2", "key at an angle"), ("xRDECK", "sister unit DDJ-SX, same piece: key on a real unit")],
)
disc(
    "key_sync",
    "SYNC key",
    T["F185"].dia,
    T["F184"].dia,
    "#ff2e35",
    "100-S1-2995",
    [("M10", "plan F182 to F185"), ("xRDECK", "sister unit DDJ-SX, same piece: key on a real unit"), ("TOP", "key from above")],
)


def dish(id, name, opening, inner, refs, depth=1.2):
    o, i = float(opening.w) / 2 - 0.05, float(inner.w) / 2
    P.part(
        id,
        name,
        "ring",
        dict(dia=opening.w, h=est(0.2, "thin lip above the sheet", 0.2)),
        dims=dict(opening_dia=opening.w, inner_dia=inner.w, depth=est(depth, "dark dish, no side view", 0.6)),
        look=dict(type="bezel"),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[
                        [i, -1.9],
                        [o, -1.9],
                        [o, 0.08],
                        [o - 0.3, 0.2],
                        [o - 0.65, 0.05],
                        [i + 0.35, round(-depth * 0.75, 2)],
                        [i, -depth],
                        [i, -1.9],
                    ]
                ),
                dict(cyl=[2 * o - 1, 0.2], at=[0, 0, -2.1], colour="#040405"),
            ],
            c="est",
            src="M10",
            tol=0.5,
        ),
        material="black plastic (est ABS)",
        colour="#0e0e0f",
        finish="gloss",
        refs=refs,
        build=["Turned black ring: thin lip, then a slope down to the key."],
        unknown=["depth and slope"],
    )


dish(
    "transport_ring",
    "Dish round the PLAY and CUE keys",
    T["F173"],
    T["F176"],
    [("M10", "plan F167, F168, F173 to F176"), ("ANG2", "dish at an angle"), ("TOP", "dish from above")],
)
dish(
    "sync_ring",
    "Dish round the SYNC key",
    T["F182"],
    T["F183"],
    [("M10", "plan F182, F183"), ("xRDECK", "sister unit DDJ-SX, same piece: dish on a real unit"), ("TOP", "dish from above")],
)
dish(
    "slip_ring",
    "Dish round the SLIP key",
    T["F194"],
    T["F197"],
    [("M10", "plan F194 to F202"), ("CTEMPO", "dish close up"), ("RJOG", "dish on a real unit")],
)
dish(
    "slot_ring",
    "Dish round the SLOT key",
    T["F2951"],
    T["F2953"],
    [("M10", "plan F2951 to F2953"), ("CFLIP", "dish close up"), ("RFLIP", "dish on a real unit")],
)
dish(
    "browse_ring",
    "Dish round the browse knob",
    X["F1191"],
    X["F1190"],
    [
        ("M11", "plan F1189 to F1192"),
        ("xRLOAD", "sister unit DDJ-SX, same piece: dish on a real unit"),
        ("TOP", "dish from above"),
    ],
    1.5,
)
q, u = T["F1871"], T["F1869"]
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=q.w, d=q.h, h=Z(2.0, "F836 and F843: straight to 1.0, then round to 2.0", 0.15), corner_r=q.r),
    dims=dict(opening_w=u.w, opening_d=u.h, opening_corner_r=u.r, edge_r=Z(1.0, "F836 to F843", 0.15)),
    look=dict(type="performance_pad", style="rubber_flat", photo_color="#0078ff", light="blue"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[26.96, 26.96, 0.3], r=1.5, at=[0, 0, -1.4], colour="#1a24b8", glow=0.4),
            dict(
                inset=[[0, -1.2], [0, 1.0], [0.13, 1.5], [0.5, 1.87], [1.0, 2.0]],
                w=25.65,
                d=25.65,
                r=1.43,
                colour="#1f55e6",
                glow=0.55,
            ),
            dict(cyl=[18, 0.03], at=[0, 0, 1.99], colour="#0f86ff", glow=0.7),
            dict(cyl=[11, 0.03], at=[0, 0, 2.01], colour="#00cfff", glow=0.8),
        ],
        c="drw",
        src="M10+M8",
        tol=0.2,
    ),
    material="milky silicone rubber",
    colour="#1f55e6",
    finish="satin",
    light=dict(colour="#0a8bff", where="the whole pad; bright in the middle, deep blue at the edge"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "force sensor pad, hardly moves", 0.4)),
    maker_part="604-SXMK2-651",
    detail=[
        "No letters on the pads.",
        "Milky white when unlit.",
        "Lights of every colour under it: each hot cue shows its own colour; the maker pictures show them blue.",
    ],
    mount="one rubber sheet of 8 pads over force sensors, from below",
    refs=[
        ("M10", "plan F1869, F1871"),
        ("CPAD", "pads close up"),
        ("TOP", "pads from above"),
        ("RFLIP", "pads unlit on a real unit"),
        ("RDARK", "pads lit in many colours"),
    ],
    build=["Square block with a round top edge.", "Milky and lit from below: bright spot in the middle."],
    unknown=["steps of the light"],
)

# ---- jog wheel -----------------------------------------------------------------------------------------------------------
P.part(
    "jog_ring",
    "Clear ring round the jog",
    "ring",
    dict(
        dia=T["F263"].dia,
        h=photo(
            1.04,
            "xWANG+xWHIGH+xWSIDE",
            "the ring of the DDJ-SX has the same circles in plan; its height on three solved pictures",
            0.4,
        ),
        top_dia=T["F6"].dia,
    ),
    dims=dict(
        opening_dia=T["F264"].dia, outer_edge_h=photo(0.51, "xWANG+xWHIGH+xWSIDE", "the same fit", 0.3), inner_dia=T["F265"].dia
    ),
    look=dict(type="bezel", style="clear"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [75.47, -1.5],
                    [78.30, -1.5],
                    [78.30, 0.35],
                    [78.12, 0.52],
                    [76.55, 1.0],
                    [76.2, 1.04],
                    [75.9, 0.9],
                    [75.47, 0.2],
                    [75.47, -1.5],
                ],
                colour="#b9bcc0",
                glass=True,
            )
        ],
        c="photo",
        src="M10+xWANG+xWHIGH+xWSIDE",
        tol=0.4,
    ),
    material="clear transparent plastic",
    colour="#b9bcc0",
    finish="clear and polished: a dark ring with bright thin lines from above, clear at an angle",
    maker_part="100-SXMK2-3152",
    detail=[
        "Where the DDJ-SX has a chromed ring this model has a clear one: the black sheet shows through it and its edges shine.",
        "A dark gap of 0.4 mm lies between it and the edge of the sheet, another one between it and the wheel.",
    ],
    refs=[
        ("M10", "plan F6, F263 to F265"),
        ("RFLIP", "clear ring on a real unit"),
        ("CJOG", "ring close up"),
        ("RJOG", "ring on a real unit"),
        ("ANG2", "ring at an angle"),
        ("TOP", "ring from above"),
    ],
    build=[
        "Turned ring with a flat slope outward and a rounded inner edge.",
        "Clear plastic, index about 1.49; dark parts under it.",
    ],
    unknown=["height on this model"],
)
SCOOP = []
for i in range(23):
    g, a = math.radians(24.78), math.radians(6.0 + 360 / 23 * i)
    r1, z1 = 75.62, 16.49
    L = 20.0
    r0, z0 = r1 + L * math.sin(g), z1 - L * math.cos(g)
    SCOOP.append(
        dict(
            cut=True,
            cyl=[20, L],
            at=[round(r0 * math.sin(a), 3), round(-r0 * math.cos(a), 3), round(z0, 3)],
            axis=[round(-math.sin(g) * math.sin(a), 5), round(math.sin(g) * math.cos(a), 5), round(math.cos(g), 5)],
        )
    )
P.part(
    "jog_rim",
    "Jog wheel with 23 finger scoops",
    "jog",
    dict(
        dia=drw(148.2, "M8", "widest line of the wheel at 3.05 mm height", 0.3),
        h=Z(15.0, "top of the wheel", 0.1),
        top_dia=T["F1174"].dia,
    ),
    dims=dict(
        slope_top_dia=T["F1175"].dia,
        slope_top_h=Z(14.5, "end of the straight slope", 0.1),
        scoop_count=photo(23, "xWFRONT+xWREAR", "counted: pitch 15.65 degrees", 0),
        scoop_w_bottom=photo(14.2, "xWREAR", "at 3.2 mm height", 0.5),
        scoop_w_top=photo(9.5, "xWREAR", "at 12.8 mm height", 0.5),
        scoop_top_h=photo(12.8, "xWREAR", "upper end", 0.3),
        scoop_r=est(10, "cylinder that gives both widths", 2),
        scoop_axis_lean_deg=est(24.8, "from both widths", 4),
        first_scoop_deg=photo(6.0, "xWREAR", "clockwise from the rear, left wheel; 5.5 on the right one", 0.7),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_full scalloped metal",
        top_finish="metal",
        top_color="#c4c4c4",
        rim_color="#4b4c4f",
        hub_color="#050505",
        scallops=23,
        scallop_len_mm=14.2,
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, -1.0],
                    [74.1, -1.0],
                    [74.1, 3.05],
                    [66.61, 14.5],
                    [66.3, 14.85],
                    [65.62, 15.0],
                    [63.7, 15.0],
                    [63.7, 14.6],
                    [0, 14.6],
                ]
            )
        ]
        + SCOOP,
        c="drw",
        src="M8+M10+xWREAR",
        tol=0.3,
    ),
    material="plastic with dark grey metallic lacquer (est)",
    colour="#4b4c4f",
    finish="fine metallic lacquer",
    light=None,
    detail=[
        "23 scoops cut as leaning cylinders: open at the lower edge, a small flat ledge at the upper end.",
        "A 1.9 mm ring of the wheel shows round the top plate.",
        "It turns without end; the top plate feels a touch.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    maker_part="703-S1-1383-HA",
    refs=[
        ("M10", "circles F1174, F1175"),
        ("M8", "side outline"),
        ("ANG2", "scoops at an angle"),
        ("RJOG", "wheel on a real unit"),
        ("RFLIP", "scoops on a real unit, close up"),
        ("CJOG", "wheel close up"),
    ],
    build=["Turn the outline.", "Cut 23 leaning cylinders with flat ends.", "Round the scoop edges by about 0.4 mm."],
    unknown=["radius at the scoop edges"],
)
P.part(
    "jog_plate",
    "Jog wheel, spun top plate",
    "jog",
    dict(dia=drw(126.56, "M10", "F1173", 0.15), h=est(0.4, "thin plate let into the wheel", 0.3)),
    dims=dict(gap_outer_dia=photo(127.4, "xTOP", "dark line round the plate", 0.3), window_dia=T["F266"].dia),
    look=dict(type="jog_plate"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[30.0, 0], [63.28, 0], [63.28, 0.3], [63.1, 0.4], [30.0, 0.4], [30.0, 0]], colour="#cfcfd0", metal=True)
        ],
        c="drw",
        src="M10",
        tol=0.2,
    ),
    material="spun aluminium (est)",
    colour="#cfcfd0",
    finish="circular hairlines, bright fan",
    detail=["A thin dark line runs round it."],
    refs=[("M10", "F1173, F266"), ("TOP", "plate from above"), ("CJOG", "plate close up")],
    build=["Flat ring, 60 mm window in the middle.", "Circular brushed finish: anisotropic, bright fan."],
    unknown=["thickness", "kind of metal"],
)
BARS = []
for i in range(36):
    t = 10 * i
    at = lambda r, off, z=0.32: [
        round(r * math.sin(math.radians(t)) + off * math.cos(math.radians(t)), 3),
        round(-r * math.cos(math.radians(t)) + off * math.sin(math.radians(t)), 3),
        z,
    ]
    BARS.append(
        dict(
            xy=[[-0.96, -1.72], [0.96, -1.72], [0.76, 1.72], [-0.76, 1.72]],
            h=0.03,
            at=at(17.59, 0),
            turn=t,
            colour="#ffffff",
            glow=1.0,
        )
    )
    BARS += [dict(box=[0.85, 1.42, 0.03], at=at(20.41, s * 0.54), turn=t, colour="#ffffff", glow=1.0) for s in (-1, 1)] + [
        dict(box=[0.93, 1.61, 0.03], at=at(22.31, s * 0.6), turn=t, colour="#ffffff", glow=1.0) for s in (-1, 1)
    ]
BARS += [
    dict(
        box=[0.4, 1.65, 0.03],
        at=[round(12.52 * math.sin(math.radians(v)), 3), round(-12.52 * math.cos(math.radians(v)), 3), 0.32],
        turn=v,
        colour="#ff4040",
        glow=1.0,
    )
    for q in range(4)
    for v in [90 * q + 10.5 + 3 * i for i in range(24)]
]
P.part(
    "jog_display",
    "Jog display: round window with 36 light bars and a red ring",
    "display",
    dict(dia=T["F266"].dia, h=est(0.35, "window level with the top plate", 0.2)),
    dims=dict(
        bar_count=drw(36, "M10", "shapes counted, one every 10 degrees", 0),
        inner_bar_r0=drw(15.87, "M10", "inner bars", 0.1),
        inner_bar_r1=drw(19.31, "M10", "inner bars", 0.1),
        middle_pair_r0=drw(19.70, "M10", "middle pairs", 0.1),
        middle_pair_r1=drw(21.12, "M10", "middle pairs", 0.1),
        outer_pair_r0=drw(21.51, "M10", "outer pairs", 0.1),
        outer_pair_r1=drw(23.12, "M10", "outer pairs", 0.1),
        red_dash_count=drw(96, "M10", "small bars at r 12.5, 24 in each quarter, 3 degrees apart", 2),
        red_ring_r=drw(12.52, "M10", "middle of the small bars", 0.1),
        red_dash_w=drw(0.4, "M10", "width of a small bar", 0.1),
        ring2_r=drw(9.55, "M10", "12 pieces", 0.15),
        ring1_r=drw(6.9, "M10", "12 pieces", 0.15),
        ring_line_outer_dia=T["F1653"].dia,
        ring_line_inner_dia=T["F1652"].dia,
    ),
    look=dict(type="display", style="jog_display", light="#ffffff"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [30.0, 0], [30.0, 0.3], [29.6, 0.35], [27.0, 0.35], [26.8, 0.28], [0, 0.28]], colour="#0a0a0b")]
        + BARS,
        c="drw",
        src="M10+TOP",
        tol=0.15,
    ),
    material="clear plastic over a printed mask",
    colour="#0a0a0b",
    finish="gloss",
    maker_part="100-S1-2985",
    light=dict(
        colour="#ffffff",
        where="36 white bars, each one long cell and two short pairs outside it; a red ring of 96 small bars; two grey rings of 12 pieces",
    ),
    detail=[
        "Black gloss window with a thin white ring at 53.3 mm.",
        "The red ring stops for about 21 degrees at 0, 90, 180 and 270 degrees.",
        "The display stands still while the wheel turns round it.",
    ],
    refs=[
        ("M10", "window and bars"),
        ("M12", "the display drawn larger"),
        ("TOP", "window from above, lit"),
        ("CJOG", "window close up"),
        ("RDARK", "display lit on a real unit"),
        ("RJOG", "display on a real unit"),
    ],
    build=[
        "Black disc under a clear window.",
        "36 lit bars in the given radii, 96 red ones inside them.",
        "Grey rings in the middle.",
    ],
    unknown=["how bright the unlit cells are"],
)

# ---- slider caps ---------------------------------------------------------------------------------------------------------
q, u, v = T["F3027"], drw(6.8, "M8", "width of the ridge at its foot", 0.5), T["F3029"]
SHUTC = lambda ax, w, d: dict(box=[w, d, 0.3], r=0.4, at=[0, 0, -0.6], colour="#050506")
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=q.w, d=q.h, h=Z(12.02, "top of the ridge", 0.15), color="#363638", finish="satin", line=True, line_color="#f2f2f2"
        )
    ),
    dims=dict(
        line_w=v.w,
        line_d=v.h,
        line_h=Z(9.05, "line on the ridge", 0.3),
        foot_corner_r=drw(4.7, "M10", "F3027", 0.2),
        ridge_d=u,
        foot_h=Z(2.7, "lip at 2.7 to 3.25", 0.2),
        stem_w=drw(3.0, "M10", "slot F2286", 0.1),
    ),
    look=dict(type="pitch_fader", style="wide ridge", cap_color="#363638"),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 1.2], [0, 2.7], [0.5, 3.2]], w=17.96, d=19.9, r=4.7, colour="#2b2b2d"),
            dict(
                pts=[
                    [-9.4, 2.9],
                    [-7.2, 4.0],
                    [-5.2, 6.0],
                    [-4.0, 8.6],
                    [-3.38, 11.4],
                    [-2.6, 12.02],
                    [2.6, 12.02],
                    [3.38, 11.4],
                    [4.0, 8.6],
                    [5.2, 6.0],
                    [7.2, 4.0],
                    [9.4, 2.9],
                ],
                d=17.4,
                at=[0, 0, 0],
                turn=90,
                colour="#363638",
                round=0.4,
            ),
            dict(box=[13.77, 1.02, 0.06], at=[-0.1, 0, 11.99], colour="#f2f2f2"),
            dict(box=[2.6, 8, 3], at=[0, 0, -1.6], colour="#0b0b0c"),
        ],
        c="drw",
        src="M10+M8",
        tol=0.4,
    ),
    material="plastic, painted (est)",
    colour="#363638",
    finish="satin dark grey",
    motion=dict(kind="slide", axis="y", travel_mm=drw(100, "M10", "first to last line", 0.3)),
    maker_part="100-S1-3005",
    detail=["Oval foot with a thin lip, a ridge across it for the finger.", "White line on the ridge."],
    refs=[("M10", "plan F3027 to F3029"), ("M8", "width and height"), ("CTEMPO", "cap close up"), ("ANG", "cap at an angle")],
    build=["Rounded foot, 1.2 mm above the sheet.", "Ridge with hollow slopes front and rear.", "White line across the ridge."],
    unknown=["exact curve of the slopes"],
)
q = X["F782"]
WIDE = [[-10.0, 1.5], [-9.53, 15.52], [-9.4, 15.95], [-9.05, 16.19], [-8.83, 16.19]]
WIDE += [[-x, z] for x, z in reversed(WIDE)]
NARROW = [
    [-4.5, 1.2],
    [-4.24, 3.46],
    [-3.98, 5.72],
    [-3.75, 7.98],
    [-3.53, 10.25],
    [-3.33, 12.52],
    [-3.15, 14.79],
    [-3.08, 15.73],
    [-2.58, 16.2],
]
NARROW += [[-x, z] for x, z in reversed(NARROW)]
P.part(
    "fader_cap",
    "Channel, sampler and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=q.w, d=q.h, h=Z(16.19, "top of the cap", 0.1), color="#1a1a1b", finish="satin", line=True, line_color="#f4f4f4"
        )
    ),
    dims=dict(
        top_w=Z(17.66, "flat top between its round corners", 0.15),
        top_d=drw(5.16, "M8", "F5, the crossfader from its end", 0.15),
        lower_edge_h=Z(1.2, "gap under the cap", 0.1),
        line_w=drw(1.2, "M8", "F5, groove of the line", 0.1),
        line_groove=drw(0.4, "M8", "F5", 0.1),
        stem_w=drw(4.08, "M8", "F24, block under the cap", 0.2),
    ),
    look=dict(type="channel_fader", style="tall", cap_color="#1a1a1b"),
    profile=dict(
        kind="solids",
        wide_outline=WIDE,
        narrow_outline=NARROW,
        what="wedge that the wide and the narrow outline share; the white line runs over the top and down both ends",
        solids=[
            dict(pts=WIDE, d=9.0, colour="#1a1a1b", within=[dict(pts=NARROW, d=22, at=[0, 0, 0], turn=90)]),
            dict(pts=[[round(x * 1.003, 2), round(z + 0.03, 2)] for x, z in WIDE], d=1.2, colour="#f4f4f4"),
            dict(box=[4.0, 2.6, 4], at=[0, 0, -2.6], colour="#1c1c1d"),
        ],
        c="drw",
        src="M8+M11",
        tol=0.2,
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, white line",
    motion=dict(kind="slide", axis="y", travel_mm=drw(45, "M11", "first to last line", 0.3)),
    maker_part="100-SXMK2-3157",
    detail=[
        "High cap; both long sides lean in and are slightly hollow.",
        "The white line runs over the top and down both narrow ends.",
        "The crossfader has the same cap, turned by 90 degrees.",
        "Black on real units; the maker pictures light it so that the slopes look grey.",
    ],
    refs=[
        ("M11", "plan F782, F850"),
        ("M8", "front outlines"),
        ("RMIX", "caps on a real unit"),
        ("CFADER", "caps close up"),
        ("ANG2", "caps at an angle"),
        ("FRONT", "caps from the front"),
    ],
    build=["Shared body of the front and the side outline.", "White line 1.2 mm wide over the top and down both ends."],
    unknown=["stem under the cap"],
)

# ---- windows and lights --------------------------------------------------------------------------------------------------
for id, name, q, n in (
    ("meter_lens", "Channel level window", X["F222"], 10),
    ("meter_lens_short", "Master level window", X["F224"], 5),
):
    P.part(
        id,
        name,
        "lens",
        dict(w=q.w, d=q.h, h=est(0.1, "level with the sheet", 0.2), corner_r=q.r),
        dims=dict(
            led_count=photo(n, "xTOP", "lights counted", 0),
            led_pitch=photo(7.0, "xTOP", "middle to middle", 0.05),
            led_w=photo(1.55, "xTOP", "width of a light", 0.1),
            led_d=photo(4.9, "xTOP", "length of a light with its dark rear edge", 0.1),
            leds_below_window_top=est(
                0.02, "drawn at the surface so that they show; the dark rear edge says they lie about 1 mm deep", 1
            ),
        ),
        look=dict(type="led_meter", style="segments", photo_window_color="#0b0b0c"),
        material="smoked clear plastic",
        colour="#0b0b0c",
        finish="gloss",
        maker_part="100-SXMK2-3154" if n == 10 else "100-SXMK2-3155",
        refs=[
            ("M11", "plan F222 to F238"),
            ("TOP", "lights from above"),
            ("RMIX", "meters on a real unit"),
            ("RWHOLE", "meters lit on a real unit"),
        ],
        build=["Rounded window let into the sheet, level with it.", "Lights behind it, 7.0 mm apart."],
        unknown=["true depth of the lights"],
    )
q = T["F2227"]
P.part(
    "takeover_led",
    "Takeover light, small triangle",
    "led",
    dict(w=q.w, d=q.h, h=est(0.1, "level with the sheet", 0.15)),
    dims=dict(opening_w=q.w, opening_d=q.h),
    look=dict(type="led", style="triangle", light="red"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=[[-1.26, 1.8], [1.26, 1.8], [0.12, -1.82], [-0.12, -1.82]], h=1.0, at=[0, 0, -0.95], colour=RED, glow=1.0)
        ],
        c="drw",
        src="M10",
        tol=0.1,
    ),
    material="clear plastic",
    colour=RED,
    finish="satin",
    light=dict(colour=RED, where="the whole triangle"),
    maker_part="100-S1-2998",
    detail=["The rear one points to the rear, the front one to the player."],
    refs=[
        ("M10", "F2226, F2227"),
        ("CTEMPO", "light beside the slider"),
        page("tempo-lens", "100-S1-2998", "window of the takeover lights"),
    ],
    build=["Triangle level with the sheet, lit red."],
    unknown=[],
)
P.part(
    "loop_saddle",
    "Black bridge between two loop keys",
    "other",
    dict(w=photo(4.4, "xTOP", "x 204.6 to 208.9", 0.3), d=T["F1896"].h, h=est(0.1, "sunk in the middle, level at the ends", 0.3)),
    dims=dict(
        opening_w=T["F1896"].w,
        opening_d=T["F1896"].h,
        opening_corner_r=T["F1896"].r,
        sunk=est(0.8, "dark hollow between the keys", 0.5),
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[-3.55, -1.6], [-3.55, 0], [-2.6, 0], [-1.9, -0.75], [1.9, -0.75], [2.6, 0], [3.55, 0], [3.55, -1.6]],
                d=4.4,
                at=[0, 0, 0],
                turn=90,
                colour="#121213",
            )
        ],
        c="est",
        src="xTOP",
        tol=0.4,
    ),
    material="black plastic (est ABS)",
    colour="#121213",
    finish="high gloss: its rear slope catches the light as a bright bar",
    detail=["It lies lower than the keys; its rear and front edge run up to the sheet."],
    refs=[
        ("TOP", "three bridges from above"),
        ("ANG", "bridge at an angle"),
        ("xRLOOP", "sister unit DDJ-SX, same piece: bridges on a real unit, close up"),
        ("M10", "common opening F1896"),
    ],
    build=["Bridge in the common opening of two keys, hollow in the middle."],
    unknown=["depth of the hollow"],
)

# ---- switches ------------------------------------------------------------------------------------------------------------
fr, inn, win, kn, ln = X["F233"], X["F234"], X["F228"], X["F231"], X["F232"]
P.part(
    "assign_switch",
    "Crossfader assign switch, three places",
    "switch",
    dict(w=fr.w, d=fr.h, h=est(0.6, "lip of the frame above the sheet", 0.4), corner_r=fr.r),
    dims=dict(
        opening_w=fr.w,
        opening_d=fr.h,
        opening_corner_r=fr.r,
        inner_w=inn.w,
        inner_d=inn.h,
        window_w=win.w,
        window_d=win.h,
        knob_w=kn.w,
        knob_d=kn.h,
        line_w=ln.w,
        line_d=ln.h,
        throw=drw(2.0, "M11", "three dots 2.0 mm apart under the switch", 0.2),
    ),
    look=dict(type="switch", style="slide_horizontal", positions=3),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(17.9, 13.5, 3.26), h=1.6, holes=[rr(16.3, 11.9, 2.9)], at=[0, 0, -1.0]),
            dict(xy=rr(16.6, 12.2, 3.0), h=0.6, holes=[rr(10.4, 7.4, 0.5)], at=[0, 0, -1.0], colour="#1a1a1b"),
            dict(box=[10.6, 7.6, 0.3], at=[0, 0, -3.4], colour="#040405"),
            dict(box=[5.67, 6.75, 3.0], r=0.3, bevel=0.3, at=[0, 0, -3.1], colour="#19191b"),
            dict(box=[1.07, 4.74, 0.06], at=[0, 0, -0.12], colour="#f2f2f2"),
        ],
        c="drw",
        src="M11",
        tol=0.3,
    ),
    material="black plastic (est ABS)",
    colour="#111112",
    finish="satin frame, gloss lip",
    motion=dict(kind="slide", axis="x", positions=["A", "THRU", "B"]),
    maker_part="100-S1-3003",
    detail=["Round-cornered frame with a raised lip, sunk field, window with the slide.", "White line on the slide."],
    refs=[
        ("M11", "plan F228 to F234"),
        ("ANG2", "switches at an angle"),
        ("TOP", "switches from above"),
        page("button-cf", "100-S1-3003", "crossfader assign switch"),
    ],
    build=["Frame with a raised lip.", "Sunk field with a window.", "Slide with a white line."],
    unknown=["heights inside the frame"],
)
KN = lambda: drw(5.2, "M8", "slide", 0.2)
P.part(
    "input_switch",
    "INPUT SELECT switch (front wall)",
    "switch",
    dict(
        w=AF(18.0, "frame"),
        d=AF(13.6, "frame, up the wall"),
        hgt=AF(13.6, "frame"),
        protrude=est(0.3, "lip of the frame", 0.3),
        corner_r=AF(3.0, "frame corner", 0.3),
    ),
    dims=dict(
        inner_w=AF(16.7, "inner edge"),
        inner_h=AF(12.2, "inner edge"),
        window_w=AF(10.4, "window"),
        window_h=AF(7.4, "window"),
        knob_w=KN(),
        knob_h=AF(6.7, "slide"),
        line_w=AF(0.75, "white line", 0.15),
        line_h=AF(4.7, "white line", 0.2),
    ),
    look=dict(type="switch", style="slide_horizontal", positions=3),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(18.0, 13.6, 3.0), h=1.4, holes=[rr(16.5, 12.0, 2.7)], at=[0, 0, -1.1]),
            dict(xy=rr(16.7, 12.2, 2.8), h=0.5, holes=[rr(10.4, 7.4, 0.5)], at=[0, 0, -1.1], colour="#19191a"),
            dict(box=[10.6, 7.6, 0.3], at=[0, 0, -3.4], colour="#040405"),
            dict(box=[5.2, 6.7, 2.9], r=0.2, bevel=0.25, at=[-2.6, 0, -3.1], colour="#1a1a1c"),
            dict(box=[0.76, 4.74, 0.06], at=[-2.6, 0, -0.22], colour="#f2f2f2"),
        ],
        c="photo",
        src="xWFRONT",
        tol=0.4,
    ),
    material="black plastic (est ABS)",
    colour="#111112",
    finish="satin",
    motion=dict(kind="slide", axis="x", positions=["PC", "MIC or PHONO", "CD or LINE"]),
    maker_part="100-S1-3004",
    detail=["The same shape as the crossfader assign switch.", "Drawn with the slide at PC, as on the pictures."],
    refs=[("M8", "four switches"), ("FRONT", "switches straight on"), ("ANG2", "switches at an angle")],
    build=["Frame with a raised lip, window, slide with a white line."],
    unknown=["heights inside the frame"],
)

# ---- front wall ----------------------------------------------------------------------------------------------------------
# wall pieces: x to the right as seen by someone who looks at that wall, y down, z out of the wall, 0 at the outermost face of the case
WP = -float(SINK)  # face of the printed panel
P.part(
    "front_well",
    "Well of the LEVEL and CROSS FADER CURVE knobs",
    "bezel",
    dict(dia=AF(23.0, "outer edge of the ring", 0.2), h=est(0.3, "thin lip", 0.3)),
    dims=dict(
        lip_inner_dia=AF(20.6, "inner edge of the lip", 0.3),
        hole_dia=AF(18.1, "inner hole", 0.3),
        depth=est(19, "the pushed-in knob stands in it", 3),
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [9.05, -18],
                    [11.5, -18],
                    [11.5, WP],
                    [11.3, WP + 0.3],
                    [10.5, WP + 0.3],
                    [10.3, WP],
                    [9.05, -3.2],
                    [9.05, -18],
                ]
            ),
            dict(cyl=[18.6, 0.4], at=[0, 0, -18.4], colour="#050506"),
        ],
        c="photo",
        src="xWFRONT",
        tol=0.5,
    ),
    material="black plastic (est ABS)",
    colour="#121213",
    finish="satin",
    maker_part="100-S1-3002",
    refs=[
        ("FRONT", "both wells straight on"),
        ("ANG2", "CROSS FADER CURVE well at an angle"),
        ("M8", "rings in the drawing"),
        page("vr-cover", "100-S1-3002", "ring round the front knobs"),
    ],
    build=["Ring with a thin lip, slope down to a deep round hole."],
    unknown=["depth", "angle of the slope"],
)
P.part(
    "jack_635",
    "6.35 mm socket (PHONES, MIC2, BOOTH OUT)",
    "socket",
    dict(dia=drw(10.4, "M7", "plan view, foot of the bush", 0.15), protrude=drw(0.48, "M7", "plan view: 9.0 mm wide end", 0.15)),
    dims=dict(
        recess_dia=AW(11.4, "dark ring", 0.2),
        end_dia=drw(9.0, "M7", "plan view", 0.15),
        chamfer_dia=AW(7.5, "inner edge of the bright ring", 0.2),
        hole_dia=AW(6.4, "hole", 0.2),
    ),
    look=dict(type="socket", style="jack_6_35"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[11.4, 0.3], at=[0, 0, WP - 0.28], colour="#060607"),
            dict(
                rz=[[3.2, -8], [5.2, -8], [5.2, -0.3], [4.5, 0.48], [3.75, 0.48], [3.2, -0.1], [3.2, -8]],
                colour="#d8b45a",
                metal=True,
            ),
            dict(cyl=[6.5, 0.4], at=[0, 0, -8.2], colour="#030303"),
        ],
        c="drw",
        src="M7+xWREAR",
        tol=0.3,
    ),
    material="gold plated bush",
    colour="#d8b45a",
    finish="bright gold, dark inside",
    standard="6.35 mm jack",
    refs=[("M7", "plan and rear drawing"), ("REAR", "three sockets straight on"), ("RREAR", "sockets on a real unit")],
    build=["Turned bush with a chamfered mouth.", "Dark ring where it passes the panel."],
    unknown=["thread and nut inside"],
)
P.part(
    "jack_35",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=AF(8.3, "ring", 0.3), recess=est(0.8, "sits in a sunk black ring", 0.6)),
    dims=dict(
        recess_dia=AF(11.9, "outer ring", 0.2), ring_inner_dia=AF(6.7, "black plastic ring", 0.3), hole_dia=AF(3.6, "hole", 0.2)
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.15, -3], [5.95, -3], [5.95, WP], [5.6, WP + 0.15], [4.4, WP - 0.6], [4.15, -3]], colour="#19191a"),
            dict(rz=[[1.8, -6], [4.15, -6], [4.15, -1.5], [3.35, -1.2], [2.7, -1.2], [1.8, -2.0], [1.8, -6]], colour="#0c0c0d"),
            dict(cyl=[3.8, 0.3], at=[0, 0, -6], colour="#030303"),
        ],
        c="photo",
        src="xWFRONT",
        tol=0.4,
    ),
    material="black plastic",
    colour="#0c0c0d",
    finish="satin",
    standard="3.5 mm jack",
    refs=[("FRONT", "socket straight on"), ("M8", "place"), ("ANG", "both headphone sockets at an angle")],
    build=["Black ring let into the panel, black socket in it."],
    unknown=["depth"],
)


# ---- rear wall -----------------------------------------------------------------------------------------------------------
def rca(id, name, ring, same=None):
    P.part(
        id,
        name,
        "socket",
        dict(dia=drw(8.3, "M7", "plan view, barrel", 0.15), protrude=drw(2.2, "M7", "plan view", 0.15)),
        dims=dict(
            recess_dia=AW(15.0, "round recess, joined for each pair", 0.2),
            flange_dia=AW(10.6, "bright foot of the barrel", 0.3),
            ring_dia=AW(6.0, "coloured ring", 0.2),
            hole_dia=AW(3.6, "hole", 0.2),
            step_out=drw(1.2, "M7", "plan view, first step", 0.2),
        ),
        look=dict(type="socket", style="rca_red" if same else "rca_white", ring_color=ring),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[14.9, 0.3], at=[0, 0, WP - 1.5], colour="#050506"),
                dict(cyl=[12.6, 1.2], at=[0, 0, WP - 1.4], colour="#4c4d50"),
                dict(
                    rz=[[4.15, WP - 0.4], [5.3, WP - 0.4], [5.3, 1.0], [5.1, 1.2], [4.15, 1.2], [4.15, WP - 0.4]],
                    colour="#b9bbbd",
                    metal=True,
                ),
                dict(
                    rz=[[3.0, -2], [4.15, -2], [4.15, 2.0], [3.95, 2.2], [3.2, 2.2], [3.0, 2.0], [3.0, -2]],
                    colour="#d8b45a",
                    metal=True,
                ),
                dict(rz=[[1.8, -4], [3.0, -4], [3.0, 1.5], [1.8, 1.5], [1.8, -4]], colour=ring),
                dict(cyl=[3.7, 0.3], at=[0, 0, -4], colour="#030303"),
            ],
            c="drw",
            src="M7+xREAR",
            tol=0.3,
        ),
        material="gold plated barrel, plastic insert",
        colour="#d8b45a",
        finish="bright gold",
        standard="RCA socket (8.3 mm barrel)",
        detail=["Red is right, white is left.", "The barrel is gold coloured on this model, its foot grey."],
        refs=[
            ("M7", "plan and rear drawing"),
            ("REAR", "sockets straight on"),
            ("SREAR", "rear view"),
            ("RREAR", "sockets on a real unit"),
        ],
        build=["Barrel with a foot, coloured insert, round hole.", "Two sockets share one recess with a neck between them."],
        unknown=["depth of the recess"],
        same_as=same,
    )


rca("rca", "RCA socket, left (white)", "#eceae4")
rca("rca_red", "RCA socket, right (red)", "#e0201c", "rca")
P.part(
    "rca_well",
    "Recess of a pair of RCA sockets",
    "other",
    dict(
        w=AW(29.0, "two rings 15.0 wide, 14.0 apart", 0.3),
        hgt=AW(15.0, "ring", 0.2),
        recess=est(1.5, "dark ring round the sockets", 0.8),
    ),
    dims=dict(
        ring_dia=AW(15.0, "ring", 0.2), pitch=drw(14.0, "M7", "middle to middle", 0.05), neck_h=AW(7.2, "z 15.6 to 23.0", 0.4)
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[15.0, 0.1], at=[s * 7.0, 0, WP - 0.06], colour="#0a0a0b") for s in (-1, 1)]
        + [dict(box=[9, 7.2, 0.1], at=[0, 0, WP - 0.06], colour="#3a3b3d")],
        c="photo",
        src="xREAR+xWREAR",
        tol=0.4,
    ),
    material="dark plastic (est)",
    colour="#0a0a0b",
    finish="satin",
    refs=[("REAR", "four pairs straight on"), ("REAR", "four pairs on the white unit"), ("M7", "places")],
    build=["Two round recesses with a straight neck between them."],
    unknown=["depth"],
)
P.part(
    "gnd_post",
    "SIGNAL GND terminal",
    "terminal",
    dict(dia=drw(10.15, "M7", "plan view, knurled head", 0.15), protrude=drw(4.65, "M7", "plan view, 4.5 to 4.8", 0.2)),
    dims=dict(ring_dia=AW(11.0, "dark ring", 0.2), head_from=drw(1.1, "M7", "plan view: the head starts 1.1 mm out", 0.15)),
    look=dict(type="terminal", style="ground"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.0, 3], at=[0, 0, -1.5], colour="#8c8e90", metal=True),
            dict(rz=[[0, 1.1], [4.8, 1.1], [5.07, 1.4], [5.07, 3.9], [4.5, 4.5], [0, 4.65]], colour="#b4b6b8", metal=True),
        ],
        c="drw",
        src="M7",
        tol=0.3,
    ),
    material="nickel plated steel",
    colour="#b4b6b8",
    finish="bright, fine knurl on the edge",
    maker_part="200-S1-665",
    refs=[("M7", "plan and rear drawing"), ("REAR", "terminal straight on"), ("SREAR", "terminal in the rear view")],
    build=["Turned round nut with a fine knurl, on a screw."],
    unknown=["number of the knurls"],
)
P.part(
    "combo",
    "MIC1 combo socket, XLR and 6.35 mm",
    "socket",
    dict(dia=drw(22.75, "M7", "plan view", 0.2), protrude=drw(1.2, "M7", "plan view, 1.35 at most", 0.15)),
    dims=dict(
        ring_dia=AW(24.0, "outer edge", 0.2),
        inner_dia=AW(20.4, "inside of the ring", 0.3),
        disc_dia=AW(15.3, "round insert", 0.2),
        hole_dia=AW(6.5, "middle hole", 0.3),
        pin_hole_dia=AW(3.0, "three small holes", 0.3),
    ),
    look=dict(type="socket", style="combo"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[10.2, -4], [12.0, -4], [12.0, WP], [11.37, WP + 0.1], [11.2, 1.1], [10.7, 1.2], [10.2, 0.6], [10.2, -4]],
                colour="#2f3032",
            ),
            dict(cyl=[20.6, 0.3], at=[0, 0, -4.0], colour="#050506"),
            dict(
                xy=circ(15.3),
                holes=[circ(6.5, 0, 0)] + [circ(3.0, x, y) for x, y in ((-4.3, -0.3), (4.2, -0.3), (-0.1, 3.9))],
                h=3.0,
                at=[0, 0, -3.5],
                colour="#38393b",
            ),
            dict(box=[10.2, 2.6, 0.8], at=[0, -9.0, -2.0], colour="#101011"),
        ],
        c="drw",
        src="M7+xREAR",
        tol=0.5,
    ),
    material="black plastic",
    colour="#2f3032",
    finish="satin",
    standard="XLR / 6.35 mm combo socket",
    refs=[("M7", "plan and rear drawing"), ("REAR", "socket straight on"), ("REAR", "socket on the white unit")],
    build=["Ring, round insert with one large and three small holes.", "Release lever over the insert."],
    unknown=["depth of the insert"],
)
P.part(
    "xlr_out",
    "MASTER OUT1 XLR socket, male",
    "socket",
    dict(dia=AW(19.4, "outer edge", 0.2), protrude=est(0.1, "level with the panel", 0.3)),
    dims=dict(
        inner_dia=AW(15.3, "inside of the shell", 0.2),
        pin_dia=AW(2.4, "three pins", 0.3),
        pin_circle_r=AW(4.0, "middle to each pin", 0.2),
        lock_w=AW(4.4, "opening beside the shell", 0.2),
        lock_h=AW(7.9, "opening beside the shell", 0.2),
        depth=est(12, "usual XLR plug length", 3),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[7.65, -12], [9.7, -12], [9.7, WP + 0.1], [8.2, WP + 0.1], [7.65, WP - 0.3], [7.65, -12]], colour="#2a2b2d"),
            dict(cyl=[15.5, 0.3], at=[0, 0, -12], colour="#060607"),
            dict(box=[5.6, 7.9, 0.5], at=[11.2, 0, WP - 0.5], colour="#101011"),
            dict(cyl=[5.4, 0.2], at=[12.6, 0, WP - 0.1], colour="#1c1c1d"),
        ]
        + [
            dict(cyl=[2.4, 9.5], at=[x, y, -12], bevel=0.8, colour="#d9dadc", metal=True)
            for x, y in ((0, -4.0), (-4.0, 0), (0, 4.0))
        ],
        c="photo",
        src="xREAR+xWREAR",
        tol=0.5,
    ),
    material="black plastic shell, silver pins",
    colour="#2a2b2d",
    finish="satin",
    standard="XLR 3 pole male",
    detail=[
        "Pin 1 at the top, pin 3 at the side, pin 2 below.",
        "Beside the shell a small opening with the head of a black screw.",
    ],
    refs=[("M7", "place"), ("REAR", "both sockets straight on"), ("CREAR", "sockets close up")],
    build=["Tube with three pins.", "Rectangular opening on the right side, seen from the rear."],
    unknown=["depth"],
)
P.part(
    "usb_b",
    "USB type B socket with its steel plate",
    "socket",
    dict(w=AW(10.9, "shell", 0.2), hgt=AW(10.4, "shell", 0.2), recess=est(0.3, "shell ends just inside the panel", 0.4)),
    dims=dict(
        plate_w=AW(14.9, "opening", 0.2),
        plate_h=AW(13.8, "opening", 0.2),
        tab_w=AW(7.0, "round tab on top", 0.2),
        tab_top=AW(5.6, "above the opening", 0.3),
        tongue_w=AW(5.7, "tongue", 0.3),
        tongue_h=AW(3.2, "tongue", 0.3),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rr(14.9, 13.8, 0.9),
                h=0.3,
                holes=[[[-5.45, 5.0], [5.45, 5.0], [5.45, -2.8], [2.8, -5.4], [-2.8, -5.4], [-5.45, -2.8]]],
                at=[0, 0, WP - 0.5],
                colour="#3c3d3f",
            ),
            dict(
                xy=[[-3.5, -6.8], [3.5, -6.8]]
                + [
                    [round(3.5 * math.cos(math.radians(a)), 2), round(-9.0 - 3.5 * math.sin(math.radians(a)), 2)]
                    for a in range(0, 181, 15)
                ],
                h=0.3,
                at=[0, 0, WP - 0.5],
                colour="#3c3d3f",
            ),
            dict(
                xy=[[-5.45, 5.0], [5.45, 5.0], [5.45, -2.8], [2.8, -5.4], [-2.8, -5.4], [-5.45, -2.8]],
                h=6,
                holes=[[[-4.2, 3.8], [4.2, 3.8], [4.2, -2.3], [2.3, -4.1], [-2.3, -4.1], [-4.2, -2.3]]],
                at=[0, 0, WP - 6.3],
                colour="#c9cbcd",
                metal=True,
            ),
            dict(box=[8.8, 8.4, 0.4], at=[0, 0, WP - 6.3], colour="#d56a00"),
            dict(box=[5.7, 3.2, 5.0], at=[0, 0, WP - 6.0], colour="#f08a10"),
        ],
        c="photo",
        src="xREAR",
        tol=0.4,
    ),
    material="steel shell, orange plastic inside",
    colour="#c9cbcd",
    finish="bright",
    standard="USB type B",
    maker_part="300-S1-2069",
    refs=[("M7", "place"), ("REAR", "socket straight on"), ("SREAR", "socket in the rear view")],
    build=[
        "Dark plate with a round tab for its screw.",
        "Steel shell with two cut corners at the top.",
        "Orange insert with a tongue.",
    ],
    unknown=["depth"],
)
P.part(
    "dc_jack",
    "DC IN socket",
    "socket",
    dict(w=AW(9.1, "body", 0.2), hgt=AW(10.7, "body", 0.2), recess=est(1.5, "body behind the opening", 0.8)),
    dims=dict(
        opening_w=AW(12.0, "opening", 0.2),
        opening_h=AW(14.0, "opening", 0.2),
        hole_dia=AW(5.9, "hole", 0.2),
        pin_dia=AW(1.6, "pin", 0.3),
    ),
    look=dict(type="socket", style="dc"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(12.0, 14.0, 0.3), h=0.9, holes=[rr(10.9, 12.9, 0.2)], at=[0, 0, WP - 0.9], colour="#1c1c1e"),
            dict(box=[11.6, 13.6, 0.3], at=[0, 0, WP - 3.0], colour="#050506"),
            dict(xy=rr(9.1, 10.7, 0.3), h=8, holes=[circ(5.9, 0, -0.9)], at=[0, 0, WP - 9.5], colour="#1f1f21"),
            dict(cyl=[6.2, 0.4], at=[0, -0.9, WP - 9.5], colour="#040405"),
            dict(cyl=[1.6, 7], at=[0, -0.9, WP - 9.3], bevel=0.5, colour="#c9cacc", metal=True),
        ],
        c="photo",
        src="xREAR+xWREAR",
        tol=0.4,
    ),
    material="black plastic, nickel pin",
    colour="#1f1f21",
    finish="satin",
    standard="DC jack, 5 V, plus in the middle",
    maker_part="420-CDMIX1-078",
    refs=[("M7", "place"), ("REAR", "jack straight on"), ("SREAR", "jack in the rear view")],
    build=["Square opening, body behind it with a round hole and a pin."],
    unknown=["depth"],
)
P.part(
    "power_switch",
    "ON / STANDBY key in its frame",
    "button",
    dict(
        w=AW(23.4, "frame", 0.2),
        d=AW(18.0, "frame, up the wall", 0.2),
        hgt=AW(18.0, "frame", 0.2),
        protrude=drw(2.4, "M7", "plan view: ends of the frame", 0.15),
    ),
    dims=dict(
        frame_middle_out=drw(1.21, "M7", "plan view", 0.15),
        key_w=AW(15.3, "key", 0.3),
        key_h=AW(11.6, "key", 0.3),
        key_out=drw(1.70, "M7", "plan view", 0.15),
        gap_w=AW(17.3, "dark gap", 0.3),
        gap_h=AW(13.4, "dark gap", 0.3),
        cheek_w=AW(2.0, "raised cheek at each end", 0.2),
    ),
    look=dict(type="button", style="rocker power", cap_color="#3a3a3c"),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rr(23.4, 18.0, 1.0), h=2.0, holes=[rr(17.3, 13.4, 1.2)], at=[0, 0, WP], colour="#151516")]
        + [dict(box=[2.0, 17.6, 3.2], r=0.9, bevel=0.6, at=[s * 10.6, 0, WP], colour="#151516") for s in (-1, 1)]
        + [
            dict(box=[17.2, 13.3, 0.3], at=[0, 0, -3], colour="#040405"),
            dict(box=[15.3, 11.6, 4.7], r=0.9, bevel=0.4, at=[0, 0, -3], colour="#333335"),
        ],
        c="drw",
        src="M7+xREAR",
        tol=0.4,
    ),
    material="black plastic",
    colour="#151516",
    finish="satin",
    motion=dict(kind="push push", axis="y", travel_mm=est(2, "usual power key", 1)),
    maker_part="100-HDJ2000-1641",
    refs=[
        ("M7", "plan and rear drawing"),
        ("REAR", "key straight on"),
        ("REAR", "key and white frame on the white unit"),
        page("power-knob", "100-HDJ2000-1641", "power key"),
    ],
    build=["Frame with a raised cheek at each end, so that the key is not hit by mistake.", "Rounded key in a dark gap."],
    unknown=["which of the two places the pictures show"],
)
P.part(
    "kensington_slot",
    "Security slot",
    "socket",
    dict(w=AW(5.3, "outer edge", 0.2), hgt=AW(9.2, "outer edge", 0.2), recess=est(4, "usual depth of the slot", 1.5)),
    dims=dict(slot_w=AW(3.4, "hole", 0.2), slot_h=AW(7.4, "hole", 0.2)),
    look=dict(type="socket", style="kensington"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(5.3, 9.2, 1.4), h=1.2, holes=[rr(3.4, 7.4, 0.8)], at=[0, 0, WP - 1.2], colour="#2c2c2e"),
            dict(box=[3.6, 7.6, 0.3], at=[0, 0, WP - 4], colour="#030303"),
        ],
        c="photo",
        src="xREAR",
        tol=0.3,
    ),
    material="opening in the case, steel plate behind (est)",
    colour="#2c2c2e",
    finish="satin edge",
    standard="std: security slot 3 x 7 mm",
    refs=[("M7", "place"), ("REAR", "slot straight on"), ("SREAR", "slot in the rear view")],
    build=["Rounded slot with a dished edge."],
    unknown=["depth"],
)
P.part(
    "cord_hook",
    "Cord hook beside the DC jack",
    "other",
    dict(w=AW(18.4, "foot", 0.2), hgt=AW(21.4, "z 13.3 to 34.7", 0.2), protrude=drw(6.30, "M7", "plan view", 0.15)),
    dims=dict(
        arm_w=drw(17.53, "M7", "plan view", 0.15),
        top_w=AW(11.0, "between the round corners at the top", 0.4),
        foot_h=AW(9.7, "z 13.3 to 23.0", 0.3),
        scoop_w=AW(14.6, "hollow with the screw", 0.4),
        scoop_h=AW(6.2, "z 15.0 to 21.2", 0.3),
        steps_out=[drw(v, "M7", "plan view", 0.2) for v in (1.8, 3.04, 4.3, 5.1, 5.82)],
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[18.4, 9.7, 1.8], r=0.6, at=[0, 5.85, WP]),
            dict(
                xy=[[-8.6, 9.5], [8.6, 9.5], [8.6, -1.0], [6.0, -9.4], [5.0, -10.5], [-4.2, -10.5], [-5.2, -9.4], [-8.3, -1.0]],
                h=5.5,
                at=[0, 0, 0.8],
            ),
            dict(
                cut=True,
                xy=[[-7.3, 11.5], [7.3, 11.5], [7.3, 4.6], [6.4, 3.2], [4.8, 2.75], [-4.8, 2.75], [-6.4, 3.2], [-7.3, 4.6]],
                h=6,
                at=[0, 0, 2.3],
            ),
            dict(cut=True, box=[9, 7.5, 3.2], at=[0, -8.2, -0.2]),
        ],
        c="drw",
        src="M7+xREAR",
        tol=0.6,
    ),
    material="black plastic (est ABS)",
    colour="#1d1d1f",
    finish="satin, bright edge line",
    maker_part="100-S1-3000",
    detail=[
        "The cable of the AC adapter is laid behind the arm so that the plug is not pulled out.",
        "Its screw sits in a hollow at the lower end.",
    ],
    refs=[
        ("M7", "plan and rear drawing"),
        ("REAR", "hook straight on"),
        ("REAR", "hook on the white unit"),
        page("strain-relief-bush", "100-S1-3000", "cord hook"),
    ],
    build=[
        "Foot plate on the panel, arm in front of it that leaves a gap for the cable.",
        "Hollow with the screw in the lower end.",
    ],
    unknown=["width of the gap for the cable"],
)

# ---- screws --------------------------------------------------------------------------------------------------------------
cross = lambda w, l, z, c="#030304", t=45: [
    dict(box=[l, w, 0.5], at=[0, 0, z], turn=t, colour=c),
    dict(box=[w, l, 0.5], at=[0, 0, z], turn=t, colour=c),
]


def screw(id, name, dia, h, hole, colour, refs, maker, detail, metal=False, z=0.0, slot=(1.0, 3.2), std=None, drawn=None):
    r = float(dia) / 2
    body = (
        [dict(rz=[[0, z - 1.6], [r * 0.5, z - 1.6], [r, z - 0.25], [r, z], [0, z]], colour=colour, metal=metal)]
        if drawn == "flat"
        else [
            dict(
                rz=[
                    [0, z - 1],
                    [r, z - 1],
                    [r, z + float(h) * 0.5],
                    [r * 0.75, z + float(h) * 0.85],
                    [r * 0.4, z + float(h)],
                    [0, z + float(h)],
                ],
                colour=colour,
                metal=metal,
            )
        ]
    )
    top = z if drawn == "flat" else z + float(h)
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=h),
        dims=dict(
            **({"opening_dia": hole} if hole else {}),
            cross_w=est(slot[0], "read by eye", 0.2),
            cross_len=est(slot[1], "read by eye", 0.3),
        ),
        look=dict(type="screw", style="phillips"),
        profile=dict(kind="solids", solids=body + cross(slot[0], slot[1], top - 0.47), c="photo", src="xTOP", tol=0.3),
        material="steel, black" if not metal else "steel, zinc plated",
        colour=colour,
        finish="satin black" if not metal else "bright",
        maker_part=maker,
        detail=detail,
        refs=refs,
        build=["Head with a cross slot.", "The cross stands at any angle, turn every screw a little."],
        unknown=["size of the driver"],
    )


screw(
    "screw_m3",
    "Black countersunk screw of the top sheet, M3",
    drw(5.4, "xX3", "heads in the exploded view", 0.2),
    est(0.1, "level with the sheet", 0.15),
    photo(5.7, "xTOP", "dark ring round the heads", 0.2),
    "#1f1f20",
    [("S1", "33 , screw"), ("TOP", "heads from above"), ("CPAD", "head beside the pads")],
    "602-HP1010K-182",
    ["33 in the top sheet; the cross is deep and wide."],
    drawn="flat",
    slot=(1.05, 3.0),
)
screw(
    "screw_plate",
    "Black screw of the crossfader plate, M3 x 10",
    photo(5.5, "xTOP", "two heads", 0.2),
    est(0.1, "level with the plate", 0.15),
    None,
    "#1f1f20",
    [("S1", "two , screw"), ("TOP", "heads from above")],
    "602-CTF3010-698B",
    ["Two; loosen them to change the crossfader."],
    drawn="flat",
    slot=(1.05, 3.0),
)
screw(
    "screw_wall",
    "Screw of the front and rear panel",
    AF(4.3, "head", 0.2),
    est(0.8, "pan head", 0.4),
    None,
    "#232325",
    [("FRONT", "two heads in the front wall"), ("REAR", "four heads in the rear wall"), ("S2", ", screw")],
    "602-MP3-324",
    ["Black on this model.", "It sits in a round hollow 6.8 to 7.2 mm wide."],
    z=WP - 1.2,
    slot=(0.8, 2.7),
)
screw(
    "screw_small",
    "Small black screw (USB plate and XLR sockets)",
    AW(3.4, "head", 0.2),
    est(0.7, "pan head", 0.3),
    None,
    "#232325",
    [("REAR", "screw over the USB socket"), ("S2", ", screw")],
    "602-MK7-131",
    ["Black pan head."],
    z=WP - 0.2,
    slot=(0.7, 2.2),
)
screw(
    "screw_hook",
    "Black screw of the cord hook",
    AW(5.8, "head", 0.2),
    est(1.4, "pan head", 0.5),
    None,
    "#2a2a2c",
    [("REAR", "screw in the hollow of the hook"), ("S2", ", screw")],
    "602-BTB3012-446B",
    ["Black pan head in the hollow of the hook."],
    z=1.8,
    slot=(1.1, 3.6),
)
screw(
    "screw_bottom",
    "Screw of the bottom case, 3 x 12",
    drw(5.2, "xX4", "heads in the exploded view", 0.5),
    est(0.3, "sunk in its hole", 0.5),
    None,
    "#232325",
    [
        ("S2", "21 posts in the bottom case, screw"),
        dict(source="spare part", url=PG + "screw-602-ptp3012-571-ha/", shows="spare part 602-PTP3012-571: the screw"),
    ],
    "602-PTP3012-571",
    ["21, from below; the heads sit at the end of deep wells."],
    slot=(1.0, 3.0),
)

P.part(
    "rating_label",
    "Serial number label under the case",
    "label",
    dict(
        w=photo(50.5, "UU", "edges on the solved underside photo", 1),
        d=photo(21, "UU", "edges on the solved underside photo", 1),
        h=est(0.1, "usual foil", 0.05),
    ),
    look=dict(type="label"),
    material="printed foil (est)",
    colour="#e9e9e6",
    finish="satin white, black print",
    detail=[
        "Three lines: MFD. with the month, SER NO. with the number, a bar code under them.",
        "The rating data (5 V, 3.0 A) are printed on the case beside it, not here.",
    ],
    refs=[
        ("xUA", "sister unit DDJ-SX, same piece: label on the underside"),
        ("xUB", "sister unit DDJ-SX, same piece: label on the underside"),
        ("S2", "label drawn under the bottom case"),
        ("S4", "parts list"),
    ],
    build=["Thin white rectangle on the underside; write your own number or leave it blank."],
    unknown=["its small words"],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
P.place("bottom_case", "case", W / 2, D / 2, FOOT)
P.place("top_cover", "top_cover", W / 2, D / 2, H - SHEET)
XE = round(xm + HW, 3)
P.place(
    "cover_end",
    "cover_end_left",
    drw(XE, "M7", "F184", 0.2),
    D / 2,
    drw(21.55, "M7", "lower edge of the sheet", 0.8),
    parent="top_cover",
)
P.place(
    "cover_end",
    "cover_end_right",
    drw(664 - XE, "M7", "F184", 0.2),
    D / 2,
    drw(21.55, "M7", "lower edge of the sheet", 0.8),
    rot=180,
    parent="top_cover",
)
P.place(
    "front_panel", "front_panel", W / 2, D - SINK - 0.2, drw(8.50, "M7", "F178, the same outline in front", 0.15), parent="case"
)
P.place("rear_panel", "rear_panel", W / 2, SINK + 0.2, drw(8.50, "M7", "F178", 0.15), parent="case")
for r, y in (("rear", 27.4), ("front", 313.4)):
    for n, x in (("left", 54.05), ("middle", 331.95), ("right", 609.95)):
        P.place(
            "foot",
            f"foot_{r}_{n}",
            drw(x, "M8", "foot in the front drawing", 0.3),
            photo(y, "xUA+xUB", "two solved underside photos", 0.7),
            0,
            parent="case",
        )
P.place("fader_plate", "mixer.fader_plate", X["F226"].x, X["F226"].y, H - SHEET)

# ---- placement: decks (the right deck repeats the left one, DX further to the right) ------------------------------------------
FXK = (("F2204", "F2130", 57.50), ("F2207", "F2003", 96.63), ("F2210", "F2071", 135.76), ("F2213", "F2203", 174.89))
CAPT = (
    ("hot_cue", "HOT CUE", "CUE LOOP", "F1878", "c"),
    ("roll", "ROLL", "SAVED LOOP", "F1882", "d"),
    ("slicer", "SLICER", "SLICER LOOP", "F1886", "e"),
    ("sampler", "SAMPLER", "VELOCITY SAMPLER", "F1890", "f"),
)
for s, dx, n in (("deck_left", 0.0, (1, 3)), ("deck_right", DX, (2, 4))):
    at = lambda f: (T[f].x + dx, T[f].y) if dx else (T[f].x, T[f].y)
    xy = lambda x, y, how: (drw(x, "M10", how, 0.15) + dx if dx else drw(x, "M10", how, 0.15), drw(y, "M10", how, 0.15))
    m = lambda q: dict(manual_ref=f"deck {q}")
    fx = "FX1" if not dx else "FX2"
    for i, (k, _, x) in enumerate(FXK):
        P.put(
            "knob" if i < 3 else "knob_beats",
            f"{s}.fx_knob{i + 1}" if i < 3 else f"{s}.fx_beats",
            xy(x, 21.65, "middle of the skirt"),
            s,
            f"{fx} parameter {i + 1}" if i < 3 else f"{fx} beats",
            label=str(i + 1) if i < 3 else "BEATS",
            scale=dict(dots=9, r_mm=9.8, end_dashes=2) if i < 3 else dict(dots=12, r_mm=9.8),
            manual_ref=f"effect {1 if i < 3 else 2}",
        )
        P.put(
            "key_fx",
            f"{s}.fx_on{i + 1}" if i < 3 else f"{s}.fx_tap",
            at(k),
            s,
            f"{fx} on {i + 1}" if i < 3 else f"{fx} tap",
            cap_text="ON" if i < 3 else "TAP",
            sublabel="FX SELECT" if i < 3 else "FX MODE",
            manual_ref=f"effect {3 if i < 3 else 4}",
        )
    if not dx:
        P.put("key_panel", f"{s}.panel_select", at("F1"), s, "Panel select", label="PANEL SELECT", **m("s"))
    P.place("strip_tray", f"{s}.strip_tray", at("F222")[0], at("F222")[1], H)
    P.put(
        "needle_strip",
        f"{s}.needle_search",
        (at("F222")[0], photo(65.35, "TOP", "middle of the panel", 0.2)),
        s,
        "Needle search",
        label="NEEDLE SEARCH",
        z_base=H + STRIP - 1.0,
        inside=True,
        **m("3"),
    )
    for part, i, f, name, cap, lab, sub, q in (
        ("key_censor", "censor", "F146", "Censor", None, "CENSOR", "REVERSE", "r"),
        ("key_shift", "shift", "F203", "Shift", "SHIFT", None, None, "l"),
        ("key_keylock", "key_lock", "F2217", "Key lock / tempo reset", None, "KEY LOCK / TEMPO RESET", "TEMPO RANGE", "5"),
    ):
        c = at(f)
        P.place("key_well", f"{s}.{i}_frame", c[0], c[1], H)
        P.put(
            part,
            f"{s}.{i}",
            c,
            s,
            name,
            cap_text=cap,
            label=lab,
            sublabel=sub,
            inside=True,
            **(dict(cap_icon="note" if i == "key_lock" else "crossed-out dial") if not cap else {}),
            **m(q),
        )
    P.put(
        "key_grid",
        f"{s}.grid_adjust",
        at("F154"),
        s,
        "Beat grid: adjust",
        label="ADJUST",
        sublabel="SET",
        group_label="GRID",
        **m("o"),
    )
    P.put(
        "key_grid",
        f"{s}.grid_slide",
        at("F157"),
        s,
        "Beat grid: slide",
        label="SLIDE",
        sublabel="CLEAR",
        group_label="GRID",
        **m("p"),
    )
    P.place("slip_ring", f"{s}.slip_ring", at("F194")[0], at("F194")[1], H)
    P.put("key_slip", f"{s}.slip", at("F194"), s, "Slip", label="SLIP", sublabel="VINYL", **m("q"))
    P.place("deck_plate", f"{s}.deck_plate", at("F208")[0], at("F208")[1], H - 1.5)
    P.put(
        "key_deck",
        f"{s}.deck_{n[0]}",
        at("F213"),
        s,
        f"Deck {n[0]}",
        cap_text=str(n[0]),
        group_label="DECK",
        inside=True,
        **m("m"),
    )
    P.put(
        "key_deck_white",
        f"{s}.deck_{n[1]}",
        at("F218"),
        s,
        f"Deck {n[1]}",
        cap_text=str(n[1]),
        group_label="DECK",
        inside=True,
        note="press both keys for DUAL",
        **m("m"),
    )
    P.place("slot_ring", f"{s}.flip_slot_ring", at("F2951")[0], at("F2951")[1], H)
    P.put("key_slot", f"{s}.flip_slot", at("F2951"), s, "Flip slot", label="SLOT", sublabel="SAVE", group_label="FLIP")
    P.put(
        "key_flip_rec",
        f"{s}.flip_rec",
        at("F2989"),
        s,
        "Flip record",
        cap_icon="record",
        label="REC",
        sublabel="LOOP",
        group_label="FLIP",
    )
    P.put(
        "key_flip_start",
        f"{s}.flip_start",
        at("F2994"),
        s,
        "Flip start",
        cap_icon="play",
        label="START",
        sublabel="ON/OFF",
        group_label="FLIP",
    )
    P.place("jog_ring", f"{s}.jog_ring", at("F263")[0], at("F263")[1], H)
    P.put("jog_rim", f"{s}.jog", at("F263"), s, "Jog dial", **m("1"))
    P.place("jog_plate", f"{s}.jog_plate", at("F263")[0], at("F263")[1], H + 14.6, parent=f"{s}.jog")
    P.place("jog_display", f"{s}.jog_display", at("F266")[0], at("F266")[1], H + 14.6, parent=f"{s}.jog")
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        (T["F2286"].x + dx, drw(150.11, "M10", "middle of the travel", 0.2)),
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=T["F2286"].x + dx, y0=T["F2286"].y0, y1=T["F2286"].y1, w=T["F2286"].w),
        scale=dict(
            x0=200.1 + float(dx),
            x1=220.3 + float(dx),
            y0=100.11,
            y1=200.11,
            ticks=21,
            major_every=10,
            line_mm=0.5,
            major_line_mm=1.0,
        ),
        **m("4"),
    )
    P.put("takeover_led", f"{s}.takeover_minus", at("F2227"), s, "Takeover light, rear", **m("6"))
    P.put("takeover_led", f"{s}.takeover_plus", at("F2226"), s, "Takeover light, front", rot_deg=180, **m("6"))
    P.place("sync_ring", f"{s}.sync_ring", at("F182")[0], at("F182")[1], H)
    P.put("key_sync", f"{s}.sync", at("F182"), s, "Sync", cap_text="SYNC", sublabel="SYNC OFF", **m("k"))
    P.place("transport_ring", f"{s}.cue_ring", at("F167")[0], at("F167")[1], H)
    P.put("key_cue", f"{s}.cue", at("F167"), s, "Cue", cap_text="CUE", sublabel="|◄", **m("j"))
    P.place("transport_ring", f"{s}.play_ring", at("F173")[0], at("F173")[1], H)
    P.put(
        "key_play",
        f"{s}.play",
        at("F173"),
        s,
        "Play / pause",
        cap_icon="play_pause",
        cap_text="►/II",
        label="PLAY/PAUSE",
        sublabel="STUTTER",
        **m("i"),
    )
    for i, cap, sub, f, q in CAPT:
        P.put(
            "key_mode",
            f"{s}.mode_{i}",
            at(f),
            s,
            f"{cap.title()} mode",
            cap_text=cap,
            sublabel=sub,
            group_label="PAD MODE",
            note=f'lit {dict(hot_cue="red", roll="green", slicer="off", sampler="blue")[i]} on the maker picture; every colour is possible',
            **m(q),
        )
    for i, f in enumerate(("F1869", "F1872", "F1863", "F1866", "F1857", "F1860", "F1851", "F1854")):
        P.put(
            "pad",
            f"{s}.pad{i + 1}",
            at(f),
            s,
            f"Pad {i + 1}",
            note="on the maker picture "
            + ("red", "green", "white", "blue", "yellow", "blue", "magenta", "green")[i]
            + "; every colour is possible",
            **m("g"),
        )
    P.put(
        "key_autoloop",
        f"{s}.auto_loop",
        at("F1892"),
        s,
        "Auto loop",
        cap_text="AUTO LOOP",
        sublabel="LOOP ACTIVE",
        group_label="LOOP",
        **m("7"),
    )
    for f, y, (a, b) in (
        (
            "F1896",
            "F1900",
            (
                ("loop_half", "Loop half", "1/2X", "LOOP SHIFT", "8", "F1900"),
                ("loop_double", "Loop double", "2X", "LOOP SHIFT", "9", "F1897"),
            ),
        ),
        (
            "F1910",
            "F1914",
            (
                ("loop_in", "Loop in", "IN", "SLOT SELECT", "a", "F1914"),
                ("loop_out", "Loop out", "OUT", "RELOOP /EXIT", "b", "F1911"),
            ),
        ),
        (
            "F1903",
            "F1907",
            (
                ("param_left", "Parameter back", "◄", "PARAMETER2", "h", "F1907"),
                ("param_right", "Parameter on", "►", "PARAMETER2", "h", "F1904"),
            ),
        ),
    ):
        P.place("loop_saddle", f"{s}.{a[0]}_bridge", at(f)[0], at(f)[1], H)
        for i, name, cap, sub, q, g in (a, b):
            P.put(
                "key_loop",
                f"{s}.{i}",
                at(g),
                s,
                name,
                cap_text=cap,
                sublabel=sub,
                label="PARAMETER1" if "param" in i else None,
                **m(q),
            )

# ---- placement: mixer ----------------------------------------------------------------------------------------------------
CH = (
    (3, 250.0, "F1177", "F1157", "F1231", "F1234", "F222", "F849", 250.01, "TRACK#", -1),
    (1, 291.0, "F1180", "F1161", "F1237", "F1240", "F227", "F917", 290.76, "BPM", -1),
    (2, 373.0, "F1183", "F1169", "F1247", "F1250", "F223", "F985", 372.94, "SONG", 1),
    (4, 414.0, "F1186", "F1173", "F1253", "F1256", "F236", "F1111", 413.90, "ARTIST", 1),
)
mxy = lambda x, y, how="middle of the skirt": (drw(x, "M11", how, 0.15), drw(y, "M11", how, 0.15))
MS = "mixer"
mr = lambda q: dict(manual_ref=f"mixer {q}")
LEDS = ["#ff3a2a", "#ffb000", "#ffb000", "#ffb000", "#a8ee10", "#a8ee10", "#a8ee10", "#a8ee10", "#a8ee10", "#a8ee10"]
for c, x, load, cue, f1, f2, met, slot, sx, sub, side in CH:
    P.put(
        "key_load" if c > 2 else "key_load_blue",
        f"mixer.load_{c}",
        X[load],
        MS,
        f"Load to deck {c}",
        cap_text="LOAD",
        label="INST. DOUBLES",
        sublabel=sub,
        manual_ref="browser 1",
    )
    P.put("key_fxassign", f"mixer.fx1_ch{c}", X[f1], MS, f"FX 1 on channel {c}", cap_text="1", label="FX", **mr("1"))
    P.put("key_fxassign", f"mixer.fx2_ch{c}", X[f2], MS, f"FX 2 on channel {c}", cap_text="2", label="FX", **mr("2"))
    P.put(
        "knob_level",
        f"mixer.trim_{c}",
        mxy(x, 59.90),
        MS,
        f"Trim, channel {c}",
        label="TRIM",
        scale=dict(dots=9, r_mm=9.8, low="-∞", high="+9"),
        **mr("3"),
    )
    for i, y in (("hi", 87.91), ("mid", 115.90), ("low", 143.90)):
        P.put(
            "knob",
            f"mixer.{i}_{c}",
            mxy(x, y),
            MS,
            f"EQ {i.upper()}, channel {c}",
            label=i.upper(),
            scale=dict(dots=8, centre_mark=True, r_mm=9.8, low="-26", high="+6"),
            **mr("4"),
        )
    P.put(
        "knob_filter",
        f"mixer.filter_{c}",
        mxy(x, 171.90),
        MS,
        f"Filter, channel {c}",
        label="FILTER",
        scale=dict(arc=True, arc_r_mm=9.5, color="#c0303a", low="LPF", high="HPF"),
        **mr("6"),
    )
    mx = photo({3: 233.15, 1: 274.12, 2: 389.25, 4: 430.3}[c], "TOP", "middle of the lights", 0.15)
    P.put(
        "meter_lens",
        f"mixer.level_{c}",
        X[met],
        MS,
        f"Level, channel {c}",
        leds=dict(count=10, pitch=7.0, y0=84.1, columns=[mx], w=1.55, d=4.9, colors=LEDS, shape="rect"),
        **mr("5"),
    )
    P.put(
        "key_hcue",
        f"mixer.cue_{c}",
        X[cue],
        MS,
        f"Headphones cue, channel {c}",
        cap_text="CUE",
        sublabel="TAP",
        **(dict(label="MIC TALK OVER") if c > 2 else {}),
        **mr("7" if c > 2 else "8"),
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (X[slot].x, X[slot].y),
        MS,
        f"Channel fader {c}",
        slot=dict(x=X[slot].x, y0=X[slot].y0, y1=X[slot].y1, w=X[slot].w),
        scale=dict(
            x0=round(sx - 13.1, 2),
            x1=round(sx + 12.9, 2),
            y0=217.5,
            y1=262.5,
            ticks=11,
            major_every=10,
            line_mm=0.5,
            major_line_mm=1.0,
        ),
        sublabel="CH FADER START",
        **mr("9"),
    )
    P.put(
        "assign_switch",
        f"mixer.assign_{c}",
        mxy(x, 285.99, "middle of the frame"),
        MS,
        f"Crossfader assign, channel {c}",
        label="A THRU B",
        **mr("a"),
    )
P.place("browse_ring", "mixer.browse_ring", X["F1191"].x, X["F1191"].y, H)
P.put("browse_knob", "mixer.browse", X["F1191"], MS, "Browse, turn and push", manual_ref="browser 2")
P.put("key_back", "mixer.back", X["F1243"], MS, "Back", label="BACK", sublabel="VIEW", manual_ref="browser 3")
P.put(
    "key_back",
    "mixer.load_prepare",
    X["F1245"],
    MS,
    "Load prepare",
    label="LOAD PREPARE",
    sublabel="AREA",
    manual_ref="browser 4",
)
P.put(
    "knob_level",
    "mixer.master_level",
    mxy(332.0, 59.90),
    MS,
    "Master level",
    label="MASTER LEVEL",
    scale=dict(dots=6, bracket_deg=[60, 120], r_mm=9.8, low="-∞", high="0"),
    **mr("c"),
)
P.put(
    "knob_level",
    "mixer.booth_level",
    mxy(332.0, 143.90),
    MS,
    "Booth monitor level",
    label="BOOTH MONITOR LEVEL",
    scale=dict(dots=6, bracket_deg=[60, 120], r_mm=9.8, low="-∞", high="0"),
    **mr("e"),
)
P.put(
    "knob_level",
    "mixer.phones_mix",
    mxy(332.0, 171.70),
    MS,
    "Headphones mix",
    label="HEADPHONES MIX",
    scale=dict(dots=9, r_mm=9.8, low="CUE", high="MASTER"),
    **mr("f"),
)
for i, f, x in (("l", "F224", 324.63), ("r", "F238", 338.85)):
    P.put(
        "meter_lens_short",
        f"mixer.master_{i}",
        X[f],
        MS,
        f"Master level, {i.upper()}",
        leds=dict(
            count=5,
            pitch=7.0,
            y0=84.1,
            columns=[photo(x, "TOP", "middle of the lights", 0.15)],
            w=1.55,
            d=4.9,
            colors=["#ff3a2a", "#ffb000", "#a8ee10", "#a8ee10", "#a8ee10"],
            shape="rect",
        ),
        sublabel=i.upper(),
        **mr("d"),
    )
P.put("key_hcue", "mixer.master_cue", X["F1165"], MS, "Headphones cue: master", cap_text="MASTER CUE", **mr("g"))
P.put(
    "fader_cap",
    "mixer.sampler_volume",
    (X["F1043"].x, X["F1043"].y),
    MS,
    "Sampler volume",
    label="SAMPLER VOLUME",
    slot=dict(x=X["F1043"].x, y0=X["F1043"].y0, y1=X["F1043"].y1, w=X["F1043"].w),
    scale=dict(
        x0=318.9, x1=344.9, y0=217.5, y1=262.5, ticks=6, major_every=5, line_mm=0.5, major_line_mm=1.0, inner_color="#821c2c"
    ),
    **mr("h"),
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    X["F782"],
    MS,
    "Crossfader",
    cap=dict(
        w=X["F782"].w,
        d=X["F782"].h,
        h=Z(16.19, "as the channel cap", 0.1),
        color="#262628",
        finish="satin",
        line=True,
        line_color="#f4f4f4",
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(
        y=drw(320.48, "M11", "middle of the slot", 0.1),
        x0=drw(306.0, "M11", "F760", 0.1),
        x1=drw(358.0, "M11", "F760", 0.1),
        w=drw(3.0, "M11", "F760", 0.1),
    ),
    scale=dict(x0=310.5, x1=353.5, y0=307.58, y1=333.38, ticks=11, major_every=5, line_mm=0.5, major_line_mm=1.0),
    inside=True,
    motion=dict(kind="slide", axis="x", travel_mm=drw(43, "M11", "first to last line", 0.3)),
    **mr("b"),
)

# ---- placement: front and rear wall --------------------------------------------------------------------------------------
fz = lambda x, z, how="middle on the straight photo", t=0.2: (AF(x, how, t), AF(z, how, t))
rz = lambda x, z, how="middle on the straight photo", t=0.2: (AW(x, how, t), AW(z, how, t))
P.put(
    "jack_635",
    "front.phones_635",
    fz(115.9, 23.0),
    "front",
    "Headphones, 6.35 mm",
    face="front",
    label="HEADPHONES",
    manual_ref="front 1",
)
P.put(
    "jack_35",
    "front.phones_35",
    fz(141.0, 23.0),
    "front",
    "Headphones, 3.5 mm",
    face="front",
    label="HEADPHONES",
    manual_ref="front 1",
)
KF = 340.0 + 2.77 - 16.18  # the knob stands so far inside that its flat top is 2.77 out
for i, x, name, lab, q in (
    ("phones_level", 206.71, "Headphones level", "LEVEL", 2),
    ("crossfader_curve", 457.29, "Crossfader curve", "CROSS FADER CURVE", 5),
):
    P.place(
        "front_well", f"front.{i}_well", AF(x, "middle of the ring", 0.2), D, AF(23.0, "middle of the ring", 0.2), face="front"
    )
    P.put(
        "knob_level",
        f"front.{i}",
        fz(x, 23.0),
        "front",
        name,
        face="front",
        label=lab,
        face_y=round(KF, 2),
        protrude_mm=drw(
            2.77, "M7", "plan view: flat top, pushed in; pointer 3.27. Popped out it stands 6.96 out (deck drawing)", 0.4
        ),
        manual_ref=f"front {q}",
        note="pushed in, as on the pictures; it pops out when pressed",
    )
for c, x, w3, q in (
    (3, 250.0, "PC MIC1 CD", 3),
    (1, 291.0, "PC PHONO LINE", 4),
    (2, 373.0, "PC PHONO LINE", 4),
    (4, 414.0, "PC MIC2 CD", 3),
):
    P.put(
        "input_switch",
        f"front.input_{c}",
        fz(x, 21.55),
        "front",
        f"Input select, channel {c}",
        face="front",
        label=f"CH{c}",
        sublabel=w3,
        group_label="INPUT SELECT",
        manual_ref=f"front {q}",
    )
P.put(
    "xlr_out",
    "rear.master1_r",
    rz(613.5, 19.8),
    "rear",
    "Master out 1, right",
    face="rear",
    label="R",
    group_label="MASTER OUT1",
    manual_ref="rear 1",
)
P.put(
    "xlr_out",
    "rear.master1_l",
    rz(577.0, 19.8),
    "rear",
    "Master out 1, left",
    face="rear",
    label="L",
    group_label="MASTER OUT1",
    manual_ref="rear 1",
)
RCAS = (
    ("master2", 532.0, "Master out 2", "MASTER OUT2", 2),
    ("cd_ch4", 414.0, "CD in, channel 4", "CD", 5),
    ("phono_ch2", 373.0, "Phono / line in, channel 2", "PHONO/LINE", 6),
    ("phono_ch1", 291.0, "Phono / line in, channel 1", "PHONO/LINE", 6),
    ("cd_ch3", 250.0, "CD in, channel 3", "CD", 5),
)
for i, x, name, lab, q in RCAS:
    P.place("rca_well", f"rear.{i}_well", AW(x, "middle of the pair", 0.2), 0, AW(18.9, "middle of the pair", 0.2), face="rear")
    P.put(
        "rca_red",
        f"rear.{i}_r",
        rz(x + 7.0, 18.9),
        "rear",
        f"{name}, right",
        face="rear",
        label="R",
        group_label=lab,
        manual_ref=f"rear {q}",
    )
    P.put(
        "rca",
        f"rear.{i}_l",
        rz(x - 7.0, 18.9),
        "rear",
        f"{name}, left",
        face="rear",
        label="L",
        group_label=lab,
        manual_ref=f"rear {q}",
    )
P.put(
    "jack_635",
    "rear.booth_r",
    rz(504.5, 18.9),
    "rear",
    "Booth out, right",
    face="rear",
    label="R",
    group_label="BOOTH OUT",
    manual_ref="rear 3",
)
P.put(
    "jack_635",
    "rear.booth_l",
    rz(485.5, 18.9),
    "rear",
    "Booth out, left",
    face="rear",
    label="L",
    group_label="BOOTH OUT",
    manual_ref="rear 3",
)
P.put("jack_635", "rear.mic2", rz(441.5, 18.9), "rear", "Microphone 2", face="rear", label="MIC2", manual_ref="rear 4")
P.put(
    "gnd_post", "rear.signal_gnd", rz(332.0, 18.9), "rear", "Signal ground", face="rear", label="SIGNAL GND", manual_ref="rear 7"
)
P.put("combo", "rear.mic1", rz(212.0, 27.1), "rear", "Microphone 1, combo", face="rear", label="MIC1", manual_ref="rear 8")
P.put("kensington_slot", "rear.lock", rz(164.55, 23.8), "rear", "Security slot", face="rear", manual_ref="rear 9")
P.put("usb_b", "rear.usb", rz(129.05, 18.0), "rear", "USB", face="rear", label="USB", manual_ref="rear a")
P.put(
    "power_switch",
    "rear.power",
    rz(89.8, 19.0),
    "rear",
    "Standby / on",
    face="rear",
    label="STANDBY",
    sublabel="ON",
    manual_ref="rear b",
)
P.put("dc_jack", "rear.dc_in", rz(60.1, 17.95), "rear", "DC in", face="rear", label="DC IN", sublabel="5V", manual_ref="rear c")
P.place("cord_hook", "rear.cord_hook", AW(34.4, "middle of the foot", 0.2), 0, AW(24.0, "z 13.3 to 34.7", 0.2), face="rear")

# ---- placement: screws ---------------------------------------------------------------------------------------------------
TOPS = (
    (9.7, 10.1),
    (9.9, 107.0),
    (9.7, 218.5),
    (10.0, 328.6),
    (155.3, 10.4),
    (270.4, 10.6),
    (116.0, 79.4),
    (46.6, 106.7),
    (185.6, 107.0),
    (46.6, 218.6),
    (185.8, 213.8),
    (116.2, 261.7),
    (116.1, 332.8),
    (222.8, 329.5),
    (263.4, 320.4),
    (270.5, 171.9),
    (332.0, 292.1),
    (393.4, 10.4),
    (508.4, 10.4),
    (653.8, 10.3),
    (654.1, 106.5),
    (654.2, 219.2),
    (654.1, 329.0),
    (547.8, 79.4),
    (478.1, 107.2),
    (617.0, 107.0),
    (478.0, 219.4),
    (617.3, 214.0),
    (547.5, 262.2),
    (547.7, 333.0),
    (441.0, 329.6),
    (400.6, 320.5),
    (393.4, 171.9),
)  # rings found on the straightened maker picture
for i, (x, y) in enumerate(TOPS):
    P.place(
        "screw_m3",
        f"screw_top_{i + 1}",
        photo(x, "TOP", "middle of the head", 0.2),
        photo(y, "TOP", "middle of the head", 0.2),
        H,
        rot=(17 * i) % 90,
        parent="top_cover",
        face="top",
    )
for i, x in ((1, 278.1), (2, 385.6)):
    P.place(
        "screw_plate",
        f"screw_plate_{i}",
        photo(x, "TOP", "middle of the head", 0.2),
        photo(320.7, "TOP", "middle of the head", 0.2),
        H,
        rot=31 * i,
        parent="mixer.fader_plate",
        face="top",
    )
for i, x in ((1, 102.1), (2, 332.07)):
    P.place(
        "screw_wall",
        f"screw_front_{i}",
        AF(x, "middle of the head", 0.15),
        D,
        AF(21.14, "middle of the head", 0.15),
        rot=23 * i,
        face="front",
    )
for i, x in ((1, 116.07), (2, 230.89), (3, 346.89), (4, 461.97)):
    P.place(
        "screw_wall",
        f"screw_rear_{i}",
        AW(x, "middle of the head", 0.15),
        0,
        AW(14.52, "middle of the head", 0.15),
        rot=19 * i,
        face="rear",
    )
P.place(
    "screw_small",
    "screw_usb",
    AW(129.05, "middle of the head", 0.15),
    0,
    AW(26.95, "middle of the head", 0.2),
    rot=45,
    face="rear",
)
P.place(
    "screw_hook",
    "screw_cord_hook",
    AW(33.85, "middle of the head", 0.2),
    0,
    AW(17.3, "middle of the head", 0.2),
    rot=30,
    face="rear",
)
for i, x in (("l", 564.4), ("r", 600.9)):
    P.place(
        "screw_small",
        f"screw_xlr_{i}",
        AW(x, "black head in the opening beside the shell", 0.6),
        0,
        AW(19.9, "black head in the opening beside the shell", 0.4),
        rot=20,
        face="rear",
    )

for i, (x, y) in enumerate(POSTS):
    P.place(
        "screw_bottom",
        f"screw_bottom_{i + 1}",
        photo(x, "UU", "hole on the solved underside photo; the exploded view gives it within 1 to 2 mm", 0.8),
        photo(y, "UU", "hole on the solved underside photo; the exploded view gives it within 1 to 2 mm", 0.8),
        drw(20.5, "xX4", "end of the well: post 22.8 mm high less its floor", 3),
        rot=(29 * i) % 90,
        parent="case",
        face="bottom",
    )
P.place(
    "rating_label",
    "rating_label",
    photo(60.8, "UU", "middle of the foil on the solved underside photo", 0.8),
    photo(158.5, "UU", "middle of the foil on the solved underside photo", 0.8),
    FOOT,
    parent="case",
    face="bottom",
)

# ---- printing on the top (white; second functions dark on grey fields) -------------------------------------------------------
INK, REDP = "#131314", "#c0303a"


def say(t, x0, y0, x1, y1, src="M10", dx=0.0, face="top", **k):
    P.print(
        "printed_text",
        [round(x0 + dx, 2), y0, round(x1 + dx, 2), y1],
        src,
        face=face,
        text=t,
        size_mm=round(y1 - y0, 2),
        color=k.pop("color", WHITE),
        **k,
    )


def ruled(x0, y0, x1, y1, mm, src="M10", dx=0.0, color=WHITE, face="top", **k):
    P.print(
        "printed_line",
        [
            round(min(x0, x1) + dx - (mm / 2 if x0 == x1 else 0), 2),
            round(min(y0, y1) - (mm / 2 if y0 == y1 else 0), 2),
            round(max(x0, x1) + dx + (mm / 2 if x0 == x1 else 0), 2),
            round(max(y0, y1) + (mm / 2 if y0 == y1 else 0), 2),
        ],
        src,
        face=face,
        points=[[round(x0 + dx, 2), y0], [round(x1 + dx, 2), y1]],
        line_mm=mm,
        color=color,
        **k,
    )


def path(points, mm, src="M10", dx=0.0, color=WHITE, face="top", **k):
    q = [[round(x + dx, 2), y] for x, y in points]
    P.print(
        "printed_lines",
        [min(a for a, _ in q), min(b for _, b in q), max(a for a, _ in q), max(b for _, b in q)],
        src,
        face=face,
        points=q,
        line_mm=mm,
        color=color,
        **k,
    )


def field(f, src="M10", dx=0.0, color=GREY, face="top", **k):
    P.print(
        "printed_box",
        [round(f.x0 + dx, 2), f.y0, round(f.x1 + dx, 2), f.y1],
        src,
        face=face,
        color=color,
        corner_r=k.pop("corner_r", 0.4),
        **k,
    )


def dots(cx, cy, src, dx=0.0, skip=(), dash=True, n=range(-120, 121, 30)):
    P.print(
        "printed_dots",
        [round(cx + dx - 10.5, 2), round(cy - 10.5, 2), round(cx + dx + 10.5, 2), round(cy + 10.5, 2)],
        src,
        centre=[round(cx + dx, 2), cy],
        r_mm=9.8,
        dot_mm=1.0,
        angles_deg=[a for a in n if a not in skip],
        end_dashes=dict(angles_deg=[-150, 150], r0=7.8, r1=10.5, w=0.5) if dash else None,
        color=WHITE,
        note="angles from the rear edge, clockwise",
    )


JX, JY = 116.21, 162.99


def bow(dx, r_outer, arcs, color=WHITE, **k):
    P.print(
        "printed_arc",
        [round(JX + dx - r_outer, 2), round(JY - r_outer, 2), round(JX + dx + r_outer, 2), round(JY + r_outer, 2)],
        "M10",
        centre=[round(JX + dx, 2), JY],
        r_outer=r_outer,
        arcs=arcs,
        color=color,
        **k,
    )


WORDS1 = [
    ("1", 56.7, 7.42, 57.72, 9.85),
    ("2", 95.77, 7.37, 97.44, 9.85),
    ("3", 134.88, 7.37, 136.59, 9.9),
    ("BEATS", 169.59, 7.29, 180.41, 9.9),
    ("NEEDLE SEARCH", 45.95, 77.94, 74.13, 80.55),
    ("GRID", 18.06, 82.95, 26.32, 85.56),
    ("ADJUST", 15.67, 89.55, 29.15, 92.16),
    ("SLIDE", 17.41, 109.55, 27.08, 112.16),
    ("PAD", 107.13, 246.6, 113.86, 249.09),
    ("MODE", 115.2, 246.54, 125.25, 249.15),
    ("LOOP", 202.05, 246.54, 211.25, 249.15),
    ("PLAY/PAUSE", 8.67, 297.54, 30.72, 300.15),
    ("PARAMETER1", 195.39, 308.0, 217.78, 310.48),
    ("KEY", 199.61, 53.29, 205.73, 55.52),
    ("LOCK", 198.66, 56.35, 206.96, 58.69),
    ("TEMPO", 211.64, 53.24, 222.57, 55.59),
    ("RESET", 212.23, 56.38, 222.16, 58.73),
    ("CENSOR", 14.97, 56.1, 29.24, 58.78),
    ("SLIP", 173.61, 84.72, 180.9, 87.33),
    ("TEMPO", 204.07, 92.52, 216.17, 95.13),
    ("0", 196.94, 148.85, 198.63, 151.37),
    ("+", 195.25, 198.86, 197.74, 201.36),
    ("DUAL", 5.37, 162.07, 10.89, 164.09),
    ("FLIP", 207.0, 213.71, 213.79, 216.14),
    ("SLOT", 178.23, 219.36, 186.03, 221.71),
    ("START", 210.03, 219.36, 219.56, 221.71),
    ("REV", 64.75, 239.61, 71.44, 242.09),
    ("FWD", 160.56, 239.71, 168.21, 242.19),
    ("+", 162.95, 236.12, 165.37, 238.54),
    ("◄", 194.87, 267.2, 197.04, 268.94),
    ("BEATS", 201.91, 266.9, 211.66, 269.25),
    ("►", 216.4, 267.2, 218.57, 268.94),
    ("4BEAT", 195.57, 285.7, 204.53, 287.74),
    ("QUANTIZE", 62.57, 264.1, 76.3, 266.32),
]
FIELDS = [
    ("F1926", [("FX SELECT", 50.05, 49.6, 65.02, 51.69)]),
    ("F1927", [("FX SELECT", 89.17, 49.6, 104.14, 51.69)]),
    ("F1925", [("FX SELECT", 128.3, 49.6, 143.27, 51.69)]),
    ("F1928", [("FX MODE", 168.61, 49.61, 181.26, 51.69)]),
    ("F145", [("REVERSE", 16.12, 74.97, 28.49, 77.06)]),
    ("F2216", [("TEMPO", 200.07, 74.68, 209.81, 76.77), ("RANGE", 210.77, 74.68, 220.21, 76.77)]),
    ("F2695", [("VINYL", 183.12, 85.02, 191.0, 87.04)]),
    ("F153", [("SET", 19.3, 102.52, 25.21, 104.87)]),
    ("F152", [("CLEAR", 17.02, 122.49, 27.21, 124.84)]),
    ("F1842", [("CUE", 61.24, 260.06, 66.88, 262.25), ("LOOP", 67.85, 260.06, 75.25, 262.25)]),
    ("F1845", [("SAVED", 91.4, 260.06, 100.39, 262.25), ("LOOP", 101.38, 260.06, 108.82, 262.25)]),
    ("F1844", [("SLICER", 123.27, 260.06, 133.04, 262.25), ("LOOP", 134.01, 260.06, 141.45, 262.25)]),
    ("F1839", [("VELOCITY SAMPLER", 153.71, 260.06, 174.73, 262.25)]),
    ("F1846", [("LOOP ACTIVE", 197.61, 259.94, 215.73, 262.05)]),
    (
        "F1850",
        [
            ("◄", 193.99, 279.97, 195.92, 281.52),
            ("LOOP SHIFT", 198.72, 279.71, 214.89, 281.8),
            ("►", 217.45, 279.97, 219.39, 281.52),
        ],
    ),
    ("F162", [("STUTTER", 33.07, 297.79, 45.49, 299.88)]),
    ("F1837", [("SLOT", 195.08, 298.25, 202.12, 300.33), ("SELECT", 193.48, 300.88, 203.94, 302.97)]),
    ("F1841", [("RELOOP", 209.7, 298.25, 219.66, 300.33), ("/EXIT", 211.1, 300.88, 217.69, 302.97)]),
    (
        "F1843",
        [
            ("◄", 193.99, 321.21, 195.92, 322.76),
            ("PARAMETER2", 197.52, 321.01, 216.04, 322.99),
            ("►", 217.45, 321.21, 219.39, 322.76),
        ],
    ),
    ("F2999", [("SAVE", 178.63, 237.84, 185.49, 239.98)]),
    ("F3007", [("LOOP", 195.16, 237.84, 202.47, 239.98)]),
    ("F3016", [("ON/OFF", 209.52, 237.84, 220.07, 239.98)]),
    ("F3074", [("SYNC OFF", 18.2, 255.5, 33.3, 257.6)]),
]
KEYS1 = [
    ("ON", 54.57, 42.85, 59.35, 45.46, RED),
    ("ON", 93.70, 42.85, 98.48, 45.46, RED),
    ("ON", 132.84, 42.85, 137.61, 45.46, RED),
    ("TAP", 171.67, 43.12, 178.00, 45.60, RED),
    ("SHIFT", 17.89, 205.57, 26.62, 207.94, INK),
    ("HOT CUE", 60.82, 253.19, 75.71, 255.80, "#8fe9ff"),
    ("ROLL", 95.95, 253.18, 104.71, 255.79, "#8fe9ff"),
    ("SLICER", 126.10, 253.19, 138.24, 255.80, "#8fe9ff"),
    ("SAMPLER", 156.04, 253.19, 172.41, 255.80, "#8fe9ff"),
    ("AUTO", 196.61, 253.24, 206.20, 255.85, RED),
    ("LOOP", 207.59, 253.24, 216.79, 255.85, RED),
    ("1/2X", 195.03, 272.93, 202.34, 275.54, RED),
    ("2X", 212.59, 273.00, 216.84, 275.48, RED),
    ("IN", 197.21, 291.49, 200.17, 293.98, RED),
    ("OUT", 211.16, 291.43, 218.21, 294.04, RED),
    ("◄", 197.05, 314.41, 199.72, 316.55, RED),
    ("►", 213.65, 314.41, 216.32, 316.55, RED),
]
for dx in (0.0, float(DX)):
    left = dx == 0
    for w in WORDS1:
        say(*w, dx=dx)
    say("REC", 195.80, 219.36, 201.78, 221.71, dx=dx, color="#ff3b40")
    ruled(208.45, 57.84, 210.15, 53.89, 0.5, dx=dx, note="slash between KEY LOCK and TEMPO RESET")
    P.print(
        "printed_dots",
        [round(202.26 + dx, 2), 51.49, round(202.92 + dx, 2), 52.15],
        "M10",
        points=[[round(202.59 + dx, 2), 51.82]],
        dot_mm=0.66,
        color=WHITE,
        note="press once: key lock",
    )
    ruled(215.62, 51.82, 218.46, 51.82, 0.66, dx=dx, note="press long: tempo reset")
    ruled(59.31, 265.15, 61.71, 265.15, 0.56, dx=dx, note="press long: quantize")
    ruled(192.30, 286.69, 194.70, 286.69, 0.56, dx=dx, note="press long: 4 beat loop")
    ruled(195.24, 100.11, 197.73, 100.11, 0.5, dx=dx, note="minus")
    ruled(67.08, 237.35, 69.29, 237.35, 0.38, dx=dx, note="minus")
    path([(11.94, 143.99), (8.80, 143.99), (8.80, 160.55)], 0.4, dx=dx, note="bracket from DUAL to the rear deck key")
    path([(8.80, 165.55), (8.80, 181.99), (11.94, 181.99)], 0.4, dx=dx, note="bracket from DUAL to the front deck key")
    P.print(
        "printed_arc",
        [round(T["F209"].x0 + dx, 2), T["F209"].y0, round(T["F209"].x1 + dx, 2), T["F209"].y1],
        "M10",
        centre=[round(22.22 + dx, 2), 162.99],
        r_outer=7.39,
        arcs=[dict(a0=0, a1=360, w0=0.375, w1=0.375)],
        color=WHITE,
        level=0.02,
        note="thin ring round the word DECK, on the gloss plate",
    )
    P.print(
        "printed_icon",
        [round(200.29 + dx, 2), 213.08, round(204.91 + dx, 2), 216.58],
        "M10",
        icon="flip sign: an arch with an arrow head at its right foot and a dot in the middle",
        outline=[[round(x + dx, 2), y] for x, y in simplify(T["F2986"].pts, 0.02)],
        color=WHITE,
    )
    P.print(
        "printed_dots",
        [round(201.6 + dx, 2), 215.35, round(202.8 + dx, 2), 216.55],
        "CFLIP",
        points=[[round(202.15 + dx, 2), 215.95]],
        dot_mm=1.1,
        color=WHITE,
        note="dot under the arch of the flip sign",
    )
    for xx, ww in ((190.52, 2.6), (206.72, 2.2)):
        ruled(round(xx - ww / 2, 2), 229.44, round(xx + ww / 2, 2), 229.44, 0.3, dx=dx, note="link between the FLIP keys")
    for xx, cc in ((198.72, "#ff3b40"), (214.70, WHITE)):
        P.print(
            "printed_frame",
            [round(xx - 6.5 + dx, 2), 223.74, round(xx + 6.5 + dx, 2), 235.14],
            "M10",
            line_mm=0.45,
            corner_r=1.91,
            color=cc,
            note="line round the opening of the key",
        )
    P.print(
        "printed_dots",
        [round(197.22 + dx, 2), 227.94, round(200.22 + dx, 2), 230.94],
        "M10",
        points=[[round(198.72 + dx, 2), 229.44]],
        dot_mm=3.0,
        color="#ff5a5a",
        level=1.5,
        note="sign of the key",
    )
    P.print(
        "printed_icon",
        [round(213.1 + dx, 2), 228.16, round(216.3 + dx, 2), 230.72],
        "M10",
        icon="triangle",
        outline=[[round(213.1 + dx, 2), 228.16], [round(216.3 + dx, 2), 229.44], [round(213.1 + dx, 2), 230.72]],
        color="#ffffff",
        level=1.5,
        note="sign of the key, a triangle",
    )
    P.print(
        "printed_icon",
        [round(20.68 + dx, 2), 64.59, round(23.77 + dx, 2), 67.81],
        "M10",
        icon="dial made of dots on one side and an arc on the other, crossed by a slanting line",
        line_mm=0.35,
        color="#ff8a80",
        level=1.5,
        note="sign of the CENSOR key",
    )
    P.print(
        "printed_icon",
        [round(208.87 + dx, 2), 64.97, round(211.53 + dx, 2), 67.97],
        "M10",
        icon="note: a round head at the lower left, a stem and a short flag",
        line_mm=0.4,
        color="#ff8a80",
        level=1.5,
        note="sign of the KEY LOCK key",
    )
    for f, words in FIELDS:
        field(T[f], dx=dx, note="grey field, second use of the key with SHIFT")
        for w in words:
            say(*w, dx=dx, color=INK)
    for t, *b, c in KEYS1:
        say(t, *b, dx=dx, color=c, level=1.5, note="letters of the key")
    P.print(
        "printed_box",
        [round(17.0 + dx, 2), 205.1, round(26.6 + dx, 2), 208.5],
        "TOP",
        color="#b9b9b9",
        corner_r=0.2,
        level=1.49,
        note="light field on the SHIFT key",
    )
    for y in (96.77, 116.77):
        ruled(20.2, y, 24.2, y, 1.0, dx=dx, color="#ff6a5e", level=1.5, note="light bar of the key")
    d1, d3 = ("1", "3") if left else ("2", "4")
    say(
        d1,
        *((20.99, 142.10, 22.63, 145.99) if left else (20.85, 142.05, 23.52, 146.02)),
        src="M10" if left else "TOP",
        dx=dx,
        color="#59d4ff",
        level=1.2,
        note="figure of the key",
    )
    say(
        d3,
        *((20.78, 180.02, 23.52, 184.06) if left else (20.72, 180.10, 23.50, 183.99)),
        src="M10" if left else "TOP",
        dx=dx,
        color="#ffffff",
        level=1.2,
        note="figure of the key",
    )
    say("DECK", 17.57, 161.74, 26.89, 164.35, dx=dx, level=0.02, note="on the gloss plate")
    say("SYNC", 21.11, 241.77, 30.50, 244.35, dx=dx, color="#f0323c", level=1.55)
    say("CUE", 21.39, 275.61, 30.03, 278.72, dx=dx, color="#ff9a1e", level=1.55)
    say("►/II", 20.54, 315.71, 30.90, 318.86, dx=dx, color="#a8d400", level=1.55, note="play and pause sign")
    P.print(
        "printed_box",
        [round(22.70 + dx, 2), 282.98, round(28.70 + dx, 2), 285.98],
        "M10",
        color=INK,
        corner_r=0.2,
        level=1.55,
        note="black field on the CUE key",
    )
    say("|◄", 24.21, 283.48, 27.18, 285.49, dx=dx, color="#e8e8e8", level=1.56, note="back to the start sign")
    for x in (57.52, 96.65, 135.77):
        dots(x, 21.65, "M10", dx)
    dots(174.90, 21.65, "M10", dx, dash=False, n=range(0, 360, 30))
    for x, y0, y1 in ((57.49, 31.17, 39.15), (96.62, 31.17, 39.15), (135.75, 31.17, 39.15), (174.88, 33.47, 39.15)):
        ruled(x, y0, x, y1, 0.5, dx=dx, color=GREY)
    for x0, x1 in ((72.50, 81.63), (111.63, 120.76), (150.76, 159.89)):
        ruled(x0, 44.16, x1, 44.16, 0.5, dx=dx, color=GREY)
    path(
        [(15.08, 84.27), (13.59, 84.27), (12.09, 85.77), (12.09, 122.20), (13.59, 123.70), (14.58, 123.70)],
        0.4,
        dx=dx,
        note="bracket round the GRID keys, corners 1.5 mm",
    )
    path(
        [(29.32, 84.27), (30.82, 84.27), (32.32, 85.77), (32.32, 122.20), (30.82, 123.70), (29.82, 123.70)],
        0.4,
        dx=dx,
        note="bracket round the GRID keys, corners 1.5 mm",
    )
    for x0, x1 in ((54.5, 105.5), (127.0, 178.5)):
        ruled(x0, 247.8, x1, 247.8, 0.5, dx=dx)
    path(
        [(200.25, 247.84), (191.94, 247.84), (190.44, 249.34), (190.44, 297.53), (191.94, 299.03), (192.19, 299.03)],
        0.5,
        dx=dx,
        color=REDP,
        note="red frame of the loop keys, corners 1.5 mm",
    )
    path(
        [(212.78, 247.84), (221.44, 247.84), (222.94, 249.34), (222.94, 297.78), (221.44, 299.28), (221.19, 299.28)],
        0.5,
        dx=dx,
        color=REDP,
        note="red frame of the loop keys, corners 1.5 mm",
    )
    ruled(205.19, 299.28, 208.19, 299.28, 0.5, dx=dx, color=REDP)
    ruled(180.19, 315.48, 190.69, 315.48, 0.5, dx=dx, color=GREY, note="from the pads to the parameter keys")
    # tempo scale
    for i in range(21):
        for a, b in ((200.1, 208.7), (211.7, 220.3)):
            ruled(a, round(100.11 + 5 * i, 2), b, round(100.11 + 5 * i, 2), 1.0 if i in (0, 10, 20) else 0.5, dx=dx)
    # letters and arrows round the jog
    bow(dx, 84.97, [dict(a0=-46.6, a1=-33.3, w0=3.25, w1=3.25)], GREY, note="grey field SKIP")
    P.print(
        "printed_arc_text",
        [round(JX + dx - 60, 2), 94.0, round(JX + dx - 45, 2), 106.0],
        "M10",
        text="SKIP",
        centre=[round(JX + dx, 2), JY],
        r_mm=82.25,
        from_deg=-43.0,
        to_deg=-37.8,
        size_mm=2.0,
        color=INK,
    )
    for a, t in ((-44.4, "-"), (-36.2, "+")):
        P.print(
            "printed_arc_text",
            [round(JX + dx - 60, 2), 94.0, round(JX + dx - 45, 2), 106.0],
            "M10",
            text=t,
            centre=[round(JX + dx, 2), JY],
            r_mm=82.25,
            from_deg=a - 0.5,
            to_deg=a + 0.5,
            size_mm=2.0,
            color=INK,
        )
    bow(dx, 81.72, [dict(a0=-54, a1=-26, w0=0.5, w1=0.5)], note="line under SKIP")
    bow(dx, 82.47, [dict(a0=-53.9, a1=-50.5, w0=0.1, w1=1.25)], note="arrow head")
    bow(dx, 82.47, [dict(a0=-29.5, a1=-26.1, w0=1.25, w1=0.1)], note="arrow head")
    for f, k in (("F1834", 0), ("F1835", 1)):
        P.print(
            "printed_icon",
            [round(T[f].x0 + dx, 2), T[f].y0, round(T[f].x1 + dx, 2), T[f].y1],
            "M10",
            icon="arrow that follows the jog wheel",
            outline=[[round(x + dx, 2), y] for x, y in simplify(T[f].pts, 0.03)],
            color=WHITE,
            note="arrow of REV" if not k else "arrow of FWD",
        )
    # needle strip: marks on the sunk panel
    for i in range(31):
        ruled(round(57.51 + 3.913 * i, 2), 63.10, round(57.51 + 3.913 * i, 2), 66.85, 0.4, "M10", dx=dx, level=STRIP)
    for x in (52.79, 179.62):
        P.print(
            "printed_icon",
            [round(x - 1.0 + dx, 2), 62.48, round(x + 1.0 + dx, 2), 67.48],
            "M10",
            icon="triangle",
            outline=[[round(x - 1.0 + dx, 2), 67.48], [round(x + dx, 2), 62.48], [round(x + 1.0 + dx, 2), 67.48]],
            color=WHITE,
            level=STRIP,
            note="solid white wedge, point to the rear",
        )
    # jog display print
    for r0, r1 in ((6.4, 7.4), (8.8, 10.3)):
        bow(
            dx,
            r1,
            [dict(a0=30 * k + 1.0, a1=30 * k + 29.0, w0=round(r1 - r0, 2), w1=round(r1 - r0, 2)) for k in range(12)],
            "#4c4c4f",
            level=15.0,
            note="grey ring of 12 pieces",
        )
    bow(dx, 26.94, [dict(a0=0, a1=360, w0=0.6, w1=0.6)], "#d8d8d8", level=15.0, note="thin ring line on the window")
say("PANEL", 16.80, 32.09, 27.79, 34.57)
say("SELECT", 15.83, 35.75, 28.85, 38.36)
path(
    [(201.4, 40.66), (220.49, 40.66), (220.49, 47.66), (201.4, 47.66), (198.39, 44.16), (201.4, 40.66)],
    0.5,
    color=REDP,
    note="red arrow round FX1, points to the left deck",
)
say("FX1", 206.09, 42.43, 213.74, 45.91)
path(
    [(443.2, 40.6), (462.2, 40.6), (465.2, 44.0), (462.2, 47.4), (443.2, 47.4), (443.2, 40.6)],
    0.5,
    "TOP",
    color=REDP,
    note="red arrow round FX2, points to the right deck",
)
say("FX2", 448.5, 42.4, 457.5, 45.9, "TOP")
P.print(
    "printed_icon",
    [75.25, 4.78, 78.93, 8.88],
    "M10",
    icon="standby sign: a ring 3.7 mm wide, open at the rear, with a short line in the gap",
    line_mm=0.4,
    color=GREY,
    note="shows where the power key is on the rear wall",
)
path([(80.92, 6.92), (89.67, 6.92), (89.67, 3.80)], 0.5, color=GREY, note="pointer to the rear wall")
P.print(
    "printed_dot_field",
    T["F2783"].rect,
    "M10",
    dot_mm=photo(0.35, "TOP", "dots of the field", 0.1),
    pitch_mm=photo(1.0, "TOP", "dots of the field", 0.05),
    color=GREY,
    note="fine dots behind PANEL SELECT; free round the words and the key",
)
P.print(
    "printed_dot_field",
    X["F444"].rect,
    "M11",
    dot_mm=photo(0.35, "TOP", "dots of the field", 0.1),
    pitch_mm=photo(1.0, "TOP", "dots of the field", 0.05),
    color=GREY,
    note="fine dots behind the master section; free round words, knobs, meters and scales",
)
P.brand([442.5, 15.0, 474.0, 24.5], "TOP", "software partner logo beside FX2")
P.brand([200.5, 9.9, 217.0, 31.2], "TOP", "black and grey sticker about turntable software beside FX1")
P.brand([307.8, 277.8, 357.5, 285.2], "TOP", "maker logo in the middle of the mixer")
P.brand([398.2, 328.6, 429.9, 334.6], "TOP", "product name in white letters: write the neutral name of your model here")

mw = lambda t, *b, **k: say(t, *b, src=k.pop("src", "M11"), **k)
for x, y0, y1, mm, c in (
    (229.66, 8.47, 333.38, 1.0, WHITE),
    (434.34, 8.47, 333.38, 1.0, WHITE),
    (270.65, 14.18, 166.5, 0.5, GREY),
    (270.65, 177.4, 214.04, 0.5, GREY),
    (393.65, 14.18, 166.5, 0.5, GREY),
    (393.65, 177.4, 214.04, 0.5, GREY),
    (270.65, 266.04, 299.29, 0.5, GREY),
    (393.65, 266.04, 299.29, 0.5, GREY),
    (310.50, 8.47, 266.04, 0.5, GREY),
    (353.50, 8.47, 266.04, 0.5, GREY),
):
    ruled(x, y0, x, y1, mm, "M11", color=c)
SUBS = {
    3: ("TRACK#", 244.47, 23.11, 255.74, 25.20, "F207"),
    1: ("BPM", 288.22, 23.16, 294.06, 25.15, "F206"),
    2: ("SONG", 368.94, 23.06, 376.71, 25.15, "F209"),
    4: ("ARTIST", 409.18, 23.11, 418.84, 25.20, "F208"),
}
DIG = {
    3: (248.64, 206.00, 251.38, 210.04),
    1: (289.94, 206.11, 291.59, 210.00),
    2: (371.61, 206.07, 374.28, 210.04),
    4: (412.51, 206.15, 415.29, 210.04),
}
TAPS, STARTS = {3: "F204", 1: "F197", 2: "F203", 4: "F205"}, {3: "F202", 1: "F210", 2: "F211", 4: "F212"}
for c, x, *_ in CH:
    o = {3: 0.0, 1: 41.0, 2: 123.0, 4: 164.0}[c]
    lx = {3: 245.66, 1: 286.65, 2: 368.65, 4: 409.65}[c]
    mw(
        "LOAD",
        lx,
        16.35,
        round(lx + 9.06, 2),
        18.95,
        color="#ffffff" if c > 2 else "#8fe9ff",
        level=1.5,
        note="letters of the key",
    )
    t, *b, f = SUBS[c]
    field(X[f], "M11", note="grey field, second use of the key with SHIFT")
    mw(t, *b, color=INK)
    mw("INST.", 241.24, 10.54, 247.57, 12.68, dx=o)
    mw("DOUBLES", 248.85, 10.54, 261.67, 12.68, dx=o)
    P.print(
        "printed_dots",
        [round(237.6 + o, 2), 11.2, round(239.8 + o, 2), 12.0],
        "TOP",
        points=[[round(238.0 + o, 2), 11.6], [round(239.4 + o, 2), 11.6]],
        dot_mm=0.7,
        color=WHITE,
        note="press twice",
    )
    mw("FX", round(247.93 + o, 2), 30.68, round(252.17 + o, 2), 33.16)
    mw("1", round(241.39 + o, 2), 36.69, round(242.62 + o, 2), 39.61, color=RED, level=1.5)
    mw("2", round(257.00 + o, 2), 36.66, round(259.00 + o, 2), 39.64, color=RED, level=1.5)
    mw("TRIM", round(245.88 + o, 2), 45.93, round(254.15 + o, 2), 48.42)
    dots(x, 59.90, "M11")
    mw("-∞", round(240.30 + o, 2), 69.57, round(245.31 + o, 2), 71.57)
    mw("+9", round(254.88 + o, 2), 69.51, round(258.69 + o, 2), 71.53)
    for t, y, tb in (
        ("HI", 87.91, (248.53, 73.72, 251.48, 76.21)),
        ("MID", 115.90, (246.96, 101.72, 253.05, 104.20)),
        ("LOW", 143.90, (246.22, 129.66, 253.75, 132.27)),
    ):
        mw(t, round(tb[0] + o, 2), tb[1], round(tb[2] + o, 2), tb[3])
        dots(x, y, "M11", skip=(0,))
        ruled(x, round(y - 10.9, 2), x, round(y - 7.9, 2), 0.5, "M11", note="middle mark")
        mw("-26", round(239.19 + o, 2), round(y + 10.17, 2), round(244.35 + o, 2), round(y + 12.19, 2))
        mw("+6", round(255.38 + o, 2), round(y + 10.19, 2), round(259.21 + o, 2), round(y + 12.22, 2))
    mw("FILTER", round(244.66 + o, 2), 157.91, round(256.00 + o, 2), 160.39)
    mw("LPF", round(238.29 + o, 2), 181.22, round(243.09 + o, 2), 183.20)
    mw("HPF", round(256.52 + o, 2), 181.22, round(261.74 + o, 2), 183.20)
    P.print(
        "printed_arc",
        [round(x - 9.9, 2), 162.0, round(x + 9.9, 2), 181.8],
        "M11",
        centre=[x, 171.90],
        r_outer=9.85,
        arcs=[dict(a0=-147.8, a1=-1, w0=1.49, w1=0.58), dict(a0=1, a1=147.8, w0=0.58, w1=1.49)],
        color=REDP,
        note="red, grows wider from the middle to both ends",
    )
    if c > 2:
        o4 = 0.0 if c == 3 else 164.0
        P.print(
            "printed_icon",
            [round(236.45 + o4, 2), 185.14, round(239.73 + o4, 2), 188.42],
            "M11",
            icon="sun: the key blinks",
            color=WHITE,
        )
        mw("MIC TALK OVER", round(241.58 + o4, 2), 186.58, round(262.7 + o4, 2), 188.75)
    mw("CUE", round(246.31 + o, 2), 192.69, round(253.26 + o, 2), 195.30, color=RED, level=1.5, note="letters of the key")
    field(X[TAPS[c]], "M11", note="grey field, second use of the key with SHIFT")
    mw("TAP", round(247.43 + o, 2), 199.56, round(252.65 + o, 2), 201.55, color=INK)
    mw(str(c), *DIG[c])
    P.print(
        "printed_box",
        [round(236.85 + o, 2), 206.9, round(245.9 + o, 2), 209.0],
        "M11",
        color=WHITE,
        corner_r=0.5,
        note="white bar beside the channel number",
    )
    P.print(
        "printed_box",
        [round(253.6 + o, 2), 206.9, round(262.75 + o, 2), 209.0],
        "M11",
        color=WHITE,
        corner_r=0.5,
        note="white bar beside the channel number",
    )
    sx = float(X[_[5]].x) if len(_) > 5 else x
    for i in range(11):
        for a, b in ((-13.1, -1.6), (1.4, 12.9)):
            ruled(round(x + a, 2), 217.5 + 4.5 * i, round(x + b, 2), 217.5 + 4.5 * i, 1.0 if i in (0, 10) else 0.5, "M11")
    field(X[STARTS[c]], "M11", note="grey field, second use of the fader with SHIFT")
    mw("CH FADER START", round(238.34 + o, 2), 271.42, round(261.83 + o, 2), 273.51, color=INK)
    for s in (-1, 1):
        path(
            [(round(x + s * 6.75, 2), 295.8), (round(x + s * 6.75, 2), 294.95), (round(x + s * 3.75, 2), 294.95)],
            0.5,
            "M11",
            note="bracket over A THRU B",
        )
    P.print(
        "printed_dots",
        [round(x - 2.5, 2), 294.4, round(x + 2.5, 2), 295.4],
        "M11",
        points=[[round(x + d, 2), 294.95] for d in (-2, 0, 2)],
        dot_mm=1.0,
        color=WHITE,
        note="three places of the switch",
    )
    for t, a, b in (("A", 242.64, 244.54), ("THRU", 246.23, 253.62), ("B", 255.80, 257.43)):
        mw(t, round(a + o, 2), 297.32, round(b + o, 2), 299.33)
for x0 in (270.6, 393.6):
    for i in range(11):
        t = str(10 - i)
        w = (2.83 if i == 0 else 0.84 if t == "1" else 1.38) / 2
        mw(
            t,
            round(x0 - w - (0.15 if i == 0 else 0), 2),
            round(216.51 + 4.5 * i, 2),
            round(x0 + w - (0.15 if i == 0 else 0), 2),
            round(218.55 + 4.5 * i, 2),
            color=GREY,
        )
mw("BACK", 317.35, 30.51, 326.73, 33.12)
mw("LOAD", 330.96, 30.52, 337.9, 33.10)
mw("PREPARE", 338.9, 30.52, 350.79, 33.10)
for f, t, *b in (("F193", "VIEW", 318.47, 43.74, 325.51, 45.73), ("F194", "AREA", 338.18, 43.74, 345.71, 45.73)):
    field(X[f], "M11", note="grey field, second use of the key with SHIFT")
    mw(t, *b, color=INK)
dots(332.0, 59.90, "M11", skip=(60, 90, 120))
P.print(
    "printed_arc",
    [340.3, 54.5, 342.6, 65.3],
    "M11",
    centre=[332.0, 59.90],
    r_outer=10.1,
    arcs=[dict(a0=60, a1=120, w0=0.6, w1=0.6)],
    color=WHITE,
    note="bracket in place of the last three dots",
)
for a in (60, 90, 120):
    ruled(
        round(332 + 8.3 * math.sin(math.radians(a)), 2),
        round(59.9 - 8.3 * math.cos(math.radians(a)), 2),
        round(332 + 10.0 * math.sin(math.radians(a)), 2),
        round(59.9 - 10.0 * math.cos(math.radians(a)), 2),
        0.5,
        "M11",
        note="ends and middle of the bracket",
    )
dots(332.0, 143.90, "M11", skip=(60, 90, 120))
P.print(
    "printed_arc",
    [340.3, 138.5, 342.6, 149.3],
    "M11",
    centre=[332.0, 143.90],
    r_outer=10.1,
    arcs=[dict(a0=60, a1=120, w0=0.6, w1=0.6)],
    color=WHITE,
    note="bracket in place of the last three dots",
)
dots(332.0, 171.70, "M11")
for a in (60, 90, 120):
    ruled(
        round(332 + 8.3 * math.sin(math.radians(a)), 2),
        round(143.9 - 8.3 * math.cos(math.radians(a)), 2),
        round(332 + 10.0 * math.sin(math.radians(a)), 2),
        round(143.9 - 10.0 * math.cos(math.radians(a)), 2),
        0.5,
        "M11",
        note="ends and middle of the bracket",
    )
for t, *b in (
    ("MASTER", 319.62, 74.16, 333.61, 76.77),
    ("LEVEL", 334.92, 74.22, 345.18, 76.71),
    ("-∞", 322.30, 69.57, 327.30, 71.57),
    ("0", 337.93, 69.54, 339.27, 71.57),
    ("4", 331.16, 89.75, 332.54, 91.69),
    ("0", 331.28, 97.06, 332.63, 99.08),
    ("-6", 330.23, 103.82, 333.48, 105.84),
    ("-18", 329.43, 110.81, 333.99, 112.83),
    ("L", 324.52, 117.29, 325.87, 119.27),
    ("dB", 330.14, 117.29, 333.58, 119.31),
    ("R", 338.36, 117.29, 340.04, 119.28),
    ("BOOTH", 317.86, 124.78, 329.71, 127.39),
    ("MONITOR", 331.29, 124.78, 347.35, 127.39),
    ("LEVEL", 326.93, 129.72, 337.39, 132.20),
    ("-∞", 322.30, 153.56, 327.30, 155.55),
    ("0", 337.93, 153.53, 339.27, 155.55),
    ("HEADPHONES", 317.48, 157.78, 341.2, 160.39),
    ("MIX", 342.4, 157.78, 348.13, 160.39),
    ("CUE", 320.48, 181.16, 326.04, 183.25),
    ("MASTER", 335.18, 181.16, 346.37, 183.25),
    ("SAMPLER", 316.26, 206.74, 331.6, 209.35),
    ("VOLUME", 332.7, 206.74, 348.10, 209.35),
    ("CROSS", 313.25, 296.94, 325.08, 299.55),
    ("FADER ASSIGN", 326.44, 296.94, 351.27, 299.55),
):
    mw(t, *b)
mw("OVER", 328.30, 82.76, 335.64, 84.85, color="#e03038")
mw("MASTER", 320.83, 192.69, 334.82, 195.30, color=RED, level=1.5)
mw("CUE", 336.19, 192.69, 343.14, 195.30, color=RED, level=1.5)
for i in range(6):
    for a, b in ((318.9, 330.4), (333.4, 344.9)):
        ruled(
            a, 217.5 + 9 * i, b, 217.5 + 9 * i, 1.0 if i in (0, 5) else 0.5, "M11+TOP", color=WHITE if i in (0, 5) else "#a02c38"
        )
mw("PERFORMANCE", 236.7, 326.6, 263.4, 329.2, src="TOP")
mw("DJ CONTROLLER", 235.5, 330.7, 264.4, 333.3, src="TOP")
P.print(
    "recess",
    [306.0, 318.98, 358.0, 321.98],
    "M11",
    depth_mm=est(15, "open slot in the crossfader plate", 10),
    note="slot of the crossfader; it is cut in the crossfader plate",
)
for x, mm in (
    (310.5, 1.0),
    (314.95, 0.5),
    (319.15, 0.5),
    (323.35, 0.5),
    (327.55, 0.5),
    (332.0, 1.0),
    (336.47, 0.5),
    (340.67, 0.5),
    (344.87, 0.5),
    (349.07, 0.5),
    (353.5, 1.0),
):
    for a, b in ((307.59, 318.85), (322.1, 333.39)):
        ruled(x, a, x, b, mm, "M11", level=0.02, note="on the crossfader plate")
path([(288.8, 318.7), (287.2, 320.49), (288.8, 322.3)], 0.55, "M11", level=0.02, note="on the crossfader plate")
mw("A", 291.27, 318.51, 295.07, 322.49, level=0.02)
mw("B", 369.50, 318.51, 372.76, 322.49, level=0.02)
path([(374.95, 318.7), (376.55, 320.49), (374.95, 322.3)], 0.55, "M11", level=0.02, note="on the crossfader plate")

# ---- printing on the front wall (x, z) ---------------------------------------------------------------------------------------
fw = lambda t, *b, **k: say(t, *b, src="FRONT", face="front", **k)
for t, *b in (
    ("HEADPHONES", 159.4, 21.7, 182.9, 24.3),
    ("LEVEL", 201.7, 36.7, 212.2, 39.2),
    ("-∞", 193.3, 9.7, 198.3, 11.7),
    ("0", 215.3, 9.7, 216.7, 11.7),
    ("CH3", 245.9, 36.6, 253.9, 39.8),
    ("CH1", 287.0, 36.6, 294.3, 39.8),
    ("INPUT SELECT", 320.2, 36.9, 344.4, 39.4),
    ("CH2", 368.7, 36.6, 376.7, 39.8),
    ("CH4", 409.4, 36.6, 417.5, 39.8),
    ("CROSS", 438.69, 36.68, 450.52, 39.29),
    ("FADER", 451.87, 36.68, 462.8, 39.29),
    ("CURVE", 463.96, 36.68, 475.46, 39.29),
):
    fw(t, *b)
P.print("printed_icon", [126.1, 28.7, 130.6, 34.0], "FRONT", face="front", icon="headphones", color=WHITE)
for a, b in ((123.7, 133.0), (149.0, 158.2), (184.0, 193.0)):
    ruled(a, 23.0, b, 23.0, 0.5, "FRONT", face="front")
for a, b in ((236.2, 244.5), (255.6, 285.6), (296.0, 317.0), (347.0, 367.3), (378.1, 407.9), (419.0, 427.9)):
    ruled(a, 38.15, b, 38.15, 0.5, "FRONT", face="front")
for x, words in (
    (250.0, (("PC", 241.2, 245.0), ("MIC1", 247.0, 253.1), ("CD", 255.1, 258.8))),
    (291.0, (("PC", 280.8, 284.6), ("PHONO", 286.0, 295.6), ("LINE", 296.9, 302.8))),
    (373.0, (("PC", 362.8, 366.6), ("PHONO", 368.0, 377.6), ("LINE", 378.9, 384.8))),
    (414.0, (("PC", 405.2, 409.0), ("MIC2", 411.0, 417.1), ("CD", 419.1, 422.8))),
):
    for t, a, b in words:
        fw(t, a, 32.0, b, 34.1)
    for s in (-1, 1):
        path(
            [(round(x + s * 6.75, 2), 31.0), (round(x + s * 6.75, 2), 30.2), (round(x + s * 3.75, 2), 30.2)],
            0.45,
            "FRONT",
            face="front",
            note="bracket under the three names",
        )
    P.print(
        "printed_dots",
        [round(x - 2.5, 2), 29.7, round(x + 2.5, 2), 30.7],
        "FRONT",
        face="front",
        points=[[round(x + d, 2), 30.2] for d in (-2, 0, 2)],
        dot_mm=0.8,
        color=WHITE,
        note="three places of the switch",
    )
for cx, r0, r1, a in ((206.71, 11.75, 13.65, 30), (457.29, 11.75, 13.65, 30)):
    for s in (-1, 1):
        ruled(
            round(cx + s * r0 * math.sin(math.radians(a)), 2),
            round(23 - r0 * math.cos(math.radians(a)), 2),
            round(cx + s * r1 * math.sin(math.radians(a)), 2),
            round(23 - r1 * math.cos(math.radians(a)), 2),
            0.5,
            "FRONT",
            face="front",
            note="end mark of the knob",
        )
path(
    [(445.5, 9.8), (446.3, 9.8), (448.1, 11.6), (448.9, 11.6)],
    0.35,
    "FRONT",
    face="front",
    note="sign of the soft curve, two crossing lines",
)
path(
    [(445.5, 11.6), (446.3, 11.6), (448.1, 9.8), (448.9, 9.8)],
    0.35,
    "FRONT",
    face="front",
    note="sign of the soft curve, two crossing lines",
)
path([(465.7, 11.6), (469.1, 11.6)], 0.35, "FRONT", face="front", note="sign of the sharp curve")
path([(465.9, 9.8), (466.7, 11.6)], 0.35, "FRONT", face="front", note="sign of the sharp curve")
path([(468.9, 9.8), (468.1, 11.6)], 0.35, "FRONT", face="front", note="sign of the sharp curve")
P.brand([28.6, 17.4, 93.5, 32.8], "FRONT", "software partner logo", face="front")
P.brand([543.0, 17.4, 645.9, 32.6], "FRONT", "maker logo", face="front")

# ---- printing on the rear wall (x, z) ----------------------------------------------------------------------------------------
rw = lambda t, *b, **k: say(t, *b, src="REAR", face="rear", **k)


def group(x0, x1, inner):
    """white band with the channel names and white lines round the sockets; the panel stays open inside, so the sockets show"""
    note = "white band and lines round the sockets; the two upper corners are round, 1.6 mm, the lower ones square"
    F = lambda a, b, c, d, r=0.05: P.print(
        "printed_fill", [round(a, 2), b, round(c, 2), d], "REAR", face="rear", color=WHITE, corner_r=r, note=note
    )
    F(x0, 37.0, x1, 41.95, 1.6)
    F(x0, 37.0, x1, 39.5)
    F(x0, 9.45, x1, 9.9)
    for a, b in zip([x0] + [b for _, b in inner], [a for a, _ in inner] + [x1]):
        F(a, 9.45, b, 37.1)


group(194.8, 311.9, ((195.3, 270.2), (270.8, 311.3)))
group(352.2, 453.5, ((352.8, 393.2), (393.8, 453.0)))
group(476.0, 626.0, ((476.4, 513.6), (514.1, 549.9), (550.4, 625.7)))
for x in (270.5, 393.5, 513.85, 550.15):
    P.print(
        "printed_fill",
        [round(x - 0.45, 2), 40.3, round(x + 0.45, 2), 41.95],
        "REAR",
        face="rear",
        color="#141415",
        corner_r=0.3,
        note="dark notch where two headers meet",
    )
for t, *b in (
    ("CH3", 229.4, 37.9, 237.4, 41.1),
    ("CH1", 287.6, 37.9, 294.9, 41.1),
    ("CH2", 369.0, 37.9, 377.0, 41.1),
    ("CH4", 419.3, 37.9, 427.3, 41.1),
    ("BOOTH OUT", 484.7, 37.9, 505.0, 40.6),
    ("MASTER OUT2", 519.6, 37.9, 544.0, 40.6),
    ("MASTER OUT1", 583.8, 37.9, 607.7, 40.6),
):
    rw(t, *b, color=INK)
for t, *b in (
    ("MIC1", 226.1, 32.2, 233.8, 34.8),
    ("CD", 248.0, 32.2, 252.7, 34.8),
    ("PHONO/LINE", 280.1, 32.2, 301.6, 34.8),
    ("PHONO/LINE", 362.1, 32.2, 383.6, 34.8),
    ("CD", 412.0, 32.2, 416.7, 34.8),
    ("MIC2", 437.3, 32.2, 445.6, 34.8),
    ("TRS", 492.5, 32.2, 497.8, 34.2),
    ("SIGNAL", 314.3, 22.9, 324.3, 25.0),
    ("GND", 316.4, 19.9, 322.3, 22.0),
    ("USB", 125.2, 33.2, 132.0, 35.8),
    ("ON", 89.9, 33.2, 93.7, 35.6),
    ("STANDBY", 80.6, 38.9, 93.7, 41.2),
    ("DC IN", 55.6, 33.2, 64.5, 35.8),
    ("5V", 47.1, 26.9, 51.3, 29.4),
    ("2HOT", 551.8, 23.7, 558.8, 25.6),
    ("3COLD", 559.5, 28.7, 568.1, 30.5),
    ("1GND", 552.1, 33.7, 558.8, 35.6),
    ("TRS", 438.8, 27.9, 444.1, 29.9),
):
    rw(t, *b)
for x in (242.9, 283.9, 365.9, 406.9, 485.4, 524.8):
    rw("L", round(x - 0.65, 2), 27.9, round(x + 0.65, 2), 29.9)
for x in (256.9, 297.9, 379.9, 420.9, 504.6, 538.9):
    rw("R", round(x - 0.85, 2), 27.9, round(x + 0.85, 2), 29.9)
rw("L", 576.5, 31.6, 577.9, 33.5)
rw("R", 612.4, 31.6, 614.2, 33.5)
P.brand([138.8, 32.9, 188.7, 40.2], "REAR", "maker logo", face="rear")
P.print("printed_icon", [125.7, 38.3, 131.2, 40.7], "REAR", face="rear", icon="USB sign", color=WHITE)
P.print("printed_icon", [162.7, 11.1, 166.4, 16.3], "REAR", face="rear", icon="lock sign", color=WHITE)
path([(95.0, 38.4), (99.4, 38.4)], 0.3, "REAR", face="rear", note="sign: key out")
P.print("printed_fill", [96.1, 38.4, 98.4, 40.2], "REAR", face="rear", color=WHITE, corner_r=0.1, note="sign: key out")
path([(95.0, 33.4), (99.4, 33.4)], 0.3, "REAR", face="rear", note="sign: key in")
P.print("printed_fill", [96.1, 33.4, 98.4, 34.4], "REAR", face="rear", color=WHITE, corner_r=0.1, note="sign: key in")
circle = lambda cx, cz, r, n=24, a0=0, a1=360: [
    (
        round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
        round(cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
    )
    for i in range(n + 1)
]
for cx, a0, a1 in ((55.0, 0, 360), (65.4, 0, 360), (60.0, 130, 410)):
    path(circle(cx, 28.1, 1.7, 24, a0, a1), 0.3, "REAR", face="rear", note="polarity sign of the DC jack")
for a, b, z in ((54.1, 55.9, 28.1), (64.5, 66.3, 28.1), (56.7, 60.0, 28.1), (61.7, 63.7, 28.1)):
    path([(a, z), (b, z)], 0.3, "REAR", face="rear", note="polarity sign of the DC jack")
path([(55.0, 27.2), (55.0, 29.0)], 0.3, "REAR", face="rear", note="plus of the polarity sign")
P.print(
    "printed_dots",
    [59.3, 27.4, 60.7, 28.8],
    "REAR",
    face="rear",
    points=[[60.0, 28.1]],
    dot_mm=1.4,
    color=WHITE,
    note="middle pin of the polarity sign",
)
path(circle(555.4, 29.6, 3.0), 0.25, "REAR", face="rear", note="pin plan of the XLR sockets")
for x, z in ((555.4, 31.4), (557.2, 29.6), (555.4, 27.8)):
    path(circle(x, z, 0.55, 12), 0.25, "REAR", face="rear", note="pin plan of the XLR sockets")
path([(327.0, 18.9), (321.0, 18.9), (321.0, 15.5)], 0.3, "REAR", face="rear", note="line from the terminal to the earth sign")
path([(318.9, 15.5), (323.1, 15.5)], 0.3, "REAR", face="rear", note="earth sign")
P.brand(
    [119.3, 25.6, 218.3, 41.1],
    "xWSIDE+ANG+xWANG",
    "maker logo in grey letters on the right end (y, z), mean of three solved pictures, 2 mm",
    face="right",
)
P.brand(
    [119.3, 25.6, 218.3, 41.1],
    "xLENDB+xLEND",
    "maker logo in grey letters on the left end, as on the right one (two photos, not measured)",
    face="left",
)

# ---- printing on the underside: plan coordinates (x right, y toward the player); read from below with the rear edge up, x then falls to the right ---------------
BINK, BOT = "#b9b9b8", []


def bot(kind, rect, src="UU+UTEXT", **k):
    BOT.append(dict(kind=kind, rect=[round(float(v), 2) for v in rect], src=src, color=k.pop("color", BINK), **k))


def bsay(t, x0, x1, y0, y1, **k):
    bot("printed_text", [x0, y0, x1, y1], text=t, size_mm=round(y1 - y0, 2), **k)


def bbox(x0, x1, y0, y1, **k):
    bot("printed_frame", [x0, y0, x1, y1], line_mm=k.pop("line_mm", 0.6), corner_r=k.pop("corner_r", 0.8), **k)


def blines(note, *segs, mm=0.6):
    bot(
        "printed_lines",
        [
            min(min(q[0], q[2]) for q in segs),
            min(min(q[1], q[3]) for q in segs),
            max(max(q[0], q[2]) for q in segs),
            max(max(q[1], q[3]) for q in segs),
        ],
        points=[[round(float(v), 2) for v in q] for q in segs],
        line_mm=mm,
        note=note,
    )


def bpath(note, *pts, mm=0.6):
    bot(
        "printed_path",
        [min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts), max(q[1] for q in pts)],
        points=[[round(float(v), 2) for v in q] for q in pts],
        line_mm=mm,
        note=note,
    )


def bdots(note, dia, *pts):
    bot(
        "printed_dots",
        [
            min(q[0] for q in pts) - dia / 2,
            min(q[1] for q in pts) - dia / 2,
            max(q[0] for q in pts) + dia / 2,
            max(q[1] for q in pts) + dia / 2,
        ],
        points=[[round(float(v), 2) for v in q] for q in pts],
        dot_mm=dia,
        note=note,
    )


def bring(note, x, y, r, mm=0.5):
    bot("printed_arc", [x - r, y - r, x + r, y + r], centre=[x, y], r_outer=r, arcs=[dict(a0=0, a1=360, w0=mm, w1=mm)], note=note)


def bvol(x, y):
    bot(
        "printed_icon",
        [x - 3.3, y - 4.0, x + 3.3, y + 4.0],
        icon="volume sign: four short waved strokes one above the other, crossed by a slanting stroke",
        line_mm=0.6,
    )


bbox(203.0, 462.5, 185.5, 321.5, line_mm=0.8, corner_r=0.3, note="frame of the block diagram")
bsay("AUDIO BLOCK DIAGRAM", 365.0, 432.0, 191.5, 196.0, note="after the product name")
bot(
    "brand_mark",
    [434.0, 191.5, 458.0, 196.0],
    what="product name before the words AUDIO BLOCK DIAGRAM",
    note="leave blank: never draw a maker logo",
)
for ch, y, two, mic in (
    ("CH3", 229.8, "CD", "MIC1"),
    ("CH1", 249.0, "LINE", None),
    ("CH2", 268.3, "LINE", None),
    ("CH4", 287.8, "CD", "MIC2"),
):
    hb = 6.45
    q = lambda a, b: (round(y + a, 2), round(y + b, 2))
    bsay(ch, 448.5, 457.5, *q(-11.4, -8.0), note="row of the diagram")
    for a, b in ((422.0, 429.0), (404.0, 420.0), (386.0, 402.0), (368.0, 384.0), (344.0, 360.0), (326.0, 342.0)):
        bbox(a, b, *q(-hb, hb))
    bsay("TRIM", 408.5, 415.6, *q(-9.3, -7.4))
    bvol(412.0, y)
    bsay("3 BAND", 388.5, 399.6, *q(-2.8, -0.5))
    bsay("EQ", 392.0, 396.1, *q(0.7, 3.1))
    bsay("FILTER", 370.8, 381.3, *q(-1.2, 1.1))
    bsay("CH FADER", 327.0, 341.8, *q(-9.7, -7.5))
    bvol(334.0, y)
    blines(
        "links between the boxes of a row",
        (404.0, y, 402.0, y),
        (386.0, y, 384.0, y),
        (368.0, y, 360.0, y),
        (344.0, y, 342.0, y),
        (326.0, y, 324.5 if mic else 311.0, y),
    )
    if mic:
        bbox(317.0, 324.5, *q(-hb, hb))
        bsay("MIC", 318.6, 323.0, *q(-9.7, -7.5))
        blines("from the microphone switch on", (317.0, y, 311.0, y))
        bsay(f"{ch} CUE /", 346.0, 357.8, *q(-4.4, -2.4))
        bsay("MIC", 350.0, 354.1, *q(-0.9, 1.1))
        bsay("TALK OVER", 345.4, 358.4, *q(2.4, 4.4))
    else:
        bsay(f"{ch} CUE", 345.8, 358.3, *q(-1.4, 0.8))
    bdots("end of the row", 1.2, (311.0, y))
    y1, y2, y3 = q(-4.1, 0.1) + (round(y + 4.5, 2),)
    bsay("CD" if mic else "LINE", *((451.5, 455.8) if mic else (450.4, 457.2)), round(y1 - 1.1, 2), round(y1 + 1.2, 2))
    bsay(mic or "PHONO", *((433.8, 440.8) if mic else (433.9, 444.7)), round(y2 - 1.1, 2), round(y2 + 1.2, 2))
    bsay("PC", 434.2, 438.1, round(y3 - 1.1, 2), round(y3 + 1.1, 2))
    blines("inputs of the row", (449.5, y1, 427.0, y1), (432.7, y2, 427.0, y2), (432.2, y3, 427.0, y3))
    blines("arm of the input switch", (427.0, y1, 424.2, y), (424.2, y, 420.0, y))
    bdots("contacts of the input switch", 1.0, (427.0, y1), (427.0, y2), (427.0, y3), (424.2, y))
bbox(301.5, 312.5, 223.5, 294.5)
bsay("CROSS F.", 301.8, 313.7, 217.0, 219.1)
bsay("ASSIGN", 302.0, 312.4, 220.4, 222.6)
blines(
    "assign switch: arm and its contacts",
    (311.0, 229.8, 303.4, 248.6),
    (303.1, 248.6, 299.0, 248.6),
    (303.2, 267.7, 299.0, 267.7),
)
bdots("contacts of the assign switch", 1.2, (303.1, 248.6), (303.2, 267.7))
bbox(287.5, 299.0, 223.5, 236.5)
bsay("CROSS F.", 288.0, 299.7, 217.0, 219.1)
bsay("CURVE", 288.9, 298.3, 220.4, 222.6)
bvol(293.3, 230.0)
blines("arrow from the curve knob to the crossfader", (293.4, 236.5, 293.4, 239.4))
bbox(287.5, 299.0, 243.0, 275.0)
bsay("CROSS F.", 287.9, 299.7, 239.6, 241.8)
bvol(293.2, 259.0)
bbox(368.0, 384.0, 204.0, 217.0)
bsay("MIDI OUT", 369.4, 382.7, 209.4, 211.7)
bsay("CH LEVEL", 329.0, 342.7, 204.4, 206.6)
bsay("METER", 333.0, 342.7, 208.1, 210.2)
for x in (354.5, 351.4, 348.2, 345.0):
    bbox(
        round(x - 1.3, 2),
        round(x + 1.3, 2),
        203.7,
        216.8,
        line_mm=0.4,
        corner_r=1.2,
        note="column of the channel level meter, filled with small dots (too small to count on the photos)",
    )
bbox(263.0, 272.0, 204.0, 217.0)
bsay("MIC to BOOTH OUT", 275.0, 299.0, 206.2, 208.2, note="switch ON / OFF")
bsay("ON/OFF", 275.0, 284.5, 209.6, 211.6)
bring("sum of the microphones", 311.0, 210.5, 1.6)
bring("sum before BOOTH OUT", 261.0, 229.8, 1.6)
bring("sum of the channels", 281.0, 259.0, 1.6)
bring("sum before MASTER OUT", 265.0, 259.0, 1.6)
bring("sum of the CUE keys", 277.0, 286.0, 1.5)
blines(
    "from the microphone switches to the booth switch",
    (318.5, 217.0, 318.5, 210.5),
    (318.5, 210.5, 312.6, 210.5),
    (309.4, 210.5, 272.0, 210.5),
    (263.0, 210.5, 261.0, 210.5),
    (261.0, 210.5, 261.0, 228.2),
)
blines(
    "from the crossfader to the sums",
    (287.5, 249.5, 282.0, 257.7),
    (287.5, 268.5, 282.0, 260.3),
    (279.4, 259.0, 266.6, 259.0),
    (263.4, 259.0, 251.5, 259.0),
    (268.0, 259.0, 268.0, 229.8),
    (268.0, 229.8, 262.6, 229.8),
    (259.4, 229.8, 251.5, 229.8),
)
for k, t_ in enumerate(("CH3 CUE", "CH1 CUE", "CH2 CUE", "CH4 CUE")):
    bbox(283.0, 299.0, round(277.0 + 4.375 * k, 2), round(277.0 + 4.375 * (k + 1), 2), line_mm=0.4, corner_r=0.5)
    bsay(t_, 284.7, 297.3, round(278.1 + 4.375 * k, 2), round(280.1 + 4.375 * k, 2))
    blines("to the sum of the CUE keys", (283.0, round(279.2 + 4.375 * k, 2), 278.4, 286.0))
bbox(253.5, 265.0, 281.5, 294.5)
bsay("MIX", 256.6, 261.9, 287.0, 289.1)
bbox(240.0, 265.0, 270.0, 275.0, corner_r=0.5)
bsay("MASTER CUE", 243.1, 261.9, 271.4, 273.5)
blines("to the headphones mix", (275.5, 286.0, 265.0, 286.0), (259.5, 275.0, 259.5, 281.5), (253.5, 288.0, 251.5, 288.0))
for y0, y1 in ((223.5, 236.5), (252.5, 265.5), (281.5, 294.5)):
    bbox(240.0, 251.5, y0, y1)
    bsay("LEVEL", 241.4, 250.3, round(y0 - 3.1, 2), round(y0 - 0.9, 2))
    bvol(245.75, (y0 + y1) / 2)
blines(
    "three lines to the computer, arrow heads at x 452",
    (281.0, 260.6, 281.0, 299.0),
    (281.0, 299.0, 452.0, 299.0),
    (277.0, 287.5, 277.0, 300.7),
    (277.0, 300.7, 452.0, 300.7),
    (273.0, 259.0, 273.0, 302.5),
    (273.0, 302.5, 452.0, 302.5),
)
bbox(228.5, 237.0, 243.0, 256.0, corner_r=1.5, note="master level meter, two columns of small dots")
bsay("BOOTH OUT", 206.0, 222.8, 223.4, 225.7)
bsay("MASTER OUT1", 204.5, 224.7, 243.0, 245.2)
bsay("MASTER OUT2", 204.5, 225.5, 265.6, 267.7)
blines(
    "to the outputs",
    (240.0, 229.8, 222.0, 229.8),
    (240.0, 259.0, 226.5, 259.0),
    (232.8, 256.0, 232.8, 259.0),
    (226.5, 249.5, 226.5, 271.8),
    (226.5, 249.5, 221.5, 249.5),
    (226.5, 271.8, 221.0, 271.8),
    (240.0, 286.0, 217.5, 286.0),
    (237.5, 286.0, 237.5, 302.5),
    (237.5, 302.5, 217.0, 302.5),
)
bdots("BOOTH OUT sockets", 5.2, (218.0, 229.8), (211.0, 229.8))
bdots("MASTER OUT2 sockets", 4.4, (218.0, 271.8), (211.5, 271.8))
bdots("large headphones socket", 5.3, (214.0, 286.0))
bdots("small headphones socket", 4.4, (214.0, 302.5))
for x in (218.0, 211.0):
    bring("XLR socket", x, 249.5, 2.6, 0.4)
    bdots("pins of the XLR socket", 0.8, (x, 248.4), (x - 1.0, 249.9), (x + 1.0, 249.9))
bot("printed_icon", [451.6, 299.1, 456.4, 302.9], icon="USB sign")
# right block, seen from below at the left
W5 = "use neutral words on your model"
bot("brand_mark", [571.5, 132.0, 627.0, 140.0], what="maker logo", note="leave blank: never draw a maker logo")
bsay("DJ CONTROLLER MODEL DDJ-SX2", 557.0, 627.0, 146.5, 150.0, note=W5)
bsay("CONTRÔLEUR POUR DJ MODELE DDJ-SX2", 541.0, 627.0, 153.5, 157.0, note=W5)
bsay("one line in Korean", 571.0, 627.0, 160.0, 163.5, note="three to four words in Korean letters; leave out")
bbox(495.0, 534.0, 145.5, 154.0, line_mm=0.35, corner_r=0.1)
bsay("5 V", 522.5, 531.0, 148.0, 151.6)
blines(
    "sign for direct current",
    (513.5, 149.0, 519.5, 149.0),
    (518.0, 150.9, 519.5, 150.9),
    (515.8, 150.9, 517.3, 150.9),
    (513.5, 150.9, 515.0, 150.9),
    mm=0.45,
)
bsay("3,0 A", 498.5, 510.5, 148.0, 151.6)
bbox(495.0, 534.0, 156.0, 164.5, line_mm=0.35, corner_r=0.1)
bsay("CAN ICES-3(B)/NMB-3(B)", 497.0, 532.0, 159.0, 161.5, note="approval line, end not readable on the photo; leave out")
bbox(495.0, 627.0, 167.5, 185.5, line_mm=0.35, corner_r=0.1, note="frame of the approval text")
for i, l in enumerate(
    (
        "This device complies with Part 15 of the FCC Rules. Operation is subject to the",
        "following two conditions: (1) This device may not cause harmful interference, and",
        "(2) this device must accept any interference received, including interference that may",
        "cause undesired operation.",
    )
):
    bsay(
        l,
        497.0 if i < 3 else 586.0,
        625.5,
        round(169.5 + 4 * i, 2),
        round(171.5 + 4 * i, 2),
        note="small approval text; where a line breaks is a guess",
    )
for x0, x1, y0, y1, w in (
    (613.0, 623.5, 190.0, 203.0, "mark of an approval body"),
    (594.0, 604.0, 192.0, 201.0, "CE approval sign"),
    (549.0, 555.0, 190.0, 199.0, "mark of an approval body"),
    (517.0, 526.0, 191.0, 202.0, "mark of an approval body"),
    (499.0, 508.0, 191.0, 202.0, "mark of an approval body"),
):
    bot("brand_mark", [x0, y0, x1, y1], what=w, note="leave blank: approval sign")
bot("printed_icon", [576.0, 190.0, 585.0, 203.0], icon="crossed-out wheeled bin with a bar under it", line_mm=0.5)
bsay("number of the approval", 535.0, 566.0, 200.0, 203.0, note="leave out")
# left block, seen from below at the right
bsay("PERFORMANCE", 112.0, 154.0, 148.0, 152.0)
bsay("DJ CONTROLLER", 110.0, 154.0, 154.0, 158.0)
bot("brand_mark", [98.0, 162.5, 154.0, 172.5], what="product name in large letters", note="leave blank: never draw a maker logo")
bsay("PIONEER CORPORATION", 98.0, 154.0, 179.0, 182.0, note=W5)
bsay("DESIGNED BY PIONEER IN JAPAN", 98.0, 154.0, 190.0, 193.5, note=W5)
bsay("CONÇU PAR PIONEER AU JAPON", 98.0, 154.0, 196.0, 199.5, note=W5)
blines("line between the words and the label", (92.5, 147.5, 92.5, 200.0), mm=0.5)
for y0, y1 in ((174.0, 177.5), (179.0, 182.0), (184.0, 187.0)):
    bsay("line in Korean", 38.0, 86.0, y0, y1, note="small Korean letters; leave out")
bsay("MADE IN CHINA", 48.0, 74.0, 191.0, 194.0, note=W5)
bsay("FABRIQUE EN CHINE", 44.0, 78.0, 197.0, 200.0, note=W5)
P.extra["bottom_panel"] = dict(
    reads="from below with the rear edge up: x then falls to the right",
    coordinates="x and y as on the top, on the face of the base (z 2.04)",
    tol_mm=1.2,
    colour="light grey",
    prints=BOT,
)

# ---- spare part pictures (parts shop with this unit's own list) ---------------------------------------------------------------
SHOP = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/500x659/products/"
for ids, no, pic, slug, what in (
    ("key_fx", "100-S1-2993", "370463/114867/100-S1-2993-HA__93947.1567173884.jpg?c=2", "button-on", "ON key"),
    ("key_fx", "100-S1A-2993", "370485/113716/tap-button-2__45576.1556868400.jpg?c=2", "tap-button-100-s1a-2993-ha", "TAP key"),
    (
        "key_hcue",
        "100-S1B-2993",
        "370490/113718/button-cue-15__85492.1556868401.jpg?c=2",
        "button-cue-1-100-s1b-2993-ha",
        "headphones CUE key",
    ),
    (
        "key_hcue",
        "100-S1C-2993",
        "370495/113720/master-cue-button-2__28614.1556868402.jpg?c=2",
        "master-cue-button",
        "MASTER CUE key",
    ),
    (
        ["key_load", "key_load_blue"],
        "100-S1D-2993",
        "370497/115402/100-S1D-2993-HA__25836.1573069491.jpg?c=2",
        "button-load",
        "LOAD key",
    ),
    (
        "key_autoloop",
        "100-S1E-2993",
        "370498/113721/auto-loop-button-3__22991.1556868403.png?c=2",
        "auto-loop-button",
        "AUTO LOOP key",
    ),
    (
        "key_grid",
        "100-S1B-2989",
        "370487/113717/censor-button-3__85838.1556868401.jpg?c=2",
        "censor-button-1",
        "small key with the light bar",
    ),
    (
        "key_back",
        "100-S1-2992S",
        "370462/115786/100-S1-2992S-HA__05993.1590457174.jpg?c=2",
        "button-2-key",
        "BACK and LOAD PREPARE keys",
    ),
    ("knob", "100-S1-3006", "370476/113714/fx-rotate-knob-3__24113.1556868400.jpg?c=2", "knob-fx", "tall knob"),
    ("knob_beats", "100-S1-3007", "370478/115293/100-S1-3007__42364.1569502571.jpg?c=2", "knob-beat", "BEATS knob"),
    ("knob_level", "100-S1-3008", "370479/115605/100-S1-3008-HA__59633.1579288427.jpg?c=2", "knob-gain", "short knob"),
    ("browse_knob", "100-S1-3010", "370481/113715/browser-rotate-knob-2__24347.1556868400.jpg?c=2", "knob-browse", "browse knob"),
    (
        "tempo_cap",
        "100-S1-3005",
        "370474/113712/speed-push-button-3__92333.1556868399.jpg?c=2",
        "button-speed-push",
        "tempo slider cap",
    ),
    (
        "jog_display",
        "100-S1-2985",
        "370457/113708/windows-lens-2__54532.1556868397.jpg?c=2",
        "windows-lens",
        "window of the jog display",
    ),
    ("input_switch", "100-S1-3004", "370473/113711/button-33__45112.1556868399.jpg?c=2", "button-3", "slide of the input switch"),
    (
        "gnd_post",
        "200-S1-665",
        "370589/117040/200-S1-665-HA__82829.1686761294.png?c=2",
        "ground-terminal-200-s1-665-ha",
        "ground terminal",
    ),
    (
        "screw_m3",
        "602-HP1010K-182",
        "370747/113778/screw-12__34136.1556868427.jpg?c=2",
        "screw-602-hp1010k-182-ha",
        "screw of the top sheet",
    ),
    (
        "screw_plate",
        "602-CTF3010-698B",
        "370744/113776/screw-7__56733.1556868426.jpg?c=2",
        "screw-602-ctf3010-698b-ha",
        "screw of the crossfader plate",
    ),
    (
        "screw_bottom",
        "602-PTP3012-571",
        "370754/114884/602-PTP3012-571-HA__91380.1567174268.jpg?c=2",
        "screw-602-ptp3012-571-ha",
        "screw of the bottom case",
    ),
):
    P.spare(ids, no, SHOP + pic, PG + slug + "/", what)

# ---- how the lit pieces look when they are off (daylight photo UTOP, review photos RJOG, RFLIP) ------------------------------------
CLEAR = "clear grey edge (#7d8488), black top, dull grey letters (#77797b)"
for ids, off in (
    (
        (
            "key_fx",
            "key_mode",
            "key_autoloop",
            "key_hcue",
            "key_load",
            "key_load_blue",
            "key_fxassign",
            "key_loop",
            "key_censor",
            "key_keylock",
        ),
        CLEAR,
    ),
    (("key_grid",), "clear grey edge (#7d8488), black top, dull grey bar"),
    (("key_slip",), "black dome, pale grey dot (#8a8b8f), dark grey ring"),
    (("key_deck", "key_deck_white"), "black disc, dull grey figure, clear grey ring (#7d8488)"),
    (("key_play", "key_cue", "key_sync"), "letters dark grey (#5a5c5e) in the silver face"),
    (("key_flip_rec",), "clear red-pink edge, black field, dull red dot"),
    (("key_flip_start",), "clear pale lilac-grey edge, black field, pale triangle"),
    (("pad",), "milky white (#dcdfda), no colour"),
    (("jog_display",), "black window; the bars and the rings stay visible as grey print (#77777c)"),
    (("meter_lens", "meter_lens_short"), "black window, the lights hardly show"),
    (("takeover_led",), "dark grey triangle"),
):
    for i in ids:
        q = P.parts[i]
        q["light"] = dict(q["light"] or dict(colour="green, amber, red", where="the lights behind the window"), off=off)
        q["detail"].append(f"When off: {off}.")

# ---- more pictures of real units --------------------------------------------------------------------------------------------
for ids, key, shows in (
    (("key_deck", "key_deck_white", "key_slip", "jog_display", "jog_plate", "key_sync", "key_cue"), "RJOG", "on a real unit"),
    (("jog_rim", "key_mode", "key_loop", "key_autoloop"), "RFLIP", "unlit on a real unit, close up"),
    (
        ("key_fx", "key_load", "key_censor", "pad", "jog_display", "tempo_cap", "meter_lens", "browse_knob", "top_cover"),
        "UTOP",
        "off, in daylight",
    ),
    (("front_well", "knob_level"), "RCURVE", "CROSS FADER CURVE knob popped out"),
    (("input_switch", "jack_635", "jack_35", "front_well", "screw_wall"), "RFRONT", "front wall of a real unit"),
    (
        (
            "xlr_out",
            "rca",
            "rca_red",
            "rca_well",
            "jack_635",
            "gnd_post",
            "combo",
            "usb_b",
            "dc_jack",
            "power_switch",
            "kensington_slot",
            "cord_hook",
        ),
        "RREAR",
        "rear wall of a real unit",
    ),
    (("usb_b", "dc_jack", "rca", "cord_hook"), "UJACK", "sockets of a used unit"),
    (
        ("knob", "knob_level", "knob_filter", "browse_knob", "key_hcue", "fader_cap", "assign_switch", "fader_plate"),
        "RMIX",
        "mixer of a real unit",
    ),
    (("screw_bottom", "rating_label", "foot"), "UU", "on the underside"),
    (("cover_end",), "UEND", "right end"),
    (("cover_end",), "UBACK", "left end"),
    (("top_cover", "cover_end"), "xIN1", "the sheet lifted off in one piece"),
    (("jog_rim",), "xIN5", "wheel from below"),
    (("fader_plate", "fader_cap"), "xIN3", "crossfader bay and fader stems"),
):
    for i in ids:
        P.parts[i]["references"].append(P.ref((key, shows if key[0] != "x" else "sister unit DDJ-SX, same build: " + shows)))

# ---- what is open, how to start ----------------------------------------------------------------------------------------------
P.gaps = [
    "Underside: measured on one photo of a used unit, straightened with one camera, about 1.2 mm; the screw places agree with the exploded view within 1 to 2 mm. Very small words there (Korean lines, approval lines, the serial label) cannot be read.",
    "Many sizes of pieces that do not show in the drawings (inside of sockets, wells, gaps) were measured on pictures of the DDJ-SX. Only pieces with the same maker part number, or the same shape in both manuals, were taken over; each says so in its list of pictures.",
    "Both ends are only seen at an angle; their outline is in the front and rear drawings, the lettering on them was measured on the DDJ-SX within 2 mm and looks the same here.",
    "Inside: only photos of an opened DDJ-SX, nothing measured there.",
    "The published depth of 353.4 mm counts the cord hook (6.3) and the front knobs popped out (7.0); the case is 340.0 deep. The straight-on maker picture gives 341.4 for the case, 0.4 per cent more than both plan drawings; the drawing is kept.",
    "No picture shows the FLIP keys, the SLOT key and the clear jog ring from the side: their heights are estimates.",
    "Left, right and bottom: only photos of used units show them straight enough to read (UEND, UBACK, UU); no maker picture of those sides exists.",
    "The three slots in the roof of each hand hollow are seen on one photo only; their depth is not known.",
]
P.brief = dict(
    summary="Long flat 4-channel controller: one brushed black metal sheet with folded ends on a black plastic case whose lower ends are cut away. Two silver jog wheels with dark rims in clear plastic rings, a FLIP group beside each jog, pads that light in every colour, mixer in the middle.",
    start_from="bottom_case, top_cover, then jog_ring and jog_rim, then the keys by row",
    new_shapes=["jog_ring", "jog_rim", "jog_display", "tempo_cap", "knob", "key_well", "key_flip_rec", "cord_hook"],
)
P.play = [
    "PLAY/PAUSE, CUE, SYNC: transport; SHIFT and SYNC: sync off.",
    "Jog: scratch on the plate, nudge on the rim.",
    "SLIP: the track runs on under scratches and loops; with SHIFT it switches VINYL.",
    "CENSOR plays backwards while held; the track runs on under it.",
    "Needle search strip: touch to jump in the track.",
    "HOT CUE, ROLL, SLICER, SAMPLER choose what the eight pads do, with SHIFT the second set below each key; hold HOT CUE for QUANTIZE.",
    "FLIP: REC records your cue jumps, START plays them, SLOT picks the memory.",
    "AUTO LOOP, 1/2X, 2X, IN, OUT: loops; hold IN for a loop of 4 beats. PARAMETER: options of the pad mode.",
    "DECK 1/3 and 2/4: which deck a side controls; both keys together: DUAL.",
    "FX 1 to 3 with ON, BEATS with TAP: effects of the software.",
    "Mixer per channel: input switch in the front wall, FX 1/2, TRIM, HI, MID, LOW, FILTER, CUE, fader, crossfader assign.",
    "SAMPLER VOLUME: the fader in the middle.",
    "LEVEL and CROSS FADER CURVE in the front wall pop out when pressed.",
]
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note="the straight-on maker picture after its lens and tilt were taken out with 45 printed tags of the drawing (0.07 and 0.18 mm rms): 6.8 px per mm, rear left corner of the case at px 20, 60; tall pieces lean outward by perspective. The automatic edge check of the kit, run with this fixed place and scale, counts only 41 of 152 pieces within 0.5 mm: it takes the edge of the light round the lit keys and of leaning tall pieces; not every one of the others was looked at by eye",
    )
for src, name in (("ANG", "ang"), ("ANG2", "ang2"), ("SHERO", "shero"), ("SANGLE", "sangle")):
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(src, f"work/cam-{name}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
