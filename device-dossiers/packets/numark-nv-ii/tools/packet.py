"""Numark NV and Numark NV II packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
Both units have the same case and the same controls in the same places (the two drawings agree to 0.4 mm). One text makes both packets; ID says which.
"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "numark-nv-ii"
II = ID.endswith("-ii")
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
NVM = "https://www.numark.com/images/product_downloads/NV-UserGuide-v1.2.pdf"
N2M = "https://www.numark.com/images/product_downloads/NVii-UserGuide-v1.1.pdf"
DW = "https://djworx.com/wp-content/uploads/2014/09/"
if II:
    MAN = "manual/NVii-UserGuide-v1.1.pdf"
    P.source("TOP", MAN, page=4, title="User guide p.4: top view drawing", tag="drw", tol=0.3)
    P.source("GRF", MAN, page=20, title="User guide p.20: rear and front panel drawing")
    P.source("SPEC", MAN, page=97, title="User guide: specifications")
    L_ = (
        ("ORTHO", "numark_NVII_ortho_3000x1875_web.jpg", "Maker picture, straight from above, 3000 px"),
        ("ANGLE", "numark_NVII_angle_3000x1875_web.jpg", "Maker picture, three-quarter view from the front left, 3000 px"),
        ("ANGLE2", "numark_NVII_angle2_crop_3000x1875_web.jpg", "Maker picture, right deck and right end, 3000 px"),
        ("REAR", "numark_NVII_rear_3000x1875_web.jpg", "Maker picture, rear at desk level, 3000 px"),
        (
            "DET1",
            "numark_NVII_detail1_3000x1875_web.jpg",
            "Maker photo of a real unit: right jog wheel, pitch slider, FX row and display, 3000 px",
        ),
        (
            "DET2",
            "numark_NVII_detail2_3000x1875_web.jpg",
            "Maker photo of a real unit: mixer, knobs and fader caps from the side, 3000 px",
        ),
        (
            "DET3",
            "numark_NVII_detail3_3000x1875_web.jpg",
            "Maker photo of a real unit: left deck with pads, pitch slider and front left corner, 3000 px",
        ),
        ("FLAT", "sera_numark-v2-top-down-flat-xl.jpg", "Serato hardware page, straight-on top view, 1800 px"),
        ("TOPANGLE", "sera_numark-v2-top-down-angle-xl.jpg", "Serato hardware page, steep view from the front right, 1800 px"),
        ("REVERSE", "sera_numark-v2-reverse-xl.jpg", "Serato hardware page, rear view, 1800 px"),
        ("KNOBS", "numark_2.jpg", "Maker photo: mixer knobs close up"),
        ("PADS", "numark_4.jpg", "Maker photo: pads and striped field close up"),
        ("SHOPK5", "korn_266893_5.jpg", "Shop photo: mixer close up, 1500 px"),
        ("SHOPK4", "korn_266893_4.jpg", "Shop photo: right deck close up, 1500 px"),
        ("SHOPK6", "korn_266893_6.jpg", "Shop photo: left deck close up, 1500 px"),
        ("USED1", "marktplaats_9e735e8c", "Used unit from above"),
        ("USED2", "marktplaats_61d86733", "Used unit: rear, right half of the sockets"),
        ("USED3", "marktplaats_2a15bc0e", "Used unit: rear, left half of the sockets"),
        ("VS", "djworx_nv-vs-nv-ii-gofaster-stripes.jpg", "NV and NV II one above the other, straight from above"),
    )
    P.source("SIS", url=NVM, page=3, title="Sister unit in the same case (NV): user guide p.3, top view drawing", kind="manual")
    P.source("ELEV", url=NVM, page=20, title="Sister unit in the same case (NV): user guide p.20, front elevation", kind="manual")
    P.source("RELEV", url=NVM, page=19, title="Sister unit in the same case (NV): user guide p.19, rear elevation", kind="manual")
    LQ = "https://cdn.long-mcquade.com/files/clearance/lg_146_2831ddca1d305e4ef5d2e06224aca9d0_10000142"
    for k, n, t in (
        ("LREAR", "15", "rear, BOOTH to BALANCED OUTPUT"),
        ("LREAR2", "16", "rear, POWER to MIC"),
        ("LFR", "17", "front right corner"),
        ("LFL", "18", "front left corner"),
    ):
        P.source(k, url=LQ + n + ".webp", title=f"Sister unit in the same case (NV), used: {t}, close up, 1100 px", kind="photo")
    P.source(
        "XF",
        url=DW + "numark-nv-22.jpg",
        title="Sister unit in the same case (NV): crossfader module lifted out, 2048 px",
        kind="photo",
    )
    P.source(
        "PITCH",
        url=DW + "numark-nv-8.jpg",
        title="Sister unit in the same case (NV): pitch slider close up, 2048 px",
        kind="photo",
    )
    P.source(
        "SIDEL",
        url="https://www.numark.com/images/product_large/NV_side_left_web_1200x750.jpg",
        title="Sister unit in the same case (NV): maker picture, left end, 1200 px",
        kind="photo",
    )
    KEYS, FXK, MIXP, FRONTP, WHEEL = "DET3", "DET1", "DET2", "DET3", "DET1"
else:
    MAN = "manual/NV-UserGuide-v1.2.pdf"
    P.source("TOP", MAN, page=3, title="User guide p.3: top view drawing", tag="drw", tol=0.3)
    P.source("ELEV", MAN, page=20, title="User guide p.20: front elevation")
    P.source("RELEV", MAN, page=19, title="User guide p.19: rear elevation")
    P.source("SPEC", MAN, page=97, title="User guide p.97: specifications")
    LQ = "long-mcquade_lg_146_2831ddca1d305e4ef5d2e06224aca9d0_10000142"
    L_ = (
        ("ORTHO", "sera_numark-nv-top-down-xl.jpg", "Serato hardware page, straight-on top view, 1800 px"),
        ("ORTHO2", "numark_NV_ortho_web_1200x750.jpg", "Maker picture, straight from above, 1200 px"),
        ("ANGLE", "sera_numark-nv-top-down-angle-xl.jpg", "Serato hardware page, steep three-quarter view, 1800 px"),
        ("AWARD", "numark_NV_award_1200x750.jpg", "Maker picture, three-quarter view, 1200 px"),
        ("FRONT", "sera_numark-nv-front-xl.jpg", "Serato hardware page, front, slightly from above, 1800 px"),
        ("REAR", "sera_numark-nv-reverse-xl.jpg", "Serato hardware page, rear at desk level, 1800 px"),
        ("REVERSE", "numark_NV_rear_web_1200x750.jpg", "Maker picture, rear at desk level, 1200 px"),
        ("SIDEL", "numark_NV_side_left_web_1200x750.jpg", "Maker picture, left end, 1200 px"),
        ("SIDER", "numark_NV_side_right_web_1200x750.jpg", "Maker picture, right end, 1200 px"),
        ("N1", "djworx_numark-nv-1.jpg", "Review photo: left deck from the front, 2048 px"),
        ("N11", "djworx_numark-nv-11.jpg", "Review photo: SLIP key, FX 1 key and knob close up, 2048 px"),
        ("N12", "djworx_numark-nv-12.jpg", "Review photo: front left corner with the headphone jacks, 2048 px"),
        ("N15", "djworx_numark-nv-15.jpg", "Review photo: TOUCH FX key straight on, 1490 px"),
        ("N16", "djworx_numark-nv-16.jpg", "Review photo: SYNC, CUE and PLAY keys, 1365 px"),
        ("N17", "djworx_numark-nv-17.jpg", "Review photo: mixer from the front, 2048 px"),
        ("N18", "djworx_numark-nv-18.jpg", "Review photo: whole front, 2048 px"),
        ("N2", "djworx_numark-nv-2.jpg", "Review photo: left display housing, 2048 px"),
        ("XF", "djworx_numark-nv-22.jpg", "Review photo: crossfader module lifted out, 2048 px"),
        ("N3", "djworx_numark-nv-3.jpg", "Review photo: level lamps close up, 2048 px"),
        ("N41", "djworx_numark-nv-4-1.jpg", "Review photo: pads and mode keys, 2048 px"),
        ("N6", "djworx_numark-nv-6.jpg", "Review photo: front right corner with its knobs, 2048 px"),
        ("PITCH", "djworx_numark-nv-8.jpg", "Review photo: pitch slider and takeover lamps, 2048 px"),
        ("N9", "djworx_numark-nv-9.jpg", "Review photo: PARAMETER ADJUST and PITCH BEND keys, 2048 px"),
        ("SCR", "pcdn_numark-screen.jpg", "Straight picture of the left display and its controls, 853 px"),
        ("SCRA", "pcdn_screen21.jpg", "Left display housing at an angle"),
        ("BACK", "pcdn_numarknvback.jpg", "Rear sockets straight on, 1371 px"),
        ("UDECK", "marktplaats_c73bbac4", "Used unit from the left end: jog wheel, pitch cap, knobs"),
        ("UTOP", "marktplaats_0812096f", "Used unit straight from above"),
        ("UREAR", "marktplaats_dc2ace69", "Used unit from the rear"),
        ("LREAR", LQ + "15.webp", "Used unit: rear, BOOTH to BALANCED OUTPUT, 1100 px"),
        ("LREAR2", LQ + "16.webp", "Used unit: rear, POWER to MIC, 1100 px"),
        ("LFR", LQ + "17.webp", "Used unit: front right corner, 1100 px"),
        ("LFL", LQ + "18.webp", "Used unit: front left corner, 1100 px"),
        ("LTOP", LQ + "12.webp", "Used unit: left deck from above"),
        ("LMIX", LQ + "13.webp", "Used unit: mixer from above"),
    )
    P.source(
        "SIS",
        url=N2M,
        page=4,
        title="Sister unit in the same case (NV II): user guide p.4, top view drawing with finer lines",
        kind="manual",
    )
    PL_ = "https://www.numark.com/images/product_large/NVII_"
    P.source(
        "DET1",
        url=PL_ + "detail1_3000x1875_web.jpg",
        title="Sister unit in the same case (NV II): right jog wheel, pitch slider, FX row, 3000 px",
        kind="photo",
    )
    P.source(
        "DET2",
        url=PL_ + "detail2_3000x1875_web.jpg",
        title="Sister unit in the same case (NV II): mixer from the side, 3000 px",
        kind="photo",
    )
    P.source(
        "SREAR",
        url=PL_ + "rear_3000x1875_web.jpg",
        title="Sister unit in the same case (NV II): rear at desk level, 3000 px",
        kind="photo",
    )
    KEYS, FXK, MIXP, FRONTP, WHEEL = "N41", "N11", "N17", "N12", "UDECK"
PH = sorted(os.listdir(f"{P.raw}/photo"))
for k, f, t in L_:
    P.source(k, f if f in PH else next(q for q in PH if q.startswith(f.rsplit(".", 1)[0]) and not q.endswith(".json")), title=t)
SPA = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/"
SHOP = {
    "CAPSHOP": ("358962/116295/PT11106163__28116.1651762357.jpg", "PT11106163, fader cap"),
    "PITCHSHOP": ("358952/108458/yhst-15436568105612_2269_103204088__35185.1544683868.jpg", "PT1110612401, pitch cap"),
    "FXSHOP": ("379787/116468/TWPT11106504__55442.1663338968.png", "TWPT11106504, FX and BEAT knob"),
    "FILTSHOP": ("379784/111954/knob-filter-18mm-3__43542.1544686565.jpg", "TWPT1110649801, FILTER knob 18 mm"),
    "EQSHOP": (
        "379786/111956/knob-gain-treble-mid-bass-3__47673.1544686566.jpg",
        "TWPT11106502, GAIN / TREBLE / MID / BASS knob",
    ),
    "LCDSHOP": ("379875/115710/TFTVT043ALN05T0FT4__26091.1583341824.jpg", "TFTVT043ALN05T0FT4, 4.3 inch display"),
    "MICSHOP": ("376192/110993/yhst-15436568105612_2268_2506027__00794.1544686060.jpg", "BART-K00701, small knob"),
    "KEYSHOP": ("379862/116775/PT1110657403__23187.1676486055.png", "PT1110657403, SYNC, CUE, PLAY key set"),
    "FX1SHOP": ("379844/111984/button-fx1-printing-2__99104.1544686581.jpg", "PT1110619507, FX 1 key"),
    "WHEELSHOP": ("379832/113638/NP311MAR229__42016.1550652599.jpg", "NP311MAR229, wheel plate"),
    "SCREWSHOP": ("364030/109292/ground-screw-numark-2__05891.1544684582.jpg", "MT1101878, thumb screw"),
}
for k, (f, t) in SHOP.items():
    P.source(k, url=SPA + f, title="Spare part " + t, kind="photo")
T = P.drawing("work/top.json", "TOP")


def S(x, y, w, tol=1.0, h=None):
    """the drawn shape centred at x, y that is w wide; where this drawing hides it behind a number, the same shape of the sister drawing"""
    L = [f for f in T.F.values() if abs(f["x"] - x) < tol and abs(f["y"] - y) < tol and abs(f["w"] - w) < 0.4]
    if not L:
        return Shape(
            dict(x=x, y=y, w=w, h=h or w, x0=x - w / 2, x1=x + w / 2, y0=y - (h or w) / 2, y1=y + (h or w) / 2, id="sister"),
            "SIS",
            "drw",
            0.4,
            "the same place on the drawing of the sister unit",
        )
    return T[min(L, key=lambda f: abs(f["w"] - w) + 0.3 * math.hypot(f["x"] - x, f["y"] - y))["id"]]


ele = lambda v, how, tol=0.2: drw(v, "ELEV", how, tol)
rel = lambda v, how, tol=0.25: drw(v, "RELEV", how, tol)
d2 = lambda v, how, tol=0.4: photo(v, "DET2", how, tol)
ZB = 1.5  # lowest level of the case above the desk: the feet are 1.5 thick
# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(549.0, "SPEC", "size to the millimetre", 0.5), drw(
    319.3 if not II else 318.8, "TOP", "case outline without sockets and front knobs, width 549 as the scale", 0.6
)
H, FOOT = ele(31.4, "top face above the desk"), ele(1.5, "rubber below the end blocks")
P.identity = dict(
    brand="Numark",
    model="NV II" if II else "NV",
    maker="Numark (inMusic Brands)",
    category="controller",
    decks=2,
    mixer_channels=4,
    year_released=pub(2016 if II else 2014, "SPEC", "guide and reviews of that year"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller with two displays"; never as the maker\'s product.',
    colours=["black"],
)
XC, YC = float(W) / 2, float(D) / 2
FX_ = [(44.5, 20), (504.5, 20), (44.5, 292), (504.5, 292)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(6.0, "TOP", "case outline", 0.4),
    published=dict(
        width_mm=pub(549, "SPEC"),
        depth_mm=pub(340, "SPEC", "with rear sockets and front knobs"),
        height_mm=pub(54, "SPEC", "with the knob on the display"),
        weight_kg=pub(3.2, "SPEC"),
    ),
    measured=dict(
        overall_depth_mm=drw(338.9, "TOP", "RCA sockets to the front knobs: 319.3 + 8.9 + 10.7", 0.8),
        overall_height_mm=ele(51.8, "desk to the top of the SEL knob"),
        housing_top_z_mm=ele(48.4, "rear edge of the display housings"),
        pan_z_mm=ele(6.5, "flat underside between the blocks"),
    ),
    feet=dict(
        count=4,
        size_mm=[39.0, 12.0],
        centres_mm=[list(q) for q in FX_],
        note="their width and place from left to right are drawn in the front and rear elevation; length and place from front to rear are not on any picture found (estimate)",
    ),
    engine=dict(
        body_color="#141517",
        face_color="#141517",
        top_color="#161719",
        legend_color="#e9e9ea",
        legend_dim_color="#c9c9cb",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[2.7, 197.7], finish="satin black, fine leather-like texture"),
        dict(id="mixer", x=[198.7, 350.4], finish="mirror gloss black"),
        dict(id="deck_right", x=[351.3, 546.3], finish="satin black, fine texture"),
    ],
    seams=[dict(x=198.2, y0=2.7, y1=316.7), dict(x=350.8, y0=2.7, y1=316.7)],
)
P.materials = [
    dict(
        part="case",
        material="ABS (est)",
        finish="satin black, fine leather-like texture on top and walls",
        color="#141517",
        src=FRONTP,
    ),
    dict(part="mixer plate", material="gloss film or acrylic (est)", finish="mirror gloss black", color="#060607", src=MIXP),
    dict(
        part="jog wheel",
        material="plastic, metallic silver paint; metal plate on top",
        finish="satin silver, plate with spun hairlines",
        color="#b4b6bb",
        src=WHEEL,
    ),
    dict(
        part="display window",
        material="glass or acrylic, black print behind (est)",
        finish="mirror gloss",
        color="#050506",
        src="DET1",
    ),
]
P.specs = dict(
    power="12 V DC, 2 A, centre positive",
    display="two 4.3 inch colour displays",
    audio_out="RCA MASTER and BOOTH, two XLR, 6.35 mm and 3.5 mm headphones",
    audio_in="RCA line, 6.35 mm microphone",
    jog="touch sensitive, not motorised, 27 grip grooves",
    pads="8 a deck, RGB",
    weight_kg=3.2,
)
P.io = [
    dict(panel="rear", what=w_, count=n_)
    for w_, n_ in (
        ("POWER key", 1),
        ("12 V DC socket", 1),
        ("cable hook with thumb screw", 1),
        ("USB type B", 1),
        ("INPUT, RCA pair", 1),
        ("MIC, 6.35 mm", 1),
        ("BOOTH, RCA pair", 1),
        ("MASTER, RCA pair", 1),
        ("BALANCED OUTPUT, XLR", 2),
    )
] + [
    dict(panel="front", what=w_, count=1)
    for w_ in ("headphones 3.5 mm", "headphones 6.35 mm", "CUE BLEND knob", "SPLIT switch", "HEADPHONE VOLUME knob")
]
P.check("overall depth on the drawing against the guide (340 mm with sockets and knobs)", 338.9, 340, "SPEC", 1.6)
P.check("overall height, desk to the SEL knob, against the guide", 51.8, 54, "SPEC", 2.5)
P.check("case depth on the straight-on picture of the NV II (4.538 px a mm)", (1645 - 197.5) / 4.538, D, "TOP", 0.9)
P.check("RCA pitch on the rear elevation against the usual 14 to 15 mm", 441.4 - 426.45, 14.9, "RELEV", 1)
P.check(
    "display window against a 4.3 inch panel (95.04 x 53.86 mm active)",
    S(99.37, 57.69 if not II else 55.17, 95.1).w,
    95.04,
    "TOP",
    0.3,
)

# ---- chassis pieces ------------------------------------------------------------------------------------------------------
sh = float(H) - ZB
PAN = 5.0
P.part(
    "upper_shell",
    "Case: four walls, rounded lower edge, rim round the top",
    "chassis",
    dict(w=W, d=D, h=H - ZB),
    dims=dict(
        corner_r=drw(6.0, "TOP", "case outline", 0.4),
        lower_edge_r=ele(6.0, "round lower edge, 12.3 to 6.5 above the desk", 0.4),
        top_edge_r=ele(1.0, "soft edge", 0.4),
        draft_ends=ele(0.4, "end walls lean in by 0.4 down to 12.3"),
        rim_w=drw(2.66, "TOP", "edge to the inner line", 0.2),
        pocket_w=drw(543.7, "TOP", "inner line of the rim"),
        pocket_d=drw(314.0, "TOP", "inner line of the rim"),
        pocket_depth=est(2.0, "as deep as the top plates are drawn thick", 0.7),
        apron_x0=rel(11.4, "slanting edge of the rear block, at the top"),
        apron_x1=rel(188, "slanting edge of the rear block, at the top"),
        apron_z=rel(1.5, "lower edge"),
    ),
    profile=dict(
        kind="solids",
        what="heights from the lowest level, 1.5 mm above the desk; flat underside at 5.0",
        c="drw",
        src="ELEV+TOP",
        tol=0.4,
        solids=[
            dict(
                inset=[[6.2, PAN], [3.0, 5.9], [1.3, 7.4], [0.55, 9.6], [0.4, 10.8], [0, sh - 1.4], [0.25, sh - 0.5], [1.0, sh]],
                w=549,
                d=float(D),
                r=6.6,
            ),
            dict(box=[543.7, 314.0 - (0.5 if II else 0), 30], r=3.4, at=[0, 0, sh - 2.0], cut=True),
            dict(box=[541, 311, sh - PAN - 4.4], r=4, at=[0, 0, PAN + 2.4], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#141517",
    finish="satin black, fine leather-like texture",
    detail=[
        "Lower edges are rounded with 6 mm; the wall runs on without a visible seam.",
        "The rear shows two slanting hair lines on each side where the socket block begins.",
        "A 2.66 mm rim runs round the top; its corner radius inside is about 3.4.",
        "Maker lettering in white in the middle of the front, large on both end walls and on the rear of both display housings: leave blank.",
    ]
    + (["Slanting grey stripes run beside the maker lettering on both end walls."] if II else []),
    refs=[
        ("TOP", "outline and rim"),
        ("ELEV", "front elevation"),
        ("RELEV", "rear elevation"),
        ("LFL", "front left corner close up"),
        ("LREAR2", "rear left corner close up"),
        ("SIDEL", "left end"),
    ],
    build=[
        "Rounded box from the inset profile.",
        "Sink the pocket for the three top plates 2 mm.",
        "Hollow it; leave 2.4 mm at the bottom.",
    ],
    unknown=["wall thickness and ribs inside"],
)


def deck_plate(id, name, w, x0, x1, colour, fin, refs):
    P.part(
        id,
        name,
        "plate",
        dict(w=w, d=drw(313.6 if not II else 313.1, "TOP", "plate outline"), h=est(2.0, "usual wall of a moulded top", 0.7)),
        dims=dict(
            corner_r=drw(2.2, "TOP", "plate corners"), gap_w=drw(0.9, "TOP", "two lines between the plates", 0.2), x0=x0, x1=x1
        ),
        look=dict(type="plate"),
        material="ABS (est)",
        colour=colour,
        finish=fin,
        detail=["Fine grooves split the top into deck, mixer, deck."],
        refs=refs,
        build=["Flat plate.", "One opening for every control, see assembly.json."],
        unknown=["true thickness"],
    )


deck_plate(
    "top_left",
    "Top, left deck",
    drw(195.0, "TOP", "plate outline"),
    drw(2.7, "TOP"),
    drw(197.7, "TOP"),
    "#161719",
    "satin black, fine leather-like texture, white and red print",
    [("TOP", "outline and openings"), ("ORTHO", "left deck"), (KEYS, "texture of the top")],
)
deck_plate(
    "top_mixer",
    "Top, mixer",
    drw(151.7, "TOP", "plate outline"),
    drw(198.7, "TOP"),
    drw(350.4, "TOP"),
    "#070708",
    "mirror gloss black, white and red print",
    [("TOP", "outline and openings"), ("ORTHO", "mixer"), (MIXP, "gloss surface with reflections of the caps")],
)
deck_plate(
    "top_right",
    "Top, right deck",
    drw(195.0, "TOP", "plate outline, mirror of the left"),
    drw(351.3, "TOP"),
    drw(546.3, "TOP"),
    "#161719",
    "satin black, fine leather-like texture, white and red print",
    [("TOP", "outline and openings"), ("ORTHO", "right deck"), ("DET1", "right deck at an angle")],
)
BL = [
    [-80.8, 5.05],
    [-79.6, 4.6],
    [-78.4, 3.1],
    [-76.4, 1.1],
    [-74.2, 0.15],
    [-72.5, 0],
    [74.2, 0],
    [76.2, 0.3],
    [78.4, 1.7],
    [80.0, 4.0],
    [80.9, 5.05],
]
P.part(
    "end_block",
    "Block under each deck",
    "panel",
    dict(
        w=ele(161.7, "x 18.6 to 180.3 in the front elevation", 0.5),
        d=est(300, "it is flush with the rear wall; where it ends toward the front is not on any picture", 25),
        h=ele(5.05, "from the lowest level to the flat underside"),
    ),
    dims=dict(flat_w=ele(147, "flat face", 1), lean_edge=rel(8, "the ends rise in an S-curve", 1)),
    profile=dict(
        kind="solids",
        what="heights from the lowest level, 1.5 mm above the desk",
        c="drw",
        src="ELEV",
        tol=0.4,
        solids=[dict(pts=BL, d=300)],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#101112",
    finish="matt black",
    refs=[("ELEV", "outline from the front"), ("RELEV", "outline from the rear"), ("SIDEL", "block below the end wall")],
    build=["Pull the outline from the front along the depth."],
    unknown=["length", "screws and vents of the underside"],
)
AP = [[-88.5, 28.5], [-80.6, 4.6], [-78.4, 1.6], [-75.0, 0], [75.0, 0], [78.4, 1.6], [80.6, 4.6], [88.5, 28.5]]
P.part(
    "rear_apron",
    "Rear socket field, runs flat down to the block",
    "panel",
    dict(w=rel(177.0, "x 361 to 538 at its top", 0.6), d=est(8.0, "only its face is seen", 3), h=rel(28.5, "z 1.5 to 30")),
    dims=dict(w_low=rel(150.0, "flat lower edge", 1), side_lean_deg=rel(18.3, "slanting edges", 1)),
    profile=dict(
        kind="solids",
        what="heights from the lowest level, 1.5 mm above the desk",
        c="drw",
        src="RELEV",
        tol=0.4,
        solids=[dict(pts=AP, d=8.0)],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#141517",
    finish="satin black like the wall",
    detail=[
        "Level with the rear wall; only a fine slanting line shows its two sides, below the rounded edge of the case it stands free."
    ],
    refs=[("RELEV", "outline"), ("LREAR", "slanting edge close up"), ("REAR", "both fields")],
    build=["Pull the outline 8 mm deep, its face level with the rear wall."],
    unknown=["depth"],
)
P.part(
    "foot",
    "Rubber pad",
    "foot",
    dict(w=ele(39.0, "x 25.0 to 64.0", 0.3), d=est(12.0, "not on any picture found", 4), h=FOOT),
    dims=dict(corner_r=est(2.0, "usual", 1)),
    profile=dict(
        kind="solids",
        what="flat pad, heights from the desk",
        c="drw",
        src="ELEV",
        tol=0.4,
        solids=[dict(inset=[[0.4, 0], [0, 0.4], [0, 1.5]], w=39.0, d=12.0, r=2.0)],
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    refs=[("ELEV", "pad under the front"), ("RELEV", "pad under the rear")],
    build=["Flat rounded pad stuck under the blocks."],
    unknown=["depth, place from front to rear"],
)
P.place("upper_shell", "case", XC, YC, ZB)
for i, x in (("left", 99.45), ("right", 449.55)):
    P.place("end_block", f"end_block_{i}", x, 151.0, ZB, parent="case")
for i, x in (("top_left", 100.2), ("top_mixer", 274.5), ("top_right", 448.8)):
    P.place(i, i, drw(x, "TOP", "plate outline"), drw(YC, "TOP", "plate outline"), float(H) - 2.0, parent="case")
for i, x in (("left", 99.5), ("right", 449.5)):
    P.place("rear_apron", f"rear_apron_{i}", rel(x, "middle of its edges"), 3.98, ZB, parent="case")
for i, (x, y) in enumerate(FX_):
    P.place(
        "foot",
        f"foot_{i + 1}",
        ele(x, "middle of the pad"),
        est(y, "near the end of the block", 15),
        0,
        parent=f'end_block_{"left" if x < 200 else "right"}',
    )

# ---- display housings: a face that leans 11 degrees ----------------------------------------------------------------------
LEAN = 10.97
tn, cs, sn = math.tan(math.radians(LEAN)), math.cos(math.radians(LEAN)), math.sin(math.radians(LEAN))
OX = 349.4
zp = lambda y: 48.3 - tn * (y - 12.5)  # the glass, above the desk
lean = drw(
    LEAN, "ELEV", "the four small keys: 58.8 mm apart in plan, 11.39 mm in height; their round tops are drawn 6.9 x 1.3", 0.2
)
for n, o in (("display_left", 0.0), ("display_right", OX)):
    P.plane(
        n,
        (17.4 + o, 14.3, zp(14.3)),
        lean,
        (165.2, round((99.4 - 14.3) / cs, 2)),
        "ELEV+TOP",
        f'glass of the {n.replace("_", " ")}',
        tol=0.3,
    )
yf = 52.1
hz = lambda y: zp(y) + 0.1 - float(H)
sidep = [[4.6 - yf, 0], [99.6 - yf, 0], [12.5 - yf, hz(12.5)], [11.4 - yf, hz(12.5) - 0.35]]
tb = 20.0
len_ = 88.2 / cs + 12
yc = 11.4 + len_ / 2 * cs
zc = hz(11.4) - len_ / 2 * sn
P.part(
    "display_housing",
    "Raised display housing",
    "bezel",
    dict(w=S(99.8, 52.1, 178.8, h=95.0).w, d=drw(95.0, "TOP", "y 4.6 to 99.6"), h=ele(17.0, "rear edge above the top face")),
    dims=dict(
        lean_deg=lean,
        base_w_rear=drw(178.8, "TOP", "x 10.4 to 189.2"),
        base_w_front=drw(170.3, "TOP", "x 14.7 to 185.0"),
        top_w=drw(169.9, "TOP", "x 15.0 to 184.9"),
        top_rear_y=drw(11.4, "TOP", "rear edge of the leaning face"),
        corner_r=drw(4.0, "TOP", "corners", 0.4),
        side_lean_deg=drw(15.1, "ELEV", "end walls: 4.6 mm in over 17 mm height", 0.7),
        rear_lean_deg=drw(21.8, "TOP+ELEV", "rear wall: 6.8 mm in over 17 mm", 1),
        glass_recess=est(0.1, "glass looks flush", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="heights from the top face of the case; the leaning face meets the top face at its front edge",
        c="drw",
        src="ELEV+TOP",
        tol=0.4,
        solids=[
            dict(
                inset=[[0, 0], [0.27 * tb - 0.5, tb - 0.7], [0.27 * tb, tb - 0.2], [0.27 * tb + 0.4, tb]],
                w=169.9 + 0.54 * tb,
                d=len_ + 0.54 * tb,
                r=4 + 0.27 * tb,
                at=[0, yc - yf - tb * sn, zc - tb * cs],
                axis=[0, sn, cs],
                within=dict(side=sidep, w=220),
            ),
            dict(
                box=[165.8, 92, 3],
                r=1.4,
                at=[0, (14.0 + 99.9) / 2 - yf + 0.5, hz(56.95) - 0.09 - 1.05],
                axis=[0, sn, cs],
                cut=True,
            ),
        ],
    ),
    look=dict(type="bezel"),
    material="ABS (est)",
    colour="#121315",
    finish="satin black, smooth; rear wall gloss",
    detail=[
        "The rear wall leans in and carries the maker lettering in white: leave blank.",
        "End walls lean in by 15 degrees; the housing runs out to nothing at its front edge.",
        "The black window lies flush in the leaning face and ends 1.8 mm in front of the housing.",
    ],
    refs=[
        ("ELEV", "outline from the front"),
        ("TOP", "outline from above"),
        ("RELEV", "outline from the rear"),
        ("SIDEL", "slope seen from the left end"),
        ("LREAR", "rear wall close up"),
        ("DET1", "front edge and end wall"),
    ],
    build=["Truncated pyramid whose top leans 10.97 degrees.", "Trim it with the outline seen from the end.", "Sink the window."],
    unknown=["how it is fixed: it looks like one moulding with the case"],
)
P.part(
    "display_glass",
    "Black display window",
    "lens",
    dict(
        w=S(99.81, 56.67, 165.2, h=85.8).w,
        d=drw(round(85.1 / cs, 1), "TOP", "y 14.3 to 99.4 in plan, measured down the face"),
        h=est(1.0, "usual window", 0.5),
    ),
    dims=dict(corner_r=drw(1.0, "TOP", "corners"), active_w=S(99.37, 57.69, 95.1, 3).w, active_d=S(99.37, 57.69, 95.1, 3).h),
    look=dict(type="lens", style="gloss"),
    material="acrylic or glass, black print behind (est)",
    colour="#060607",
    finish="mirror gloss, clear over the display",
    refs=[("TOP", "outline"), ("DET1", "gloss window at an angle"), ("ORTHO", "window from above")],
    build=["Flat sheet with 1 mm corners, flush in the leaning face.", "Black print behind it leaves the display open."],
    unknown=["thickness"],
)
P.part(
    "screen",
    "Display, 4.3 inch colour",
    "display",
    dict(
        w=S(99.37, 57.69, 95.1, 3).w,
        d=drw(round(54.0 / cs, 1), "TOP", "54.0 in plan, measured down the face"),
        h=est(0.05, "drawn as a lit sheet on the glass", 0.05),
    ),
    dims=dict(diagonal=pub(109.2, "LCDSHOP", "4.3 inch"), below_glass=est(1.0, "behind the window", 0.6)),
    look=dict(type="display", style="lcd"),
    material="LCD with LED back light",
    colour="#10233a" if II else "#26343c",
    finish="gloss",
    light=dict(colour="full colour"),
    refs=[("TOP", "window"), ("LCDSHOP", "the spare display"), ("ORTHO", "lit display")],
    build=[
        "Emissive rectangle under the window.",
        "Show a neutral drawing of a waveform and a track line, never the maker's screen.",
    ],
    unknown=["pixel count: 480 x 272 is usual for this panel"],
    maker_part="TFTVT043ALN05T0FT4",
)
for s, o in (("left", 0.0), ("right", OX)):
    P.place("display_housing", f"display_housing_{s}", drw(99.8 + o, "TOP", "middle"), yf, float(H), parent="case")
    P.place(
        "display_glass", f"display_glass_{s}", 99.8 + o, (14.3 + 99.4) / 2, -1.0, on=f"display_{s}", parent=f"display_housing_{s}"
    )

# ---- control pieces ------------------------------------------------------------------------------------------------------
RED, WHITE, GREEN = "#e0262b", "#ececed", "#22c65b"
METAL = "#c4c6c9"
flutes = lambda n, r, z0, z1, w, a0=0.0: [
    dict(
        cyl=[w, z1 - z0],
        at=[r * math.sin(2 * math.pi * (i + 0.5) / n + a0), r * math.cos(2 * math.pi * (i + 0.5) / n + a0), z0],
        cut=True,
    )
    for i in range(n)
]


def knob(id, name, hole, KZ, dims, n, fw, plate, pointer, src="ELEV", refs=(), **k):
    """KZ: turned outline, [radius, height]; plate: diameter of the spun metal top"""
    h = KZ[-1][1]
    b = KZ[k.pop("body", 2) :]
    r0 = b[0][0]
    line = (
        [
            dict(box=[1.2, b[-1][0] + 0.3, 0.3], at=[0, -(b[-1][0] + 0.3) / 2 - 0.1, h - 0.02], colour=WHITE),
            dict(box=[1.2, 0.5, h - b[0][1] - 0.3], at=[0, -(r0 + b[-2][0]) / 2 - 0.02, b[0][1]], colour=WHITE),
        ]
        if pointer
        else []
    )
    P.part(
        id,
        name,
        k.pop("kind", "knob"),
        dict(dia=dims.pop("dia"), skirt_dia=dims.pop("skirt_dia"), h=dims.pop("h")),
        look=dict(
            type=k.pop("ltype", "knob"),
            style="fluted" + ("" if pointer else " no_pointer"),
            cap_color=METAL,
            body_color="#0c0c0d",
            ribs=n,
        ),
        dims=dict(
            opening_dia=hole,
            flute_count=drw(n, "TOP", "flutes counted by their angle"),
            metal_top_dia=drw(plate, "TOP", "inner circle of the top"),
            **dims,
            **(
                dict(
                    pointer_w=drw(1.2, "TOP", "white line"),
                    pointer_len=drw(round(r0 + 0.6, 1), "TOP", "from the middle over the edge"),
                )
                if pointer
                else {}
            ),
        ),
        profile=dict(
            kind="solids",
            what=f"turned outline, {n} flutes cut in the side",
            base="top face",
            c="drw",
            src=src,
            tol=0.3,
            solids=[dict(rz=KZ)]
            + flutes(n, r0 + 0.15, b[0][1] + 0.3, h - 1.0, fw)
            + [dict(cyl=[plate, 0.12], at=[0, 0, h - 0.05], colour=METAL, metal=True)]
            + line,
        ),
        material="plastic, metal disc on top",
        colour="#0f0f10",
        finish="gloss black fluted side; top disc of spun metal, silver"
        + (", white pointer over the top and down the side" if pointer else ""),
        refs=list(refs),
        build=["Revolve the outline.", f"Cut {n} flutes.", "Lay a thin spun metal disc on the top."]
        + (["White pointer from the middle over the edge and down the side."] if pointer else []),
        **k,
    )


KK = [[6.8, 0], [6.8, 2.1], [5.85, 4.4], [5.45, 17.3], [4.9, 17.8]]
kdim = lambda: dict(
    dia=ele(11.7, "fluted body at its lower end"),
    skirt_dia=ele(13.6, "straight foot"),
    h=ele(17.8, "top 49.2 above the desk"),
    foot_h=ele(2.1, "straight foot up to 33.5 above the desk"),
    cone_top=ele(4.4, "cone ends 35.8 above the desk"),
    body_dia_top=ele(10.9, "below the edge"),
    top_flat_dia=drw(9.7, "TOP", "inside the edge"),
)
KREF = [("ELEV", "side outline of the FX knobs"), ("TOP", "plan"), ("DET2", "knobs from the side")] + ([(FXK, "knob close up")])
knob(
    "knob",
    "Rotary knob (GAIN, TREBLE, MID, BASS, MASTER, BOOTH, MIC)",
    S(255.52, 66.8, 15.0).w,
    KK,
    kdim(),
    13,
    1.3,
    7.4,
    True,
    refs=KREF + [("EQSHOP", "the spare knob")],
    detail=[
        "Straight foot 13.6 mm wide, a short cone, then a nearly straight fluted body.",
        "It stands in a 15.0 mm round opening.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "TOP", "end marks at 210 and 150 degrees", 5)),
)
knob(
    "fx_knob",
    "FX knob",
    S(58.38, 115.8, 15.0).w,
    KK,
    kdim(),
    13,
    1.3,
    7.4,
    True,
    refs=KREF + [("FXSHOP", "the spare knob")],
    detail=["The same outline as the mixer knobs."],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "TOP", "end marks at 210 and 150 degrees", 5)),
)
knob(
    "beat_knob",
    "BEAT knob, endless, no line",
    S(181.17, 115.8, 13.7).w,
    [[6.0, 0], [6.0, 3.8], [5.05, 6.1], [4.65, 17.5], [4.1, 18.0]],
    dict(
        dia=ele(10.1, "fluted body at its lower end"),
        skirt_dia=ele(12.0, "straight foot"),
        h=ele(18.0, "top 49.4 above the desk"),
        foot_h=ele(3.8, "straight foot up to 35.2 above the desk"),
        body_dia_top=ele(9.3, "below the edge"),
    ),
    13,
    1.1,
    6.4,
    False,
    kind="encoder",
    ltype="encoder",
    refs=[
        ("ELEV", "side outline"),
        ("TOP", "plan"),
        ("DET1", "BEAT knob close up"),
        ("FXSHOP", "the spare knob, listed for FX and BEAT"),
    ],
    detail=["A little slimmer than the FX knobs, with a higher foot."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
)
FH = d2(16.5, "four knobs with the solved camera, 16.6 to 16.9; the small knobs beside them read 0.4 too tall", 0.5)
knob(
    "filter_knob",
    "FILTER knob",
    S(217.6, 169.7, 19.7).w,
    [[9.15, 0], [9.1, 3.4], [8.75, float(FH) - 0.9], [8.2, float(FH) - 0.1], [7.4, float(FH)]],
    dict(
        dia=drw(17.6, "TOP", "fluted body"),
        skirt_dia=d2(18.3, "at the panel, against the opening of 19.7", 0.4),
        h=FH,
        top_edge_dia=drw(16.4, "TOP", "inside the round edge"),
        top_flat_dia=drw(14.8, "TOP", "inside the edge"),
    ),
    11,
    2.2,
    13.0,
    True,
    src="TOP+DET2",
    refs=[("TOP", "plan with 11 flutes"), ("DET2", "four FILTER knobs from the side"), ("FILTSHOP", "the spare knob, 18 mm")],
    detail=[
        "One plain slightly tapered body without a foot or cone; the flutes are deepest at the top and fade out toward the panel.",
        "The pointer is a raised white ridge from the middle to the edge.",
    ],
    body=1,
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "TOP", "end marks", 5)),
)
SELH = 11.0
P.part(
    "sel_knob",
    "SEL knob on the display housing, turn and press",
    "encoder",
    dict(
        dia=drw(16.8, "TOP", "fluted body, outer edge"),
        skirt_dia=drw(17.2, "TOP", "lower edge"),
        h=drw(SELH, "ELEV+TOP", "middle of its top 50.55 above the desk at y 58.8, square to the leaning face", 0.3),
    ),
    look=dict(type="encoder", style="large", cap_color=METAL, ribs=16),
    dims=dict(
        dark_ring_dia=drw(17.6, "TOP", "dark ring round it", 0.4),
        flute_count=photo(16, "SCR" if not II else "ORTHO", "flutes counted", 1),
        top_dia=drw(13.0, "TOP", "edge of the top"),
        metal_top_dia=drw(11.1, "TOP", "inner circle"),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="ELEV+TOP",
        tol=0.3,
        solids=[dict(rz=[[8.6, 0], [8.6, 0.8], [8.3, 1.2], [7.6, SELH - 1.0], [6.5, SELH]])]
        + flutes(16, 8.35, 1.6, SELH - 1.4, 1.2)
        + [dict(cyl=[11.1, 0.12], at=[0, 0, SELH - 0.05], colour=METAL, metal=True)],
    ),
    material="plastic, metal disc on top",
    colour="#0f0f10",
    finish="gloss black side; top disc of spun metal",
    detail=["It leans with the display.", "No pointer."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[
        ("ELEV", "side outline"),
        ("TOP", "plan"),
        ("DET2", "knob beside the display"),
        ("SCR" if not II else "ORTHO", "from above"),
    ],
    build=["Revolve the outline.", "Cut 16 flutes.", "Spun metal disc on top."],
    unknown=["detents per turn"],
)

OFF = "Off, the rim is milky grey, the letters dark grey."


def key(
    id,
    name,
    hole,
    body,
    top,
    h,
    glow,
    lit,
    refs,
    body_c="#c9b9bb",
    kind="button",
    style="framed",
    look=None,
    metal=False,
    plainkey=False,
    r=1.1,
    **k,
):
    """hole, body, top: drawn outlines from the opening to the printed or plain face"""
    bw, bd, tw, td = float(body.w), float(body.h), float(top.w), float(top.h)
    P.part(
        id,
        name,
        kind,
        dict(w=body.w, d=body.h, h=h, corner_r=drw(r, "TOP", "corner of the key")),
        dims=dict(
            opening_w=hole.w,
            opening_d=hole.h,
            opening_corner_r=drw(1.4, "TOP", "corner of the opening"),
            top_w=top.w,
            top_d=top.h,
            edge_bevel=drw(round((bw - tw) / 2, 2), "TOP", "edge to the top field"),
            travel=est(0.4, "tact switch under the key", 0.3),
        ),
        look=dict(dict(type="button", style=style, hole=dict(w=plain(hole.w), d=plain(hole.h)), light=lit), **(look or {})),
        colour=body_c,
        material=(
            "plastic with a metal-look coat"
            if metal
            else "black plastic" if plainkey else "translucent milky plastic with a black printed top"
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="ELEV+TOP",
            tol=0.3,
            solids=[
                dict(
                    inset=[
                        [0, -1.5],
                        [0, float(h) - 0.7],
                        [0.3, float(h) - 0.2],
                        [0.8, float(h) - (0 if metal or plainkey else 0.07)],
                    ],
                    w=bw,
                    d=bd,
                    r=r,
                    colour=body_c,
                    glow=0 if metal or plainkey else 0.25,
                    metal=metal,
                )
            ]
            + ([] if metal or plainkey else [dict(box=[tw, td, 0.06], r=0.3, at=[0, 0, float(h) - 0.08], colour="#101012")]),
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        light=(
            None
            if plainkey
            else dict(colour=lit, where="the letters only" if metal else "edge band and lettering; the black top stays dark")
        ),
        refs=refs,
        build=["Rounded block with a bevelled edge."]
        + ([] if plainkey else ["Letters glow." if metal else "Black printed field on top, translucent rim round it."]),
        **k,
    )


sh_ = lambda x, y, w, h, s="TOP", n="drawn outline": Shape(
    dict(x=x, y=y, w=w, h=h, x0=x - w / 2, x1=x + w / 2, y0=y - h / 2, y1=y + h / 2, id="outline"), s, "drw", 0.3, n
)
key(
    "key_fx",
    "Framed key (FX 1-3, BEAT)",
    S(41.36, 115.8, 12.9, h=8.9),
    sh_(41.36, 115.8, 11.9, 7.9, "SIS"),
    S(41.36, 115.8, 10.2, h=6.2),
    ele(1.5, "mean of the keys behind the pads", 0.3),
    RED,
    RED,
    [("TOP", "plan"), (FXK, "FX key close up"), ("DET2", "BEAT key at an angle"), ("FX1SHOP", "the spare key")],
    detail=[OFF],
)
key(
    "key_mode",
    "Framed key (CUES, AUTO, LOOP, SAMPLER, SLICER)",
    S(89.28, 260.3, 17.9, h=8.7),
    sh_(89.28, 260.3, 17.3, 8.2),
    S(89.28, 260.3, 15.6, h=6.6),
    ele(1.7, "above the top face", 0.3),
    RED,
    RED,
    [("TOP", "plan"), (KEYS, "five keys close up"), ("N1" if not II else "SHOPK6", "keys at an angle")],
    detail=[OFF, "They stand in a row in the same sunk field as the pads."],
)
key(
    "pad",
    "Performance pad",
    S(97.35, 279.0, 22.6, h=15.7),
    sh_(97.35, 279.0, 22.0, 15.1),
    S(97.35, 279.0, 20.4, h=13.4),
    ele(2.35, "top 33.75 above the desk"),
    "#3b62ff",
    "#3b62ff",
    [("TOP", "plan"), ("ELEV", "height"), (KEYS, "eight pads close up"), ("PADS" if II else "N1", "rim lit")],
    body_c="#cfcfd6",
    kind="pad",
    look=dict(type="performance_pad", style="framed pad_rgb"),
    r=1.2,
    detail=["The rim lights in any colour (RGB); the black top stays dark.", "Off, the rim is milky white."],
)
key(
    "key_sync",
    "SYNC key, silver",
    S(183.66, 260.3, 20.6, h=8.6),
    sh_(183.66, 260.3, 20.2, 8.2),
    sh_(183.66, 260.3, 18.8, 6.8),
    ele(1.9, "top 33.3 above the desk"),
    RED,
    RED,
    [("TOP", "plan"), ("N16" if not II else "SHOPK6", "silver keys close up"), ("KEYSHOP", "the spare set")],
    body_c="#c3c5c7",
    style="lit_text grey",
    look=dict(cap_color="#c3c5c7"),
    metal=True,
    finish="satin silver, clear edge",
)
key(
    "key_transport",
    "CUE and PLAY/PAUSE key, silver",
    S(183.66, 279.0, 20.6, h=14.6),
    sh_(183.66, 279.0, 20.2, 14.2),
    sh_(183.66, 279.0, 18.8, 12.8),
    ele(1.9, "top 33.3 above the desk"),
    RED,
    RED,
    [("TOP", "plan"), ("ELEV", "height"), ("N16" if not II else "SHOPK6", "silver keys close up"), ("KEYSHOP", "the spare set")],
    body_c="#c3c5c7",
    style="lit_text grey",
    look=dict(cap_color="#c3c5c7"),
    metal=True,
    finish="satin silver; CUE in red, play and pause in green",
    detail=["A clear edge band 0.7 mm wide runs round the silver top."],
)
key(
    "key_bend",
    "PITCH BEND key, black",
    S(35.7, 280.0, 12.9, h=8.9),
    sh_(35.7, 280.0, 11.9, 7.9, "SIS"),
    S(35.7, 280.0, 10.0, h=6.0),
    ele(1.2, "top 32.6 above the desk"),
    None,
    None,
    [("TOP", "plan"), ("N9" if not II else "DET3", "both keys close up"), ("ELEV", "height")],
    body_c="#121213",
    style="black",
    plainkey=True,
    finish="satin black, white sign",
)


def round_key(id, name, hole, dia, top, h, colour, lit, refs, z=None, **k):
    g = dict(colour=lit, where=k.pop("where", "rim and lettering")) if lit else None
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict({k.pop("hole_name", "opening_dia"): hole}, top_dia=top, **k.pop("dims", {})),
        look=dict(
            dict(type="button", style=k.pop("style", "round_icon"), hole_dia=plain(hole)),
            **({"light": lit} if lit else {}),
            **k.pop("look", {}),
        ),
        colour=colour,
        light=g,
        material=k.pop("material", "translucent milky plastic with a black printed top"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        refs=refs,
        profile=dict(
            kind="solids",
            c="drw",
            src="ELEV+TOP",
            tol=0.3,
            solids=z
            or [
                dict(
                    rz=[
                        [float(dia) / 2, -1.5],
                        [float(dia) / 2, float(h) - 0.6],
                        [float(dia) / 2 - 0.4, float(h) - 0.15],
                        [float(top) / 2, float(h) - 0.07],
                    ],
                    colour=colour,
                    glow=0.25 if lit else 0,
                ),
                dict(cyl=[float(top) - 0.1, 0.06], at=[0, 0, float(h) - 0.08], colour="#101012"),
            ],
        ),
        build=["Low cylinder with a soft edge in a round opening."],
        **k,
    )


q_ = (41.91, 143.6)
round_key(
    "key_round",
    "Round key (SLIP, BLEEP, SCRATCH, TOUCH FX, FILTER ROLL)",
    S(*q_, 13.2).w,
    S(*q_, 12.0).w,
    S(*q_, 10.3).w,
    ele(1.5, "top 32.9 above the desk", 0.3),
    "#d9a3a6",
    RED,
    [
        ("TOP", "plan"),
        ("ELEV", "height"),
        ("N15" if not II else "DET1", "key close up"),
        ("N11" if not II else "SHOPK4", "red rim and letters"),
    ],
    finish="black print, red letters",
    detail=[OFF, "TOUCH FX and FILTER ROLL carry a pointing hand; it lights yellow."],
)
q_ = (210.65, 48.4)
round_key(
    "key_ab",
    "FX assign key A or B",
    S(*q_, 9.1).w,
    S(*q_, 8.2).w,
    S(*q_, 6.4).w,
    photo(1.5, "DET2", "against the key width", 0.5),
    "#d9a3a6",
    RED,
    [("TOP", "plan"), ("DET2", "keys behind the knobs"), ("N3" if not II else "SHOPK5", "keys close up")],
    finish="black print, red letter",
)
q_ = (208.12, 193.5)
round_key(
    "key_pfl",
    "Headphone cue key",
    S(*q_, 9.0).w,
    drw(8.2, "TOP", "key edge"),
    S(*q_, 7.0).w,
    photo(1.5, "DET2", "against the key width", 0.5),
    "#d9a3a6",
    RED,
    [("TOP", "plan"), ("DET2", "key beside the FILTER knob"), ("ORTHO", "four keys")],
    finish="black print with a headphone sign",
)
black = lambda dia, top, h: [
    dict(rz=[[dia / 2, -1.5], [dia / 2, h - 0.6], [dia / 2 - 0.4, h - 0.15], [top / 2, h]], colour="#121213")
]
round_key(
    "key_param",
    "PARAMETER ADJUST key, black",
    S(17.95, 262.6, 9.3).w,
    drw(8.7, "TOP", "inside the drawn edge", 0.3),
    drw(7.0, "TOP", "flat top", 0.4),
    ele(1.2, "like PITCH BEND beside it", 0.4),
    "#121213",
    None,
    [("TOP", "plan"), ("N9" if not II else "DET3", "both keys close up")],
    z=black(8.7, 7.0, 1.2),
    look=dict(cap_color="#121213"),
    material="black plastic",
    finish="satin black, white triangle",
)
q_ = (181.17, 233.6)
round_key(
    "key_shift",
    "SHIFT key, silver, in a dish",
    S(*q_, 15.0).w,
    drw(14.4, "TOP", "inside the drawn edge", 0.4),
    drw(12.4, "TOP", "flat top", 0.5),
    ele(1.5, "level with the round keys", 0.4),
    "#c9cbcc",
    "#ffffff",
    [("TOP", "plan with the dish"), ("DET3" if II else "N17", "SHIFT key in its dish"), ("ORTHO", "lit white")],
    z=[dict(rz=[[7.2, -1.5], [7.2, 0.9], [6.8, 1.35], [6.2, 1.5]], colour="#c9cbcc", metal=True)],
    dims=dict(dish_dia=S(*q_, 25.7).w, dish_inner_dia=S(*q_, 24.2).w),
    look=dict(cap_color="#c9cbcc"),
    where="white, the whole key; letters red",
    material="plastic with a metal-look coat",
    finish="satin silver, red letters",
    unknown=["depth of the dish: it looks about 1 mm"],
)


def disp_key(id, name, hole, body, top, y):
    round_key(
        id,
        name,
        S(35.67, y, hole).w,
        S(35.67, y, body).w,
        S(35.67, y, top).w,
        drw(1.3, "ELEV+TOP", "round top of the key lies 1.3 above the glass, square to it", 0.2),
        "#17181a",
        None,
        [
            ("TOP", "plan"),
            ("ELEV", "height on the leaning face"),
            ("SCR" if not II else "ORTHO", "keys straight on"),
            ("N2" if not II else "DET1", "keys at an angle"),
        ],
        z=[dict(rz=[[body / 2, -0.6], [body / 2, 0.8], [body / 2 - 0.2, 1.1], [top / 2, 1.3], [0, 1.3]], colour="#1c1d1f")],
        look=dict(cap_color="#1c1d1f"),
        material="rubber or soft plastic (est)",
        finish="matt dark grey, no print on the key",
        hole_name="gap_dia",
    )


disp_key("key_disp", "Small key beside the display", 9.0, 8.0, 6.9, 40.95)
disp_key("key_disp_big", "Large key beside the display", 13.0, 11.7, 10.8, 56.6)

# jog wheel
RIM = [[57.95, 0.4], [57.95, 1.0], [52.2, 9.9], [51.3, 10.7], [49.1, 10.9], [48.85, 10.5], [0, 10.5]]
nJ, slope = 27, math.atan2(5.75, 8.9)


def groove(a):
    c_, s_ = math.cos(a), math.sin(a)
    ax = [-math.sin(slope) * c_, -math.sin(slope) * s_, math.cos(slope)]
    r0, z0 = 56.35, 3.4
    return [dict(cyl=[3.2, 14], at=[(r0 + 0.75) * c_, (r0 + 0.75) * s_, z0], axis=ax, cut=True)]


P.part(
    "jog_rim",
    "Jog wheel body with 27 grip grooves",
    "jog",
    dict(
        dia=S(110.9, 188.8, 115.9).w,
        top_dia=ele(104.4, "upper edge of the slope", 0.6),
        h=ele(10.9, "top edge 42.3 above the desk"),
        recess_dia=S(110.9, 188.8, 122.5).w,
        hub_dia=S(110.9, 188.8, 38.9, h=38.9).w,
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped metal",
        top_finish="metal",
        top_color="#0d0d0e" if II else "#a9abae",
        rim_color="#aeb0b8",
        hub_color="#8d8f92" if II else "#1a1a1b",
        scallops=27,
        scallop_len_mm=12.4,
    ),
    dims=dict(
        gap_dia=S(110.9, 188.8, 122.5).w,
        groove_count=photo(
            27,
            "ORTHO",
            "counted by the light round the edge on three straight pictures; the drawing shows 22 flat facets, no picture does",
            0,
        ),
        groove_w=photo(3.4, "ORTHO", "across the groove", 0.4),
        groove_depth=photo(0.9, "DET1", "against its width", 0.4),
        groove_low_z=photo(2.6, "DET1", "round lower end above the bottom edge of the slope", 0.7),
        first_groove_deg=photo(0.4, "ORTHO", "from +x toward the player; the wheel turns", 2),
        side_lean_deg=ele(33, "the side leans in", 1.5),
        plate_dia=S(110.9, 188.8, 97.6).w,
        gap_under_rim=est(0.4, "dark line under the rim", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="ELEV+TOP",
        tol=0.4,
        solids=[dict(rz=RIM)] + [g for i in range(nJ) for g in groove(math.radians(0.4 + 360 / nJ * i))],
    ),
    material="plastic, metallic silver paint",
    colour="#aeb0b8",
    finish="satin silver, fine sparkle; bright edges round each groove",
    detail=[
        "The side leans in by 33 degrees. 27 grooves with a round lower end run out through the top edge and make it look toothed from above.",
        "It turns in a round recess 122.5 mm wide.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="metal plate senses the hand"),
    refs=[
        (WHEEL, "whole wheel close up"),
        ("TOP", "plan: rings 117.4, 115.9, 97.6"),
        ("ELEV", "side outline"),
        ("ORTHO", "27 grooves from above"),
    ]
    + ([] if II else [("DET1", "round lower ends of the grooves")]),
    build=[
        "Revolve the outline.",
        "Cut 27 leaning grooves with a round bottom, about 0.9 mm deep.",
        "Lay the metal plate into the top.",
    ],
    unknown=["how deep it goes below the panel"],
)
SG = S(110.9, 188.8, 38.9, h=38.9).w
P.part(
    "jog_plate",
    "Jog plate, black, grooved like a record" if II else "Jog plate, brushed metal",
    "jog",
    dict(dia=S(110.9, 188.8, 97.6).w, h=est(0.5, "thin sheet; its edge shows as a fine step", 0.3)),
    dims=dict(
        sign_dia=SG,
        sign_hole_dia=S(110.9, 188.8, 7.1).w,
        **(dict(bright_edge_inner=S(110.6, 188.9, 90.3).w, bright_edge_outer=S(110.6, 188.9, 91.3).w) if II else {}),
    ),
    look=dict(type="jog_plate"),
    material="aluminium (looks like it)",
    colour="#101112" if II else "#b9babb",
    finish=(
        "black, spun hairlines in circles like a record, bright fan-shaped highlights, silver edge; silver maker sign in the middle (leave blank)"
        if II
        else "spun hairlines in circles, bright fan-shaped highlights; black maker sign in the middle (leave blank)"
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.3,
        solids=[dict(cyl=[97.6, 0.5])]
        + (
            [dict(rz=[[45.65, 0.45], [48.7, 0.45], [48.7, 0.56], [45.65, 0.56], [45.65, 0.45]], colour="#b9babb", metal=True)]
            if II
            else []
        ),
    ),
    refs=[
        (WHEEL, "plate at an angle"),
        ("ORTHO", "plate from above"),
        ("TOP", "plate and sign"),
        ("WHEELSHOP", "the spare plate"),
    ],
    build=["Flat disc, radial anisotropic finish.", "Leave the 38.9 mm sign blank."],
    unknown=["thickness"],
)
P.part(
    "jog_well",
    "Dark floor under the jog",
    "panel",
    dict(dia=est(122, "closes the opening of the jog", 1), h=est(1, "not visible", 0.5)),
    look=dict(type="plate"),
    material="not seen",
    colour="#050505",
    finish="dark",
    refs=[(WHEEL, "dark gap between wheel and panel"), ("TOP", "place")],
    build=["Only a dark disc below the wheel."],
)

# faders
CAPH, CZ0 = d2(17.2, "top edge and its mirror image in the gloss panel, solved camera, two caps", 0.5), d2(
    2.3, "lower edge and its mirror image in the gloss panel, solved camera", 0.5
)
cz, ch = float(CZ0), float(CAPH)
NAR = [[-4.55, cz], [-4.55, cz + 0.8], [-3.1, ch - 1.4], [-2.3, ch], [2.3, ch], [3.1, ch - 1.4], [4.55, cz + 0.8], [4.55, cz]]


def marks(top, w_, z0, r_=3.6):
    return [dict(box=[r_, 1.1, 0.16], at=[q * (w_ / 2 - r_ / 2), 0, top - 0.1], colour=WHITE) for q in (1, -1)] + [
        dict(box=[0.16, 1.1, top - z0 - 0.8], at=[q * w_ / 2, 0, z0 + 0.4], colour=WHITE) for q in (1, -1)
    ]


cap = lambda: dict(
    w=drw(20.0, "TOP", "cap outline, x 207.6 to 227.6"),
    d=drw(9.1, "TOP", "cap outline, y 216.7 to 225.8"),
    h=CAPH,
    color="#121213",
    finish="satin",
    shape="fin",
    line=True,
    line_color=WHITE,
)
P.part(
    "fader_cap",
    "Fader cap (channel faders and crossfader)",
    "fader_cap",
    dict(cap=cap()),
    look=dict(type="channel_fader"),
    dims=dict(
        top_d=drw(4.6, "TOP", "flat of the top", 0.5),
        line_w=d2(1.2, "groove with a white floor, against the cap width", 0.2),
        line_depth=d2(0.9, "groove, against its width", 0.3),
        line_on_top_len=drw(3.6, "TOP", "white line runs in from both ends", 0.2),
        clearance=CZ0,
    ),
    profile=dict(
        kind="solids",
        what="end outline pulled along the width",
        c="drw",
        src="TOP+DET2",
        tol=0.4,
        solids=[dict(side=NAR, w=19.9, round=0.5)]
        + [dict(box=[1.8, 1.3, 30], at=[q * 9.95, 0, 0], cut=True) for q in (1, -1)]
        + [dict(box=[7.2, 1.3, 1.8], at=[q * 9.95, 0, ch - 0.9], cut=True) for q in (1, -1)]
        + [
            dict(box=[18.24, 1.24, ch - cz - 0.83], at=[0, 0, cz + 0.02], colour=WHITE),
            dict(box=[1.2, 3.0, cz + 2.0], at=[0, 0, -2.0], colour="#b9babb", metal=True),
        ],
    ),
    material="plastic",
    colour="#121213",
    finish="satin black",
    detail=[
        "Tall wedge, 9 mm deep at the foot and about 5 at the top, with a soft top edge.",
        "A groove with a white floor starts 3.6 mm in on the top at each short end, runs over the edge and down to the foot.",
        "It stands 2.3 mm clear of the panel on a flat metal stem.",
    ],
    motion=dict(kind="slide", travel_mm=drw(44.8, "TOP", "scale of the channel faders, y 220.9 to 265.7")),
    refs=[("TOP", "plan"), ("DET2", "five caps from the side"), ("XF", "crossfader cap close up"), ("CAPSHOP", "the spare cap")],
    build=["Pull the end outline along 19.9 mm.", "Round all edges 0.4 mm.", "White line on both short ends."],
    unknown=[],
)
PCY = [
    [-8.55, 0.9],
    [-8.55, 2.9],
    [-8.0, 3.5],
    [-6.0, 4.4],
    [-4.7, 6.2],
    [-4.0, 8.6],
    [-3.3, 10.3],
    [-2.5, 10.8],
    [2.5, 10.8],
    [3.3, 10.3],
    [4.0, 8.6],
    [4.7, 6.2],
    [6.0, 4.4],
    [8.0, 3.5],
    [8.55, 2.9],
    [8.55, 0.9],
]
pcap = lambda: dict(
    w=ele(19.9, "x 9.4 to 29.4"),
    d=drw(17.2, "TOP", "cap outline, y 130.0 to 147.2"),
    h=ele(10.8, "top 42.2 above the desk"),
    color="#121213",
    finish="satin",
    shape="saddle",
    line=True,
    line_color=WHITE,
)
P.part(
    "pitch_cap",
    "Pitch slider cap",
    "fader_cap",
    dict(cap=pcap()),
    look=dict(type="pitch_fader"),
    dims=dict(
        crest_d=drw(6.3, "TOP", "crest between its two edges"),
        base_h=ele(2.5, "straight lower band, 32.3 to 34.8 above the desk"),
        clearance=ele(0.9, "gap to the panel"),
        line_w=drw(1.0, "TOP", "white line"),
        line_on_top_len=drw(3.6, "TOP", "line runs in from both ends"),
    ),
    profile=dict(
        kind="solids",
        what="end outline pulled along the width",
        c="drw",
        src="ELEV+TOP",
        tol=0.4,
        solids=[dict(side=PCY, w=19.9, round=0.3), dict(box=[1.2, 4.0, 3.4], at=[0, 0, -2.4], colour="#1b1b1c")]
        + marks(10.8, 19.9, 0.9),
    ),
    material="plastic",
    colour="#121213",
    finish="satin black, soft",
    detail=[
        "Broad foot, hollow flanks, narrow round crest: a saddle.",
        "A white line on the crest at both ends runs down to the panel.",
    ],
    motion=dict(kind="slide", travel_mm=drw(99.6, "TOP", "first to last mark")),
    refs=[
        ("PITCH", "cap close up"),
        ("ELEV", "outline from the front"),
        ("TOP", "plan"),
        ("PITCHSHOP", "the spare cap"),
        ("DET1" if II else "UDECK", "end outline"),
    ],
    build=["Pull the end outline along 19.9 mm.", "Round all edges 0.3 mm.", "White line on both ends."],
    unknown=["stem under the cap"],
)


# switches
def toggle(id, name, slot, along, ways, refs, h, step, lever_at, **k):
    w_, d_ = float(slot.w), float(slot.h)
    r_ = min(w_, d_) / 2
    P.part(
        id,
        name,
        "switch",
        dict(w=slot.w, d=slot.h, h=h),
        dims=dict(
            opening_w=slot.w,
            opening_d=slot.h,
            opening_corner_r=drw(round(r_, 2), "TOP", "round ends"),
            lever_dia=photo(5.1, "DET2", "against the slot, 12.4 long", 0.3),
            step=drw(step, "TOP", "from one place to the next"),
        ),
        look=dict(type="switch", style=f"{ways}-way lever"),
        profile=dict(
            kind="solids",
            c="photo",
            src="DET2+TOP",
            tol=0.5,
            solids=[
                dict(inset=[[0.05, -3.2], [0.05, -0.5], [0.6, -0.1]], w=w_, d=d_, r=r_ - 0.1, colour="#0b0b0c"),
                dict(inset=[[0, -4], [0, 1]], w=w_ - 1.9, d=d_ - 1.9, r=r_ - 1.0, cut=True),
                dict(inset=[[0, -4.2], [0, -3.0]], w=w_ - 1.8, d=d_ - 1.8, r=r_ - 1.0, colour="#050505"),
                dict(
                    rz=[[5.1 / 2, -3], [5.1 / 2, float(h) - 0.3], [5.1 / 2 - 0.3, float(h)]],
                    at=lever_at,
                    colour="#c9cbcd",
                    metal=True,
                ),
            ],
        ),
        material="metal lever (looks like it), black plastic slot",
        colour="#c9cbcd",
        finish="satin silver",
        motion=dict(kind="slide", axis=along, positions=ways),
        refs=refs,
        build=["Black sunk slot with round ends.", "Straight round lever 5.1 mm wide with fine turned rings."],
        **k,
    )


toggle(
    "switch_ab",
    "Crossfader assign switch, A / OFF / B",
    S(227.09, 193.5, 12.4, h=6.4),
    "x",
    3,
    [("TOP", "plan"), ("DET2", "levers close up")] + ([] if II else [(MIXP, "levers from the front")]),
    d2(5.0, "top of the lever with the solved camera", 0.4),
    3.6,
    [0, 0, 0],
)
toggle(
    "switch_mic",
    "Switch AUX / OFF / MIC",
    sh_(210.6, 19.0, 6.4, 12.4),
    "y",
    3,
    [("TOP", "plan"), ("DET2", "lever behind the knobs"), ("ORTHO", "from above")],
    d2(5.0, "top of the lever with the solved camera", 0.4),
    3.6,
    [0, 0, 0],
)
toggle(
    "switch_cf",
    "Switch with two places (CF START A, CF CONTOUR, CF START B)",
    S(274.5, 277.6, 8.6, h=6.1),
    "x",
    2,
    [("TOP", "plan"), ("DET2", "levers in front of the faders")] + ([] if II else [(MIXP, "levers from the front")]),
    d2(0.1, "level with the panel, solved camera", 0.5),
    2.5,
    [-1.25, 0, 0],
)
# lamps
P.part(
    "beat_lamps",
    "Beat lamps, eleven in a row",
    "lens",
    dict(
        w=drw(74.7, "TOP", "outer edges"),
        d=S(274.62, 36.4, 4.8, h=1.9).h,
        h=est(0.05, "printed windows, level with the gloss plate", 0.05),
    ),
    dims=dict(
        led_w=S(274.62, 36.4, 4.8, h=1.9).w, led_d=S(274.62, 36.4, 4.8, h=1.9).h, led_pitch=drw(6.99, "TOP", "mean of ten", 0.05)
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        solids=[
            dict(box=[4.8, 1.9, 0.06], at=[(i - 5) * 6.988, 0, 0], colour="#ffffff" if i == 5 else "#ff2430", glow=0.9)
            for i in range(11)
        ],
    ),
    look=dict(type="led_meter", style="flush windows"),
    light=dict(colour="white in the middle, red on both sides", count=11),
    material="windows in the gloss plate",
    colour="#ff2430",
    finish="gloss",
    refs=[("TOP", "eleven windows"), ("ORTHO", "row between the knobs"), ("N17" if not II else "SHOPK5", "row from the front")],
    build=["Eleven emissive windows level with the gloss plate."],
)
COL5 = ("#ff2430", "#f59a1c", "#2fe06a", "#2fe06a", "#2fe06a")


def meter(id, name, xs):
    P.part(
        id,
        name,
        "lens",
        dict(
            w=drw(round(max(xs) - min(xs) + 1.9, 2), "TOP", "outer edges"),
            d=drw(32.75, "TOP", "first to last lamp"),
            h=est(0.05, "printed windows, level with the gloss plate", 0.05),
        ),
        dims=dict(
            led_w=S(272.12, 62.9, 1.9, h=4.8).w,
            led_d=S(272.12, 62.9, 1.9, h=4.8).h,
            led_pitch=drw(6.99, "TOP", "mean of eight", 0.05),
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="TOP",
            tol=0.2,
            solids=[
                dict(box=[1.9, 4.8, 0.06], at=[x, -13.98 + 6.99 * i, 0], colour=c, glow=0.9)
                for x in xs
                for i, c in enumerate(COL5)
            ],
        ),
        look=dict(type="led_meter", style="flush windows"),
        light=dict(colour="red, amber, green, green, green from the rear", count=5 * len(xs)),
        material="windows in the gloss plate",
        colour="#2fe06a",
        finish="gloss",
        refs=[
            ("TOP", "five windows a row"),
            ("N3" if not II else "SHOPK5", "lamps close up"),
            ("ORTHO", "rows between the knobs"),
        ],
        build=["Emissive windows level with the gloss plate."],
    )


meter("meter_channel", "Channel level, five lamps", (0.0,))
meter("meter_master", "Master level, two rows of five lamps", (-2.5, 2.5))
P.part(
    "takeover_lamps",
    "Takeover lamps beside the pitch slider: two arrows and a bar",
    "lens",
    dict(
        w=S(35.37, 188.6, 5.6, h=2.6).w,
        d=drw(29.0, "TOP", "tip of the upper arrow to tip of the lower one", 0.5),
        h=est(0.05, "flush windows", 0.05),
    ),
    dims=dict(
        bar_w=S(35.37, 188.6, 5.6, h=2.6).w,
        bar_d=S(35.37, 188.6, 5.6, h=2.6).h,
        arrow_w=drw(6.0, "TOP", "arrow"),
        arrow_d=drw(5.2, "TOP", "arrow"),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.3,
        solids=[
            dict(box=[5.6, 2.6, 0.06], at=[0, 0, 0], colour="#e8eaf0", glow=0.6),
            dict(xy=[[-2.9, -9.1], [2.9, -9.1], [0, -14.2]], h=0.06, colour="#ff5a5a" if II else "#cfd2da", glow=0.4),
            dict(xy=[[-2.9, 8.3], [0, 13.4], [2.9, 8.3]], h=0.06, colour="#ff5a5a" if II else "#cfd2da", glow=0.4),
        ],
    ),
    look=dict(type="led", style="flush windows"),
    light=dict(colour="arrows red, bar white", count=3),
    material="windows",
    colour="#e8eaf0",
    finish="satin",
    refs=[("TOP", "plan"), ("PITCH", "lamps close up"), ("ORTHO", "lamps lit")],
    build=["Three emissive windows level with the top."],
)
# crossfader panel
P.part(
    "xf_panel",
    "Crossfader panel, can be taken out",
    "plate",
    dict(w=S(274.56, 296.4, 104.0, h=22.2).w, d=S(274.56, 296.4, 104.0, h=22.2).h, h=est(1.5, "sheet of the module", 0.5)),
    dims=dict(
        corner_r=drw(3.1, "TOP", "corners"),
        screw_x=[228.09, 242.06, 306.95, 320.92],
        screw_y=drw(296.78, "SIS", "four holes", 0.2),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.3,
        solids=[
            dict(inset=[[0, 0], [0, 1.4], [0.1, 1.5]], w=103.6, d=21.8, r=3.0),
            dict(box=[55.9, 3.4, 5], at=[0, 0.1, -1], cut=True),
        ],
    ),
    material="metal sheet, gloss black film (est)",
    colour="#08080a",
    finish="gloss black, white marks",
    detail=[
        "The whole crossfader with its panel lifts out after the two outer screws are taken out.",
        "Two outer screws have a hexagon socket, the two inner holes hold the slider.",
    ],
    refs=[("XF", "panel lifted out with its slider and board"), ("TOP", "outline"), ("DET2", "panel in place")],
    build=["Flat plate level with the mixer top, slit 55.9 x 3.4."],
    unknown=["thickness"],
)
P.part(
    "xf_screw",
    "Screw of the crossfader panel",
    "screw",
    dict(dia=drw(6.0, "SIS", "head", 0.2), h=est(0.6, "flat head, nearly level", 0.3)),
    dims=dict(sink_dia=drw(6.3, "SIS", "sunk ring"), socket_w=drw(2.0, "SIS", "hexagon socket", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="SIS",
        tol=0.3,
        solids=[
            dict(rz=[[3.0, 0], [3.0, 0.2], [2.3, 0.5], [0, 0.5]]),
            dict(
                xy=[[1.15 * math.cos(math.radians(60 * i)), 1.15 * math.sin(math.radians(60 * i))] for i in range(6)],
                h=2,
                at=[0, 0, 0.1],
                cut=True,
            ),
        ],
    ),
    material="steel",
    colour="#17171a",
    finish="black",
    refs=[("XF", "screw hole"), ("DET2", "screws in place")],
    build=["Low round head with a hexagon socket."],
)
# sockets
P.part(
    "rca",
    "RCA socket, gold",
    "socket",
    dict(dia=rel(8.3, "barrel"), protrude=drw(8.9, "TOP", "out of the rear wall", 0.4)),
    look=dict(type="socket", style="rca_white gold"),
    dims=dict(
        pitch=rel(14.93, "mean of three pairs"),
        flange_dia=rel(9.0, "ring at the wall"),
        insert_dia=rel(6.3, "coloured plastic"),
        pin_hole_dia=rel(4.0, "hole"),
    ),
    material="gold-plated barrel, plastic insert",
    colour="red R, white L",
    finish="gold",
    standard="rca-panel-jack",
    refs=[
        ("LREAR", "four sockets close up"),
        ("LREAR2", "INPUT sockets close up"),
        ("RELEV", "place and size"),
        ("REAR", "whole rear"),
    ],
    build=["Gold barrel, coloured insert, dark hole."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=rel(12.1, "metal frame", 0.5), hgt=rel(11.0, "metal frame", 0.5), recess=est(0.5, "nearly level with the wall", 0.4)),
    dims=dict(cutout_w=rel(13.3, "opening in the wall")),
    look=dict(type="socket", style="usb_b orange"),
    material="steel shell, orange plastic tongue",
    colour="#e8791c",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("LREAR2", "socket close up: orange tongue"), ("RELEV", "place")],
    build=["Shared USB-B socket with an orange tongue."],
)
P.part(
    "dc_jack",
    "DC socket",
    "socket",
    dict(w=rel(10.2, "black frame", 0.5), hgt=rel(11.0, "black frame", 0.6), recess=est(0.3, "nearly level", 0.3)),
    dims=dict(hole_dia=rel(6.3, "round hole"), pin_dia=rel(2.2, "pin", 0.4)),
    look=dict(type="socket", style="dc_barrel"),
    material="black plastic",
    colour="#0c0c0d",
    finish="satin",
    standard="dc-barrel-jack",
    refs=[("LREAR2", "socket close up"), ("RELEV", "place and size")],
    build=["Black square block, round hole with a pin."],
)
P.part(
    "jack_635",
    "6.35 mm jack",
    "socket",
    dict(dia=rel(10.0, "ring"), protrude=est(0.5, "ring in front of the wall", 0.3)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(bush_dia=rel(8.8, "metal ring"), hole_dia=rel(6.3, "hole")),
    material="nickel bush",
    colour="#cfc7ae",
    finish="bright metal cone",
    standard="jack-6.35-panel",
    refs=[("LFL", "headphone jack close up"), ("LREAR2", "MIC jack close up"), ("ELEV", "place and size")],
    build=["Metal cone 8.8 mm in a 10 mm ring, dark hole."],
)
P.part(
    "jack_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=ele(7.6, "ring"), protrude=est(0.3, "ring in front of the wall", 0.2)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(bush_dia=ele(6.6, "inner ring"), hole_dia=ele(3.6, "hole")),
    material="black plastic",
    colour="#0f0f10",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("LFL", "small jack close up"), ("ELEV", "place and size")],
    build=["Black ring, black bush, dark hole."],
)
P.part(
    "xlr",
    "XLR socket, male, 3 pins",
    "socket",
    dict(dia=rel(20.3, "opening"), recess=est(14, "usual depth; dark on every photo", 3)),
    look=dict(type="socket", style="xlr_m"),
    dims=dict(
        cup_dia=rel(16.0, "inner cup"),
        pin_dia=rel(2.4, "pins", 0.3),
        ear_screw_pitch=photo(28.5, "LREAR", "screws left and right, against the 20.3 mm opening", 1),
    ),
    material="black plastic, silver pins",
    colour="#0c0c0d",
    finish="satin black",
    standard="xlr-m-panel",
    refs=[("LREAR", "both sockets close up"), ("RELEV", "place, size and pins")],
    build=["Deep round cup with three pins."],
)
P.part(
    "xlr_screw",
    "Screw beside the XLR sockets",
    "screw",
    dict(dia=photo(5.0, "LREAR", "against the socket opening", 0.5), h=est(1.0, "pan head sunk in an ear", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(2.8, "LREAR", "cross recess", 0.4)),
    material="steel",
    colour="#141414",
    finish="black",
    refs=[("LREAR", "four screws"), ("REAR", "whole rear")],
    build=["Pan head with a cross recess."],
)
P.part(
    "power_key",
    "POWER key, silver",
    "button",
    dict(dia=rel(11.4, "key"), protrude=est(1.2, "it stands a little proud", 0.6)),
    look=dict(type="button", style="power metal"),
    dims=dict(ring_dia=rel(12.2, "opening"), sign_dia=rel(7.4, "power sign", 0.4)),
    profile=dict(
        kind="solids", c="drw", src="RELEV", tol=0.3, solids=[dict(rz=[[5.7, -1], [5.7, 0.9], [5.3, 1.2], [0, 1.2]], metal=True)]
    ),
    material="metal or metal-look plastic",
    colour="#c6c8ca",
    finish="satin silver, dark power sign",
    motion=dict(kind="press, latching", axis="y", travel_mm=est(1.5, "usual", 1)),
    refs=[("LREAR2", "key close up"), ("RELEV", "place and size")],
    build=["Low silver disc with a bevelled edge.", "Dark power sign."],
)
P.part(
    "cable_hook",
    "Cable hook with thumb screw",
    "other",
    dict(
        w=rel(9.0, "strap"),
        hgt=rel(12.5, "strap, z 7.0 to 18.8", 1),
        protrude=photo(8.5, "LREAR2", "against the thumb screw", 1.5),
    ),
    look=dict(type="hinge", style="strap"),
    dims=dict(screw_dia=rel(7.8, "knurled head", 0.4), knurl_count=est(40, "fine teeth in the drawing", 10)),
    profile=dict(
        kind="solids",
        c="photo",
        src="LREAR2+RELEV",
        tol=0.8,
        solids=[
            dict(box=[9.0, 11.8, 1.6], r=2.5, at=[0, 0, 0], colour="#111113"),
            dict(box=[7.6, 2.0, 6.5], r=0.6, at=[0, 5.2, 0], colour="#111113"),
            dict(cyl=[7.8, 4.0], bevel=0.4, at=[0, -1.2, 1.6], colour="#b7aa93", metal=True),
            dict(cyl=[4.4, 1.4], bevel=0.3, at=[0, -1.2, 5.6], colour="#b7aa93", metal=True),
        ],
    ),
    material="black plastic strap, nickel thumb screw",
    colour="#111113",
    finish="satin black, bright knurled screw",
    refs=[("LREAR2", "hook close up"), ("RELEV", "place"), ("SCREWSHOP", "the thumb screw on its own")],
    build=["Black strap that bends out at its lower end.", "Knurled screw on it."],
    maker_part="MT1101878",
)
P.part(
    "front_knob",
    "Knob on the front (CUE BLEND, HEADPHONE VOLUME)",
    "knob",
    dict(dia=ele(8.7, "face"), skirt_dia=ele(11.8, "widest part", 0.4), protrude=drw(10.7, "TOP", "out of the front wall")),
    look=dict(type="knob", style="ribbed", body_color="#0f0f10"),
    dims=dict(clearance_hole_dia=ele(14.1, "round opening in the wall"), notch_w=ele(1.0, "pointer")),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+ELEV",
        tol=0.4,
        solids=[dict(rz=[[5.0, -2], [5.0, 1.0], [5.3, 1.4], [5.1, 9.2], [4.35, 10.7]])]
        + flutes(28, 5.45, 1.6, 9.0, 0.5)
        + [dict(box=[1.0, 3.6, 0.3], at=[0, -2.4, 10.55], colour=WHITE)],
    ),
    material="plastic",
    colour="#101011",
    finish="satin black, finely ribbed side, smooth chamfer, white pointer",
    motion=dict(kind="rotate", axis="y", range_deg=ele(300, "end marks", 10)),
    refs=[
        ("LFR", "both knobs close up"),
        ("ELEV", "place and size"),
        ("TOP", "they stand 10.7 mm out"),
        ("MICSHOP", "the spare knob"),
    ],
    build=["Ribbed cylinder with a chamfer, pointer in the face."],
)
P.part(
    "split_switch",
    "SPLIT switch",
    "switch",
    dict(w=ele(7.4, "slot"), hgt=ele(10.0, "slot, z 16.9 to 26.9"), protrude=drw(4.8, "TOP", "lever out of the front wall", 0.5)),
    look=dict(type="switch", style="2-way lever"),
    dims=dict(lever_dia=ele(6.0, "lever"), step=ele(3.0, "way of the lever", 0.5)),
    profile=dict(
        kind="solids",
        c="drw",
        src="ELEV+TOP",
        tol=0.4,
        solids=[
            dict(box=[7.4, 10.0, 0.06], r=3.7, at=[0, 0, 0], colour="#050505"),
            dict(rz=[[3.0, 0], [3.0, 4.4], [2.6, 4.8], [0, 4.8]], at=[0, -1.3, 0], colour="#c6c8ca", metal=True),
        ],
    ),
    material="metal lever, black slot",
    colour="#c6c8ca",
    finish="satin silver",
    motion=dict(kind="slide", axis="z", positions=2),
    refs=[("LFR", "lever close up"), ("ELEV", "slot and lever")],
    build=["Dark slot with round ends, silver round lever."],
)

# ---- placement: decks ----------------------------------------------------------------------------------------------------
zf = float(H)
DY = 0.3 if II else 0.0
MIR = lambda x: round(549 - x, 2)
if II:
    LL, RL = (("D.VIEW", "COLUMN"), ("RANGE", "KEYLOCK"), ("DECK", None), ("S.VIEW", "+KEY"), ("BEAT JUMP", "+BPM")), (
        ("L.PREP", "PREP"),
        ("FWD", "+ALBUM"),
        ("SEL.", "LOAD"),
        ("BACK", "+ARTIST"),
        ("PANEL", "+SONG"),
    )
else:
    LL, RL = (("DECK", None), ("RANGE", "KEYLOCK"), ("TAP", None), ("ADJUST", "SET"), ("SLIP", "CLEAR")), (
        ("LOAD", "PREP."),
        ("BACK", "FWD"),
        ("SEL.", None),
        ("PANEL", "AREA"),
        ("D.VIEW", "S.VIEW"),
    )
DK = dict(
    deck_left=dict(
        o=0.0,
        slip=19.36,
        fxk=(41.36, 82.33, 123.28, 164.19),
        fxn=(58.38, 99.35, 140.5),
        beat=181.17,
        jx=110.9,
        touch=181.17,
        tr=183.66,
        mode=(67.86, 89.28, 110.75, 132.31, 153.76),
        pads=(70.4, 97.38, 124.29, 151.26),
        par=(17.95, 35.61),
        pb=(18.04, 35.7),
        px=19.54,
        tk=35.37,
        bl=41.91,
    ),
    deck_right=dict(
        o=OX,
        slip=MIR(19.36),
        fxk=(366.96, 407.9, 448.9, 489.85),
        fxn=(383.82, 424.8, 466.0),
        beat=507.0,
        jx=MIR(110.9),
        touch=367.85,
        tr=365.34,
        mode=(395.2, 416.6, 438.1, 459.65, 481.1),
        pads=(397.8, 424.75, 451.7, 478.6),
        par=(MIR(35.61), MIR(17.95)),
        pb=(MIR(35.7), MIR(18.04)),
        px=MIR(19.54),
        tk=MIR(35.37),
        bl=MIR(41.91),
    ),
)
sid = lambda t: t.lower().replace("+", "").replace(".", "").replace(" ", "_")


def at(x, y, w, s):
    q = S(x, y, w, 1.2)
    if s == "deck_left" or q.src == "TOP":
        return q
    return photo(x, "ORTHO", "read on the straight-on picture; the drawing is cut off here", 0.4), drw(
        round(float(q.y), 2), "TOP", "the row of the left deck"
    )


for s, q in DK.items():
    n = 1 if s == "deck_left" else 2
    pn = s.replace("deck", "display")
    o = q["o"]
    L = n == 1
    P.put("screen", f"{s}.screen", (99.37 + o, 57.69 if not II else 55.17), s, "Display", on=pn, h_seat=-0.03, manual_ref="42")
    left = LL if L or not II else LL[:4] + (("QUANT", "+BPM"),)
    for side, xk, labs in (("l", 35.67, left), ("r", 162.95, RL)):
        for (a, b), y in zip(labs, (27.2, 40.93, 56.6, 72.3, 86.0)):
            if a == "SEL.":
                P.put(
                    "sel_knob",
                    f"{s}.sel",
                    (xk + o, 56.67),
                    s,
                    "Select and load" if II else "Select",
                    on=pn,
                    side_label=a + (" " + b if b else ""),
                    manual_ref="43",
                )
                continue
            big = y == 56.6
            P.put(
                "key_disp_big" if big else "key_disp",
                f"{s}.disp_{side}_{sid(a)}",
                (xk + o, S(xk, y, 13.0 if big else 9.0).y),
                s,
                a.title(),
                on=pn,
                side_label=a,
                sublabel=b,
            )
    P.put("key_round", f"{s}.slip", at(q["slip"], 115.8, 13.2, s), s, "Slip", cap_text="SLIP", manual_ref="35")
    for i in range(3):
        P.put(
            "key_fx",
            f"{s}.fx{i + 1}",
            at(q["fxk"][i], 115.8, 12.9, s),
            s,
            f"FX {i + 1}",
            cap_text=f"FX {i + 1}",
            sublabel="FX SELECT",
            manual_ref="48",
        )
        P.put("fx_knob", f"{s}.fx{i + 1}_knob", at(q["fxn"][i], 115.8, 15.0, s), s, f"FX {i + 1} amount", manual_ref="49")
    P.put("key_fx", f"{s}.beat", at(q["fxk"][3], 115.8, 12.9, s), s, "Beat", cap_text="BEAT", sublabel="MODE", manual_ref="50")
    P.put("beat_knob", f"{s}.beat_knob", at(q["beat"], 115.8, 13.7, s), s, "Beat multiplier", manual_ref="51")
    jc = (
        drw(q["jx"], "TOP", "circles 122.5, 117.4, 97.6" if L else "mirror of the left deck, whose rings are drawn whole", 0.3),
        S(110.9, 188.8, 122.5).y,
    )
    P.put("jog_rim", f"{s}.jog", jc, s, "Jog wheel", manual_ref="23")
    P.place("jog_plate", f"{s}.jog_plate", jc[0], jc[1], zf + 10.5, parent=f"{s}.jog")
    P.place("jog_well", f"{s}.jog_well", jc[0], jc[1], zf - 3.5)
    P.put(
        "key_round",
        f"{s}.bleep",
        at(q["bl"], 143.7, 13.2, s),
        s,
        "Bleep / reverse",
        cap_text="BLEEP",
        sublabel="REVERSE",
        manual_ref="24",
    )
    P.put("key_round", f"{s}.scratch", at(q["bl"], 233.6, 13.2, s), s, "Scratch mode", cap_text="SCRATCH", manual_ref="25")
    P.put(
        "key_round",
        f"{s}.touch_fx" if L else f"{s}.filter_roll",
        at(q["touch"], 143.7, 13.2, s),
        s,
        "Touch FX" if L else "Filter roll",
        cap_icon="pointing hand and the letter T" if L else "letters FX and a pointing hand",
        label="TOUCH FX" if L else "FILTER ROLL",
        sublabel="TOUCH ALL" if L else "FILTER FX",
        manual_ref="22",
    )
    P.put("key_shift", f"{s}.shift", at(q["touch"], 233.6, 25.7, s), s, "Shift", cap_text="SHIFT", manual_ref="21")
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        (
            drw(q["px"], "TOP", "middle of the slot" + ("" if L else ", mirror of the left deck")),
            drw(138.7 + DY / 2, "TOP", "cap as drawn"),
        ),
        s,
        "Pitch",
        type="pitch_fader",
        slot=dict(x=round(q["px"], 2), y0=136.9 + DY, y1=243.5 + DY, w=2.9),
        scale=dict(x0=round(q["px"] - 9.1, 2), x1=round(q["px"] + 9.1, 2), y0=138.7 + DY, y1=238.3 + DY, ticks=19, major_every=9),
        manual_ref="39",
    )
    P.put(
        "takeover_lamps",
        f"{s}.takeover",
        (drw(q["tk"], "TOP", "bar"), S(35.37, 188.7, 5.6).y),
        s,
        "Pitch takeover",
        type="led",
        manual_ref="38",
    )
    for i, t in enumerate(("CUES", "AUTO", "LOOP", "SAMPLER", "SLICER")):
        P.put(
            "key_mode",
            f"{s}.mode_{t.lower()}",
            at(q["mode"][i], 260.35, 17.9, s),
            s,
            t.title(),
            cap_text=t,
            sublabel=("CUE LOOPS", "ROLL", None, "VELOCITY", "SLICER LOOP")[i],
            manual_ref=str(28 + i),
        )
    for r_, y in enumerate((279.0, 300.8)):
        for i, x in enumerate(q["pads"]):
            P.put(
                "pad",
                f"{s}.pad{i + 1 + 4 * r_}",
                at(x, y, 22.6, s),
                s,
                f"Pad {i + 1 + 4 * r_}",
                photo_color=("#e0304a", "#28b8e8", "#d63a8a", "#2f7be0", "#35c06a", "#a050e0", "#3a8af0", "#e0b030")[
                    (i + 4 * r_) % 8
                ],
                manual_ref="26",
            )
    for i in (0, 1):
        P.put(
            "key_param",
            f'{s}.param_{("down", "up")[i]}',
            at(q["par"][i], 262.6, 9.3, s),
            s,
            f'Parameter {("down", "up")[i]}',
            cap_icon="◀▶"[i],
            group_label="PARAMETER ADJUST",
            manual_ref="27",
        )
        P.put(
            "key_bend",
            f'{s}.pitch_bend_{("minus", "plus")[i]}',
            at(q["pb"][i], 280.05, 12.9, s),
            s,
            f'Pitch bend {("down", "up")[i]}',
            cap_icon=("minus", "plus")[i],
            group_label="PITCH BEND",
            manual_ref="40",
        )
    P.put("key_sync", f"{s}.sync", at(q["tr"], 260.3, 20.6, s), s, "Sync", cap_text="SYNC", sublabel="SYNC OFF", manual_ref="20")
    P.put("key_transport", f"{s}.cue", at(q["tr"], 279.1, 20.6, s), s, "Cue", cap_text="CUE", manual_ref="19")
    P.put(
        "key_transport",
        f"{s}.play",
        at(q["tr"], 300.8, 20.6, s),
        s,
        "Play / pause",
        cap_icon="play triangle and two pause bars",
        light=GREEN,
        sublabel="STUTTER",
        manual_ref="18",
    )
# ---- placement: mixer ----------------------------------------------------------------------------------------------------
P.put(
    "switch_mic",
    "mixer.mic_select",
    (drw(210.6, "TOP", "slot"), drw(19.0, "TOP", "slot, y 12.8 to 25.2")),
    "mixer",
    "Aux / off / mic",
    manual_ref="17",
)
for x, i, t, r in (
    (230.58, "mic_tone", "MIC TONE", 19),
    (255.52, "mic_gain", "MIC/AUX GAIN", 18),
    (293.52, "booth", "BOOTH", 16),
    (318.48, "master", "MASTER", 15),
):
    P.put("knob", f"mixer.{i}", S(x, 18.9, 15.0), "mixer", t.capitalize(), sublabel=t, manual_ref=str(r))
for y, t in ((11.95, "A"), (25.94, "B")):
    P.put(
        "key_ab",
        f"mixer.mic_fx_{t.lower()}",
        S(338.45, y, 9.1),
        "mixer",
        f"FX {t} on the microphone",
        cap_text=t,
        manual_ref="50",
    )
P.put(
    "beat_lamps",
    "mixer.beatkeeper",
    S(274.62, 36.4, 4.8, h=1.9),
    "mixer",
    "Beat match lamps",
    leds=dict(
        count=11, pitch=6.99, x0=239.68, w=4.8, d=1.9, colors=["#ff2430"] * 5 + ["#ffffff"] + ["#ff2430"] * 5, shape="rect"
    ),
    type="led_meter",
    manual_ref="41",
)
CH = (
    (3, 217.61, 204.74, 210.65, 224.62, 208.12, 227.09),
    (1, 255.53, 242.67, 248.6, 262.58, 246.06, 265.03),
    (2, 293.48, 306.56, 286.54, 300.5, 283.99, 302.96),
    (4, 331.4, 344.5, 324.47, 338.45, 321.93, 340.89),
)
for c, x, mx, xa, xb, xp, xs in CH:
    P.put("key_ab", f"mixer.fx_a_{c}", S(xa, 48.4, 9.1), "mixer", f"FX A on channel {c}", cap_text="A", manual_ref="52")
    P.put("key_ab", f"mixer.fx_b_{c}", S(xb, 48.4, 9.1), "mixer", f"FX B on channel {c}", cap_text="B", manual_ref="52")
    for y, t, r in ((66.83, "GAIN", 4), (91.8, "TREBLE", 6), (116.86, "MID", 7), (141.7, "BASS", 8)):
        P.put(
            "knob", f"mixer.{t.lower()}_{c}", S(x, y, 15.0), "mixer", f"{t.title()}, channel {c}", sublabel=t, manual_ref=str(r)
        )
    P.put(
        "filter_knob", f"mixer.filter_{c}", S(x, 169.7, 19.7), "mixer", f"Filter, channel {c}", sublabel="FILTER", manual_ref="53"
    )
    P.put(
        "meter_channel",
        f"mixer.level_{c}",
        S(mx, 76.85, 1.9, h=4.8),
        "mixer",
        f"Level, channel {c}",
        leds=dict(count=5, pitch=6.99, y0=62.85, columns=[mx], w=1.9, d=4.8, colors=list(COL5), shape="rect"),
        type="led_meter",
        manual_ref="5",
    )
    P.put(
        "key_pfl",
        f"mixer.cue_{c}",
        S(xp, 193.5, 9.0),
        "mixer",
        f"Headphone cue, channel {c}",
        cap_icon="headphones",
        manual_ref="10",
    )
    P.put(
        "switch_ab", f"mixer.assign_{c}", S(xs, 193.5, 12.4, h=6.4), "mixer", f"Crossfader assign, channel {c}", manual_ref="11"
    )
    sx = {3: 217.6, 1: 255.54, 2: 293.4, 4: 331.33}[c]
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (drw(sx, "TOP", "middle of the slot"), drw(221.1, "TOP", "cap as drawn")),
        "mixer",
        f"Channel fader {c}",
        type="channel_fader",
        slot=dict(x=sx, y0=219.5, y1=269.0, w=3.0),
        scale=dict(x0=round(sx - 11.9, 1), x1=round(sx + 12, 1), y0=220.94 + DY, y1=265.75 + DY, ticks=10, major_every=9),
        manual_ref="9",
    )
P.put(
    "meter_master",
    "mixer.master_level",
    (drw(274.62, "TOP", "middle of both rows"), S(272.12, 76.85, 1.9).y),
    "mixer",
    "Master level",
    sublabel="MASTER",
    leds=dict(count=5, pitch=6.99, y0=62.85, columns=[272.12, 277.12], w=1.9, d=4.8, colors=list(COL5), shape="rect"),
    type="led_meter",
    manual_ref="5",
)
for x, i, t in ((236.57, "start_a", "CF START A"), (274.5, "contour", "CF CONTOUR"), (312.43, "start_b", "CF START B")):
    P.put("switch_cf", f"mixer.{i}", S(x, 277.6, 8.6, h=6.1), "mixer", t, label=t, manual_ref="13" if i != "contour" else "12")
yx = float(S(274.56, 296.4, 104.0).y)
P.place("xf_panel", "xf_panel", drw(274.56, "TOP", "outline"), drw(yx, "TOP", "outline"), zf - 1.45, parent="case")
for i, x in enumerate((228.09, 242.06, 306.95, 320.92)):
    P.place(
        "xf_screw",
        f"xf_screw_{i + 1}",
        drw(x, "SIS", "hole"),
        drw(yx + 0.15, "SIS", "hole"),
        zf + 0.02,
        parent="xf_panel",
        face="top",
    )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (drw(252.1, "TOP", "cap as drawn, at its left end"), drw(yx + 0.1, "TOP", "middle of the slot")),
    "mixer",
    "Crossfader",
    cap=dict(cap(), w=drw(9.1, "TOP", "cap outline, x 247.6 to 256.6"), d=drw(20.0, "TOP", "cap outline")),
    type="crossfader",
    slot=dict(y=round(yx + 0.1, 2), x0=246.6, x1=302.5, w=3.4),
    scale=dict(x0=252.1, x1=297.13, y0=286.9 + DY, y1=305.5 + DY, ticks=3, major_every=1),
    manual_ref="14",
)
# ---- placement: rear and front -------------------------------------------------------------------------------------------
for i, x, z, t in (
    ("in_r", 441.4, 15.6, "INPUT"),
    ("in_l", 426.45, 15.6, "INPUT"),
    ("booth_r", 167.39, 15.6, "BOOTH"),
    ("booth_l", 152.44, 15.6, "BOOTH"),
    ("master_r", 137.49, 15.6, "MASTER"),
    ("master_l", 122.55, 15.6, "MASTER"),
):
    P.put(
        "rca",
        f"rear.{i}",
        (rel(x, "rings"), rel(z, "rings")),
        "rear",
        f'{t.title()}, {"right" if i[-1] == "r" else "left"}',
        face="rear",
        label=t,
        style="rca_red" if i[-1] == "r" else "rca_white",
    )
P.put("power_key", "rear.power", (rel(506.19, "rings"), rel(14.6, "rings")), "rear", "Power", face="rear", label="POWER")
P.put("dc_jack", "rear.dc", (rel(490.25, "frame"), rel(15.0, "frame")), "rear", "12 V DC", face="rear", label="12V DC, 2A")
P.put("usb_b", "rear.usb", (rel(458.3, "frame"), rel(14.8, "frame")), "rear", "USB", face="rear", label="USB")
P.put("jack_635", "rear.mic", (rel(405.02, "rings"), rel(15.6, "rings")), "rear", "Microphone in", face="rear", label="MIC")
P.place("cable_hook", "rear.cable_hook", rel(473.3, "middle"), 0, rel(12.9, "middle of the strap", 0.6), face="rear")
for i, x, t in (("xlr_r", 92.62, "R"), ("xlr_l", 54.78, "L")):
    P.put(
        "xlr",
        f"rear.{i}",
        (rel(x, "rings"), rel(16.87, "rings")),
        "rear",
        f'Balanced output, {"right" if t == "R" else "left"}',
        face="rear",
        label="BALANCED OUTPUT",
    )
    for j, q_ in enumerate((1, -1)):
        P.place(
            "xlr_screw",
            f"rear.{i}_screw_{j + 1}",
            photo(round(x + q_ * 14.25, 2), "LREAR", "screw beside the opening", 0.6),
            0,
            photo(16.9, "LREAR", "level with the middle", 0.5),
            face="rear",
        )
zj = ele(22.0, "middle of the rings")
P.put("jack_35", "front.phones_35", (ele(27.87, "rings"), zj), "front", "Headphones 3.5 mm", face="front", manual_ref="front 1")
P.put(
    "jack_635", "front.phones_635", (ele(46.06, "rings"), zj), "front", "Headphones 6.35 mm", face="front", manual_ref="front 1"
)
P.put(
    "front_knob",
    "front.cue_blend",
    (ele(503.97, "rings"), zj),
    "front",
    "Cue / program blend",
    face="front",
    manual_ref="front 4",
)
P.put(
    "split_switch", "front.split", (ele(518.64, "slot"), ele(21.9, "slot")), "front", "Split", face="front", manual_ref="front 3"
)
P.put(
    "front_knob",
    "front.phones_volume",
    (ele(533.61, "rings"), zj),
    "front",
    "Headphone volume",
    face="front",
    manual_ref="front 2",
)

# ---- printing ------------------------------------------------------------------------------------------------------------
B_ = [[f["x0"], f["y0"], f["x1"], f["y1"], 1] for f in T.F.values() if 0.8 < f["h"] < 3.4 and f["w"] < 2.6]


def words():
    go = True
    while go:
        go = False
        for i in range(len(B_)):
            for j in range(i + 1, len(B_)):
                a, b = B_[i], B_[j]
                if a[0] - 1.0 < b[2] and b[0] - 1.0 < a[2] and a[1] - 0.05 < b[3] and b[1] - 0.05 < a[3]:
                    B_[i] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]), a[4] + b[4]]
                    del B_[j]
                    go = True
                    break
            if go:
                break


words()
WORDS = [b for b in B_ if b[4] > 1]


def say(t, x0, y0, x1, y1, c=WHITE, snap=True, src="TOP", **k):
    """a word; where this drawing shows it whole its box is taken from the drawing itself"""
    if snap:
        m = [b for b in WORDS if abs(b[0] - x0) < 1.0 and abs(b[2] - x1) < 1.0 and abs((b[1] + b[3]) / 2 - (y0 + y1) / 2) < 1.0]
        if m:
            x0, y0, x1, y1 = [round(v, 2) for v in m[0][:4]]
    P.text(t, [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], src, color=c, **k)


def two(t, a, b, y0, y1, c=WHITE, **k):
    """a label of two words: boxes (x0, x1) of both"""

    def fit(q):
        m = [
            w for w in WORDS if abs(w[0] - q[0]) < 1.0 and abs(w[2] - q[1]) < 1.0 and abs((w[1] + w[3]) / 2 - (y0 + y1) / 2) < 1.0
        ]
        return m[0] if m else [q[0], y0, q[1], y1]

    u, v = fit(a), fit(b)
    say(t, u[0], u[1], v[2], v[3], c, snap=False, **k)


def line(pts, c=WHITE, w=0.5, src="TOP", **k):
    P.print(
        "printed_path" if len(pts) > 2 else "printed_line",
        [
            round(min(p[0] for p in pts) - w / 2, 2),
            round(min(p[1] for p in pts) - w / 2, 2),
            round(max(p[0] for p in pts) + w / 2, 2),
            round(max(p[1] for p in pts) + w / 2, 2),
        ],
        src,
        points=[[round(a, 2), round(b, 2)] for a, b in pts],
        line_mm=w,
        color=c,
        **k,
    )


R2 = lambda P_: [[round(a, 2), round(b, 2)] for a, b in P_]


def icon(name, O, c, src="TOP", **k):
    P.print(
        "printed_icon",
        [
            round(min(p[0] for q in O for p in q), 2),
            round(min(p[1] for q in O for p in q), 2),
            round(max(p[0] for q in O for p in q), 2),
            round(max(p[1] for q in O for p in q), 2),
        ],
        src,
        icon=name,
        outlines=[R2(q) for q in O],
        color=c,
        **k,
    )


def inside(pts, x0, y0, x1, y1):
    for ax, lim, keep in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        out = []
        for a, b in zip(pts, pts[1:] + pts[:1]):
            ia, ib = keep * (a[ax] - lim) >= 0, keep * (b[ax] - lim) >= 0
            if ia:
                out.append(a)
            if ia != ib:
                t = (lim - a[ax]) / (b[ax] - a[ax])
                out.append([a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])])
        pts = out
        if not pts:
            return []
    return R2(pts)


def hatch(x0, y0, x1, y1, c, pitch=1.4, part=0.5, **k):
    """slanting stripes, low left to high right, 45 degrees"""
    q = pitch * math.sqrt(2)
    O = []
    s = math.floor((x0 + y0) / q) * q
    while s < x1 + y1:
        o = inside([[s - y0, y0], [s + part * q - y0, y0], [s + part * q - y1, y1], [s - y1, y1]], x0, y0, x1, y1)
        if len(o) > 2:
            O.append(o)
        s += q
    P.print(
        "printed_icon",
        [x0, y0, x1, y1],
        "ORTHO",
        icon=f"slanting stripes at 45 degrees, {pitch} mm from stripe to stripe",
        outlines=O,
        color=c,
        **k,
    )


STRIPE = "#77797c"
# display windows: words beside the keys, lit picture
if II:
    WL = (
        ("D.VIEW", 19.8, 24.1, 29.0, 26.4),
        ("COLUMN", 18.6, 28.2, 29.8, 30.7),
        ("RANGE", 19.9, 38.4, 28.8, 40.8),
        ("KEYLOCK", 18.3, 42.6, 30.5, 45.0),
        ("DECK", 19.1, 55.3, 27.8, 58.3),
        ("S.VIEW", 19.7, 69.6, 29.0, 72.0),
        ("+KEY", 21.0, 73.6, 27.8, 75.9),
        ("BEAT JUMP", 18.3, 83.2, 30.4, 85.1),
        ("+BPM", 20.5, 87.1, 28.1, 89.4),
        ("L.PREP", 170.6, 23.3, 180.2, 25.6),
        ("PREP", 172.5, 27.6, 179.3, 30.0),
        ("FWD", 173.1, 37.5, 178.8, 39.8),
        ("+ALBUM", 170.0, 41.8, 181.0, 44.2),
        ("SEL.", 174.3, 53.3, 179.6, 55.7),
        ("LOAD", 173.7, 57.5, 180.6, 60.0),
        ("BACK", 172.4, 68.9, 179.6, 71.3),
        ("+ARTIST", 170.1, 73.2, 181.1, 75.6),
        ("PANEL", 171.9, 82.8, 180.3, 85.1),
        ("+SONG", 171.5, 87.0, 180.3, 89.5),
    )
else:
    WL = (
        ("DECK", 20.8, 25.3, 29.5, 28.3),
        ("RANGE", 20.5, 37.6, 28.9, 39.9),
        ("KEYLOCK", 19.0, 41.3, 30.6, 43.6),
        ("TAP", 21.2, 54.8, 27.6, 57.9),
        ("ADJUST", 20.2, 69.4, 29.9, 71.8),
        ("SET", 22.6, 73.1, 27.4, 75.5),
        ("SLIP", 22.0, 83.7, 27.5, 86.0),
        ("CLEAR", 20.7, 87.4, 28.6, 89.7),
        ("LOAD", 172.6, 23.7, 178.9, 26.0),
        ("PREP.", 172.6, 27.5, 179.4, 29.8),
        ("BACK", 172.7, 37.6, 179.5, 39.9),
        ("FWD", 173.4, 41.3, 178.8, 43.6),
        ("SEL.", 173.7, 55.3, 178.8, 57.6),
        ("PANEL", 171.6, 69.4, 179.9, 71.8),
        ("AREA", 172.4, 73.1, 179.2, 75.4),
        ("D.VIEW", 171.0, 83.7, 180.2, 86.0),
        ("S.VIEW", 171.0, 87.4, 180.2, 89.7),
    )
REDW = {"COLUMN", "KEYLOCK", "+KEY", "+BPM", "PREP", "+ALBUM", "+ARTIST", "+SONG", "SET", "CLEAR", "PREP.", "AREA"} | (
    set() if II else {"FWD", "S.VIEW"}
)


def lit(pn, x0, y0, n):
    """neutral picture on the display, 95 x 54 mm in plan: track line, tempo, beat boxes, waveform"""
    pr = lambda a, b, c, d, col, **k: P.print(
        "printed_fill",
        [round(x0 + a, 2), round(y0 + b, 2), round(x0 + c, 2), round(y0 + d, 2)],
        "ORTHO",
        color=col,
        on=pn,
        level=0.1,
        note="lit picture on the display, a neutral drawing",
        **k,
    )
    tx = lambda t, a, b, c, d, col=WHITE: P.text(
        t,
        [round(x0 + a, 2), round(y0 + b, 2), round(x0 + c, 2), round(y0 + d, 2)],
        "ORTHO",
        color=col,
        on=pn,
        level=0.14,
        note="neutral text",
    )
    A, B, C_ = ("#1d5f96", "#6fb4e6", "#0e2f4c") if II else ("#5d6b73", "#38b7cf", "#0f1b22")
    pr(0.3, 0.3, 94.8, 53.7, A)
    pr(1.2, 1.2, 6.4, 9.4, "#e2475f" if II else C_)
    pr(7.4, 1.2, 60.5 if II else 93.9, 9.4, C_)
    tx(str(n), 2.9, 3.0, 4.7, 7.8)
    tx("Track title", 9.0, 3.4, 27.5, 7.4)
    tx("120", 80.0 if not II else 52.0, 3.4, 87.0 if not II else 58.5, 7.4)
    if II:
        for i in range(4):
            for j in range(2):
                pr(1.2 + 11.9 * i, 18.2 + 7.6 * j, 12.1 + 11.9 * i, 25.0 + 7.6 * j, B)
        P.print(
            "printed_arc",
            [round(x0 + 63, 2), round(y0 + 0.6, 2), round(x0 + 94, 2), round(y0 + 31.8, 2)],
            "ORTHO",
            centre=[round(x0 + 78.6, 2), round(y0 + 16.5, 2)],
            r_outer=15.2,
            arcs=[dict(a0=20, a1=350, w0=1.8, w1=1.8)],
            color="#f2f6fa",
            on=pn,
            level=0.14,
            note="white ring on the display",
        )
        tx("120.0", 71.8, 8.0, 85.6, 13.4)
        tx("-04 08", 71.0, 22.0, 85.0, 26.2)
    else:
        pr(1.2, 11.0, 15.6, 18.6, B)
        tx("-01 37 3", 67.0, 12.2, 92.0, 17.6)
        pr(1.2, 20.0, 93.9, 25.0, C_)
        P.print(
            "printed_fill",
            [round(x0 + 1.6, 2), round(y0 + 22.0, 2), round(x0 + 93.5, 2), round(y0 + 23.0, 2)],
            "ORTHO",
            color="#7ac74a",
            on=pn,
            level=0.14,
            note="progress line",
        )
    w0, w1 = (35.0, 43.0) if II else (26.4, 43.4)
    pr(1.2, w0, 93.9, w1, C_)
    mid = (w0 + w1) / 2
    amp = (w1 - w0) / 2 - 0.8
    O = []
    for i in range(100):
        v = max(0.3, amp * abs(math.sin(i * 0.37) * math.cos(i * 0.11))) if II else amp * max(0.06, 1 - (i % 25) / 14.0)
        O.append(
            [
                [x0 + 1.6 + 0.92 * i, y0 + mid - v],
                [x0 + 2.1 + 0.92 * i, y0 + mid - v],
                [x0 + 2.1 + 0.92 * i, y0 + mid + v],
                [x0 + 1.6 + 0.92 * i, y0 + mid + v],
            ]
        )
    P.print(
        "printed_icon",
        [round(x0 + 1.2, 2), round(y0 + w0, 2), round(x0 + 93.9, 2), round(y0 + w1, 2)],
        "ORTHO",
        icon="waveform, neutral",
        outlines=[R2(q) for q in O],
        color="#7fe0e8" if II else "#e2703a",
        on=pn,
        level=0.14,
    )
    for i in range(3):
        pr(1.2 + 27.6 * i, 45.0, 17.2 + 27.6 * i, 52.8, "#19b8ea" if i < 2 else B)
        tx(f"FX {i + 1}", 5.6 + 27.6 * i, 47.2, 12.8 + 27.6 * i, 50.6)
    tx("1/16", 84.0, 46.6, 92.6, 51.2)


for s, q in DK.items():
    L = s == "deck_left"
    pn = s.replace("deck", "display")
    o = q["o"]
    for t, *b in WL:
        if not L and t == "BEAT JUMP":
            t, b = "QUANT", [20.1, 83.3, 29.0, 86.0]
        x0, y0, x1, y1 = b
        m = [w for w in WORDS if abs(w[0] - x0) < 0.8 and abs(w[2] - x1) < 0.8 and abs(w[1] - y0) < 0.8]
        if m:
            x0, y0, x1, y1 = m[0][:4]
        P.text(
            t, [round(x0 + o, 2), round(y0, 2), round(x1 + o, 2), round(y1, 2)], "TOP", color=RED if t in REDW else WHITE, on=pn
        )
    P.brand(
        [78.0 + o, 18.6 if not II else 17.5, 118.5 + o, 25.6 if not II else 24.8], "TOP", "maker logo above the display", on=pn
    )
    if II:
        for b in ((51.9, 18.2, 77.6, 24.8), (120.0, 18.2, 145.4, 24.8), (52.0, 85.6, 145.6, 92.4)):
            hatch(round(b[0] + o, 2), b[1], round(b[2] + o, 2), b[3], "#6c6e71", on=pn)
    lit(pn, 51.82 + o, (57.69 if not II else 55.17) - 27.0, 1 if L else 2)
    P.print(
        "printed_line",
        [17.6 + o, 101.2, 182.2 + o, 101.5],
        "TOP",
        points=[[17.6 + o, 101.35], [182.2 + o, 101.35]],
        line_mm=0.25,
        color="#060607",
        note="fine edge line in front of the window",
    )


# decks
def hand(x, y, m):
    """pointing hand, finger up; outline read off the close-up"""
    Q = [
        [-1.0, -3.2],
        [-0.2, -3.3],
        [0.35, -0.5],
        [0.7, -1.0],
        [1.3, -0.9],
        [1.5, -0.3],
        [2.1, -0.5],
        [2.5, 0.2],
        [2.6, 1.6],
        [1.6, 2.9],
        [-0.6, 2.9],
        [-1.4, 2.0],
        [-2.7, 0.5],
        [-2.3, 0],
        [-1.7, 0.1],
        [-0.6, 0.9],
    ]
    return [[x + m * u * 0.9 - 0.6 * m, y + v * 0.9] for u, v in Q]


for s, q in DK.items():
    L = s == "deck_left"
    jx = q["jx"]
    jy = float(S(110.9, 188.8, 122.5).y)
    t = q["slip"]
    say("SLIP", t - 2.7, 114.6, t + 2.8, 116.9, RED, on=f"{s}.slip")
    for i, x in enumerate(q["fxk"][:3]):
        say(f"FX {i + 1}", x - 3.0, 114.4, x + 3.1, 117.3, RED, on=f"{s}.fx{i + 1}", snap=False)
        two("FX SELECT", (x - 6.45, x - 3.5), (x - 2.5, x + 7.1), 121.7, 124.0, RED)
    for i, x in enumerate(q["fxn"]):
        P.print(
            "printed_ticks",
            [round(x - 8.9, 2), 106.9, round(x + 8.9, 2), 124.7],
            "TOP",
            centre=[round(x, 2), round(115.75 + DY / 2, 2)],
            r0=7.7,
            r1=9.9,
            marks=[[211, 1.0], [149, 1.0]],
            color=WHITE,
            note="two marks at the end stops",
        )
    x = q["fxk"][3]
    say("BEAT", x - 3.7, 114.4, x + 4.0, 117.3, RED, on=f"{s}.beat")
    say("MODE", x - 3.6, 121.7, x + 3.6, 124.0, RED)
    b = q["bl"]
    say("BLEEP", b - 4.5, 142.5, b + 4.5, 144.8, RED, on=f"{s}.bleep", snap=False)
    say("REVERSE", b - 5.6, 151.9, b + 5.9, 154.3, RED)
    say("SCRATCH", b - 4.6, 232.5, b + 4.6, 234.3, RED, on=f"{s}.scratch")
    if L:
        say("−%", 32.0, 137.7, 36.1, 139.7, snap=False)
        say("+%", 32.2, 237.4, 36.4, 239.3)
        say("0%", 41.8, 187.3, 46.6, 189.9)
        two("TOUCH FX", (174.4, 183.1), (184.4, 187.3), 132.8, 135.1)
        two("TOUCH ALL", (174.1, 182.8), (183.9, 188.4), 151.9, 154.3, RED)
    else:
        say("−%", 512.8, 137.7, 516.9, 139.7, snap=False, src="ORTHO")
        say("+%", 513.0, 237.4, 517.2, 239.3, snap=False, src="ORTHO")
        say("0%", 502.6, 187.3, 507.4, 189.9, snap=False, src="ORTHO")
        two("FILTER ROLL", (360.0, 368.2), (369.4, 375.4), 132.8, 135.1)
        two("FILTER FX", (361.8, 369.0), (370.0, 373.7), 151.9, 154.2, RED)
    k = f"{s}.touch_fx" if L else f"{s}.filter_roll"
    x = q["touch"]
    hc = "#f5b63a" if not II else RED
    icon("pointing hand", [hand(x, 143.6 + DY, 1 if L else -1)], hc, "N15" if not II else "ORTHO", on=k)
    say("T" if L else "FX", x + 2.2 if L else x - 3.9, 143.0, x + 3.6 if L else x - 0.8, 145.0, hc, snap=False, on=k)
    say("SHIFT", x - 4.4, 232.0, x + 4.5, 234.9, RED, on=f"{s}.shift")
    P.print(
        "recess_ring",
        S(181.17 if L else 367.85, 233.6, 25.7).rect,
        "TOP",
        dia=25.7,
        inner_dia=15.0,
        finish="shallow round dish, same texture",
    )
    # pitch strip
    px = q["px"]
    fr = [round(v, 2) for v in ((7.7, 31.1) if L else (549 - 31.1, 549 - 7.7))]
    if II:
        hatch(round(fr[0] + 0.8, 2), 129.0, round(fr[1] - 0.8, 2), 248.6, STRIPE)
    P.print(
        "printed_frame",
        [fr[0], 128.0 + DY, fr[1], 249.1 + DY],
        "TOP",
        corner_r=2.0,
        line_mm=0.5,
        color="#08080a",
        note="edge of the sunk field round the pitch slider",
    )
    P.print(
        "printed_frame",
        [round(31.1 if L else 549 - 40.8, 2), 173.2 + DY, round(40.8 if L else 549 - 31.1, 2), 204.4 + DY],
        "TOP",
        corner_r=1.4,
        line_mm=0.4,
        color="#08080a",
        note="edge of the small field round the takeover lamps",
    )
    y0_ = 138.69 + DY * 0.7
    st = (238.32 - 138.69) / 18
    P.print(
        "printed_lines",
        [round(px - 9.1, 2), round(y0_ - 0.35, 2), round(px + 9.1, 2), round(y0_ + 18 * st + 0.35, 2)],
        "TOP",
        points=[
            [round(px + u, 2), round(y0_ + st * i, 2), round(px + v, 2), round(y0_ + st * i, 2)]
            for i in (0, 9, 18)
            for u, v in ((-9.1, -1.6), (1.6, 9.1))
        ],
        line_mm=0.7,
        color=WHITE,
    )
    P.print(
        "printed_lines",
        [round(px - 8.1, 2), round(y0_ + st, 2), round(px + 8.1, 2), round(y0_ + 17 * st, 2)],
        "TOP",
        points=[
            [round(px + u, 2), round(y0_ + st * i, 2), round(px + v, 2), round(y0_ + st * i, 2)]
            for i in range(1, 18)
            if i != 9
            for u, v in ((-8.1, -1.6), (1.6, 8.1))
        ],
        line_mm=0.3,
        color=WHITE,
    )
    P.brand(
        [round(jx - 19.5, 2), round(jy - 19.5, 2), round(jx + 19.5, 2), round(jy + 19.5, 2)],
        "TOP",
        "round maker sign on the jog plate",
        level=11.05,
    )
    # lower row
    x0 = 13.5 if L else 508.9
    two("PARAMETER ADJUST", (x0, x0 + 14.4), (x0 + 15.6, x0 + 26.4), 253.8, 256.2)
    a, b = q["par"]
    ym = 262.42 + DY
    for u, v, c, n in ((-2.0, -1.9, WHITE, "1"), (2.05, 2.0, RED, "2")):
        for g in ((a + 4.2, a + 7.4), (b - 7.4, b - 4.2)):
            line([[g[0], ym + u], [g[1], ym + u]], c, 0.8)
        say(n, (a + b) / 2 - 0.7, ym + u - 1.15, (a + b) / 2 + 0.7, ym + u + 1.15, c, snap=False)
    for x, g, k in ((a, -1, "down"), (b, 1, "up")):
        icon("triangle", [[[x - g * 1.0, ym - 1.9], [x + g * 1.8, ym], [x - g * 1.0, ym + 1.9]]], WHITE, on=f"{s}.param_{k}")
    lx = (40.6, 54.6) if L else (494.4, 508.4)
    line([[lx[0], 262.12 + DY], [lx[1], 262.12 + DY]], WHITE, 1.0)
    x0 = 19.1 if L else 514.5
    two("PITCH BEND", (x0, x0 + 7.5), (x0 + 8.8, x0 + 15.5), 271.6, 274.0)
    a, b = q["pb"]
    yb = 279.9 + DY
    icon(
        "minus",
        [[[a - 1.45, yb - 0.3], [a + 1.45, yb - 0.3], [a + 1.45, yb + 0.3], [a - 1.45, yb + 0.3]]],
        WHITE,
        on=f"{s}.pitch_bend_minus",
    )
    icon(
        "plus",
        [
            [[b - 1.45, yb - 0.3], [b + 1.45, yb - 0.3], [b + 1.45, yb + 0.3], [b - 1.45, yb + 0.3]],
            [[b - 0.3, yb - 1.45], [b + 0.3, yb - 1.45], [b + 0.3, yb + 1.45], [b - 0.3, yb + 1.45]],
        ],
        WHITE,
        on=f"{s}.pitch_bend_plus",
    )
    pf = [round(jx - 0.1 - 55.4, 2), 252.3 + DY, round(jx - 0.1 + 55.4, 2), 312.0 + DY]
    if II:
        hatch(round(pf[0] + 0.9, 2), round(pf[1] + 0.9, 2), round(pf[2] - 0.9, 2), round(pf[3] - 0.9, 2), STRIPE)
    P.print(
        "printed_frame",
        pf,
        "TOP",
        corner_r=2.3,
        line_mm=0.5,
        color="#08080a",
        note="edge of the sunk field round pads and mode keys",
    )
    for i, (w_, u, v) in enumerate(
        (("CUES", -4.2, 3.9), ("AUTO", -4.2, 4.1), ("LOOP", -3.85, 3.85), ("SAMPLER", -6.9, 6.8), ("SLICER", -5.45, 5.35))
    ):
        x = q["mode"][i]
        say(w_, x + u, 258.9, x + v, 261.7, RED, on=f"{s}.mode_{w_.lower()}")
    g = q["mode"]
    two("CUE LOOPS", (g[0] - 7.2, g[0] - 2.4), (g[0] - 1.2, g[0] + 6.7), 265.5, 267.8)
    say("ROLL", g[1] - 2.8, 265.5, g[1] + 3.1, 267.8)
    say("VELOCITY", g[3] - 6.1, 265.5, g[3] + 6.0, 267.8)
    two("SLICER LOOP", (g[4] - 8.2, g[4] + 0.6), (g[4] + 1.7, g[4] + 7.9), 265.5, 267.8)
    t = q["tr"]
    yk = 300.6 + DY
    say("SYNC", t - 6.6, 258.0 + DY, t + 6.6, 262.3 + DY, RED, snap=False, on=f"{s}.sync")
    say("CUE", t - 5.9, 276.1 + DY, t + 5.9, 281.7 + DY, RED, snap=False, on=f"{s}.cue")
    icon(
        "play and pause",
        [
            [[t - 5.6, yk - 3.1], [t - 0.4, yk], [t - 5.6, yk + 3.1]],
            [[t + 1.5, yk - 2.9], [t + 3.0, yk - 2.9], [t + 3.0, yk + 2.9], [t + 1.5, yk + 2.9]],
            [[t + 4.2, yk - 2.9], [t + 5.7, yk - 2.9], [t + 5.7, yk + 2.9], [t + 4.2, yk + 2.9]],
        ],
        GREEN,
        on=f"{s}.play",
    )
    two("SYNC OFF", (t - 6.05, t + 0.75), (t + 1.85, t + 6.15), 265.5, 267.8, RED)
    say("STUTTER", t - 5.6, 309.0, t + 5.7, 311.3, RED)
    yb = 288.8 + DY * 1.6
    icon(
        "back to start: bar and two triangles",
        [
            [[t - 2.4, yb - 1.1], [t - 1.9, yb - 1.1], [t - 1.9, yb + 1.1], [t - 2.4, yb + 1.1]],
            [[t - 1.8, yb], [t + 0.3, yb - 1.1], [t + 0.3, yb + 1.1]],
            [[t + 0.4, yb], [t + 2.5, yb - 1.1], [t + 2.5, yb + 1.1]],
        ],
        RED,
    )
if II:
    cj = (111.03, 189.13)
    ring = (
        lambda f: f.get("fill")
        and f.get("pts")
        and len(f["pts"]) > 2
        and all(61.5 < math.hypot(p[0] - cj[0], p[1] - cj[1]) < 69.5 for p in f["pts"])
        and not (f["x"] < 48.5 and 185.5 < f["y"] < 192)
        and f["y"] > 126
    )
    CR = lambda side: [
        [list(p) for p in f["pts"]]
        for f in T.F.values()
        if ring(f) and (f["x"] > cj[0]) == side and not (side and 166 < f["y"] < 186.5 and f["w"] < 4)
    ]
    LT = [
        [list(p) for p in f["pts"]]
        for f in T.F.values()
        if f.get("fill") and f.get("pts") and len(f["pts"]) > 2 and 169.5 < f["x"] < 177.5 and 166 < f["y"] < 186.6 and f["w"] < 4
    ]
    if not CR(True) or not CR(False) or not LT:
        raise SystemExit(f"no crescents {len(CR(True))} {len(CR(False))} {len(LT)}")
    flip = lambda O: [[[549 - p[0], p[1]] for p in q] for q in O]
    for L, f in ((True, lambda O: O), (False, flip)):
        icon("crescent beside the jog, thick end cut into slanting bars", f(CR(False)), "#6d6f73")
        icon("crescent beside the jog, thick end cut into slanting bars", f(CR(True)), RED)
        if L:
            icon("the word SEARCH in thin letters, set along the circle round the jog", LT, RED, text_shown="SEARCH")
        else:
            P.print(
                "printed_arc_text",
                [370.5, 166.5, 379.5, 187.0],
                "ORTHO",
                text="SEARCH",
                centre=[438.0, 189.1],
                r_mm=63.6,
                from_deg=273,
                to_deg=290,
                size_mm=2.7,
                color=RED,
                note="letters stand on the circle and read upward",
            )
P.brand([11.8, 293.3, 42.8 if not II else 45.0, 308.8], "TOP", "model name, left deck")
P.brand([501.9, 292.0, 536.2, 300.6], "ORTHO", "software partner logo, right deck")
say("MIX", 501.5, 312.0, 506.6, 314.4, snap=False, src="ORTHO")
say("SPLIT", 515.1, 312.0, 522.1, 314.4, snap=False, src="ORTHO")
say("GAIN", 530.1, 312.0, 536.3, 314.4, snap=False, src="ORTHO")
say("CUE", 516.3, 308.0, 521.1, 310.4, snap=False, src="ORTHO")
P.print("printed_frame", [515.3, 307.3, 522.1, 311.2], "ORTHO", corner_r=0.8, line_mm=0.35, color=WHITE)
line([[504.0, 311.0], [504.0, 309.8], [504.6, 309.2], [515.3, 309.2]], WHITE, 0.35, "ORTHO")
line([[522.1, 309.2], [532.6, 309.2], [533.2, 309.8], [533.2, 311.0]], WHITE, 0.35, "ORTHO")
# mixer print
say("AUX", 201.2, 13.6, 206.6, 16.0)
say("OFF", 201.7, 17.8, 206.1, 20.1)
say("MIC", 201.5, 21.9, 206.3, 24.3)
two("MIC TONE", (224.6, 229.3), (230.4, 237.1), 28.9, 31.3)
two("MIC/AUX GAIN", (246.9, 258.2), (259.2, 265.2), 28.9, 31.3)
say("BOOTH", 289.7, 28.9, 298.0, 31.3)
say("MASTER", 313.4, 28.9, 323.8, 31.3)
for x, a, b in ((230.58, "LOW", "HI"), (255.52, "MIN", "MAX"), (293.52, "MIN", "MAX"), (318.48, "MIN", "MAX")):
    say(a, x - 8.6, 26.3, x - 4.9, 27.9, snap=False)
    say(b, x + 5.6, 26.3, x + 9.8 if b == "MAX" else x + 7.3, 27.9, snap=False)
    P.print(
        "printed_ticks",
        [round(x - 9.5, 2), 9.4, round(x + 9.5, 2), 28.4],
        "TOP",
        centre=[x, 18.9],
        r0=7.7,
        r1=9.5,
        marks=[[211, 0.5], [149, 1.0]],
        color=WHITE,
    )
for y, t in ((11.95, "A"), (25.94, "B")):
    say(t, 337.35, y - 1.6, 339.55, y + 1.6, RED, snap=False, on=f"mixer.mic_fx_{t.lower()}")
line([[343.1, 11.5], [344.4, 11.5], [345.1, 12.2], [345.1, 16.7]], WHITE, 0.4)
line([[345.1, 21.1], [345.1, 25.4], [344.4, 26.1], [343.1, 26.1]], WHITE, 0.4)
say("FX", 343.6, 17.7, 346.5, 20.0)
for c, x, mx, xa, xb, xp, xs in CH:
    say("A", xa - 1.1, 46.6, xa + 1.2, 49.8, RED, snap=False, on=f"mixer.fx_a_{c}")
    say("B", xb - 0.8, 46.6, xb + 1.1, 49.8, RED, snap=False, on=f"mixer.fx_b_{c}")
    m = (xa + xb) / 2
    say("FX", m - 1.4, 41.1, m + 1.6, 43.4)
    line([[xa + 0.1, 43.7], [xa + 0.1, 42.7], [xa + 0.8, 42.0], [m - 2.2, 42.0]], WHITE, 0.35)
    line([[m + 2.2, 42.0], [xb - 0.8, 42.0], [xb - 0.1, 42.7], [xb - 0.1, 43.7]], WHITE, 0.35)
    say(str(c), mx - 0.75, 56.1, mx + 0.75, 58.5, snap=False)
    P.print(
        "printed_frame",
        [round(mx - 2.0, 2), round(55.28 + DY / 4, 2), round(mx + 2.0, 2), round(59.28 + DY / 4, 2)],
        "TOP",
        corner_r=0.7,
        line_mm=0.3,
        color=WHITE,
    )
    for y, t, u, v in (
        (66.83, "GAIN", -2.95, 3.0),
        (91.8, "TREBLE", -4.6, 4.7),
        (116.86, "MID", -2.2, 2.45),
        (141.7, "BASS", -3.2, 3.4),
    ):
        say(t, x + u, y + 9.7, x + v, y + 12.05)
        say("MIN", x - 8.6, y + 7.5, x - 4.95, y + 9.1, snap=False)
        say("MAX", x + 5.5, y + 7.5, x + 9.7, y + 9.1, snap=False)
        P.print(
            "printed_ticks",
            [round(x - 9.5, 2), round(y - 9.5, 2), round(x + 9.5, 2), round(y + 9.5, 2)],
            "TOP",
            centre=[x, y],
            r0=7.7,
            r1=9.4,
            marks=([] if t == "GAIN" else [[0, 0.7]]) + [[211, 0.5], [149, 1.0]],
            color=WHITE,
        )
    yf_ = 169.62 if not II else 169.86
    say("FILTER", x - 3.95, 181.8 if not II else 184.9, x + 4.1, 184.1 if not II else 187.2)
    if II:
        say("LOW", x - 6.1, 180.7, x - 1.6, 183.2, snap=False, rot=12)
        say("HI", x + 3.8, 180.7, x + 6.0, 182.9, snap=False, rot=-14)
        TK = [
            f
            for f in T.F.values()
            if f.get("fill")
            and f.get("pts")
            and 10.3 < math.hypot(f["x"] - 217.6, f["y"] - yf_) < 12.9
            and max(f["w"], f["h"]) < 2.4
            and f["y"] < 180.9
            and f["x"] < 217.7
        ]
        tk = [[list(p) for p in f["pts"]] for f in TK if len(f["pts"]) > 2]
        both = tk + [[[435.2 - p[0], p[1]] for p in g] for g in tk]
        low_ = lambda g: sum(p[1] for p in g) / len(g) > 176.0
        for c_, O in ((WHITE, [g for g in both if not low_(g)]), (RED, [g for g in both if low_(g)])):
            if O:
                icon(
                    (
                        "ring of ticks round the FILTER knob, dots at the top growing to bars at the ends"
                        if c_ == WHITE
                        else "last ticks of the FILTER ring, red"
                    ),
                    [[[p[0] + x - 217.6, p[1]] for p in g] for g in O],
                    c_,
                )
    else:
        say("LOW", x - 10.7, 179.3, x - 6.9, 180.9, snap=False)
        say("HI", x + 7.2, 179.3, x + 8.9, 180.9, snap=False)
        P.print(
            "printed_ticks",
            [round(x - 12.4, 2), round(yf_ - 12.4, 2), round(x + 12.4, 2), round(yf_ + 12.4, 2)],
            "TOP",
            centre=[x, yf_],
            r0=10.0,
            r1=12.2,
            marks=[[0, 0.8], [211, 0.5], [149, 1.1]],
            color=WHITE,
        )
    say("A", xs - 6.0, 198.4, xs - 4.1, 200.7, snap=False)
    say("OFF", xs - 2.2, 198.4, xs + 2.2, 200.7)
    say("B", xs + 4.0, 198.4, xs + 5.8, 200.7, snap=False)
    icon(
        "headphones",
        [
            [[xp + 2.4 * math.cos(math.radians(a)), 193.4 + DY - 2.3 * math.sin(math.radians(a))] for a in range(0, 181, 15)]
            + [[xp - 2.4, 195.4 + DY], [xp - 1.3, 195.4 + DY], [xp - 1.3, 193.7 + DY], [xp - 1.9, 193.5 + DY]]
            + [[xp + 1.8 * math.cos(math.radians(a)), 193.4 + DY - 1.7 * math.sin(math.radians(a))] for a in range(165, 14, -15)]
            + [[xp + 1.9, 193.5 + DY], [xp + 1.3, 193.7 + DY], [xp + 1.3, 195.4 + DY], [xp + 2.4, 195.4 + DY]]
        ],
        RED,
        on=f"mixer.cue_{c}",
    )
    fx_ = float(S({3: 217.39, 1: 255.35, 2: 293.6, 4: 331.46}[c], 211.3, 7.5).x)
    say(str(c), fx_ - 1.3, 209.1 + DY, fx_ + 1.3, 213.2 + DY, snap=False)
    P.print(
        "printed_frame",
        [round(fx_ - 3.75, 2), round(207.38 + DY, 2), round(fx_ + 3.75, 2), round(214.88 + DY, 2)],
        "TOP",
        corner_r=1.3,
        line_mm=0.5,
        color=WHITE,
    )
    sx = {3: 217.6, 1: 255.54, 2: 293.6, 4: 331.4}[c]
    y0_ = 220.94 + DY
    st = (265.75 - 220.94) / 9
    for I, w_ in (((0, 2, 9), 0.7), ((1, 3, 4, 5, 6, 7, 8), 0.35)):
        P.print(
            "printed_lines",
            [round(sx - 12, 2), round(y0_ + I[0] * st - w_ / 2, 2), round(sx + 12, 2), round(y0_ + I[-1] * st + w_ / 2, 2)],
            "TOP",
            points=[
                [round(sx + a, 2), round(y0_ + st * i, 2), round(sx + b, 2), round(y0_ + st * i, 2)]
                for i in I
                for a, b in ((-12, -1.5), (1.5, 12))
            ],
            line_mm=w_,
            color=WHITE,
        )
say("MASTER", 269.4, 56.1, 279.9, 58.5)
for x, a in ((236.57, "START A"), (274.5, "CONTOUR"), (312.43, "START B")):
    say("CF", x - 1.0, 266.9, x + 1.95, 269.3)
    say(a, x - 5.0 if a != "CONTOUR" else x - 5.8, 270.4, x + 6.0 if a != "CONTOUR" else x + 6.5, 272.8, snap=False)
for x in (236.57, 312.43):
    say("OFF", x - 10.0, 276.3, x - 5.7, 278.6)
    say("ON", x + 5.8, 276.3, x + 9.1, 278.6)
ys = round(277.5 + DY, 2)
P.print(
    "printed_lines",
    [263.9, ys - 0.9, 267.8, ys + 0.9],
    "TOP",
    points=[
        [263.9, ys - 0.7, 265.0, ys - 0.7],
        [265.0, ys - 0.7, 267.7, ys + 0.8],
        [263.9, ys + 0.8, 266.6, ys - 0.7],
        [266.6, ys - 0.7, 267.7, ys - 0.7],
    ],
    line_mm=0.3,
    color=WHITE,
    note="sign: slow curve",
)
P.print(
    "printed_lines",
    [281.5, ys - 0.9, 285.4, ys + 0.9],
    "TOP",
    points=[[281.5, ys - 0.7, 285.3, ys - 0.7], [282.5, ys - 0.7, 281.6, ys + 0.8], [284.3, ys - 0.7, 285.3, ys + 0.8]],
    line_mm=0.3,
    color=WHITE,
    note="sign: sharp cut",
)
xl = dict(note="on the crossfader panel", level=0.1)
P.print(
    "printed_lines",
    [251.8, round(yx - 9.3, 2), 297.4, round(yx + 9.3, 2)],
    "TOP",
    points=[[x, round(yx + a, 2), x, round(yx + b, 2)] for x in (252.1, 297.13) for a, b in ((-9.3, -1.8), (1.9, 9.3))],
    line_mm=0.5,
    color=WHITE,
    **xl,
)
P.print(
    "printed_lines",
    [273.95, round(yx - 9.3, 2), 275.2, round(yx + 9.3, 2)],
    "TOP",
    points=[[274.56, round(yx + a, 2), 274.56, round(yx + b, 2)] for a, b in ((-9.3, -1.8), (1.9, 9.3))],
    line_mm=1.2,
    color=WHITE,
    **xl,
)


# rear, front, ends
def rear(t, x0, z0, x1, z1, **k):
    P.print("printed_text", [x0, z0, x1, z1], "RELEV", face="rear", text=t, size_mm=round(z1 - z0, 1), color=WHITE, **k)


for w_ in (
    ("POWER", 502.0, 25.6, 510.2, 27.7),
    ("12V DC, 2A", 485.8, 25.8, 495.5, 27.4),
    ("USB", 456.3, 22.9, 460.8, 24.9),
    ("INPUT", 430.5, 22.9, 437.5, 24.9),
    ("MIC", 403.4, 22.9, 407.6, 24.9),
    ("MASTER", 125.3, 23.0, 134.7, 25.1),
    ("BOOTH", 156.4, 23.0, 163.7, 25.1),
    ("BALANCED OUTPUT", 62.6, 27.1, 84.7, 29.2),
):
    rear(*w_)
for x in (441.4, 167.39, 137.49, 92.62):
    rear("R", round(x - 0.7, 2), 7.0 if x != 92.62 else 3.6, round(x + 0.5, 2), 8.8 if x != 92.62 else 5.4)
for x in (426.45, 152.44, 122.55, 54.78):
    rear("L", round(x - 0.6, 2), 7.0 if x != 54.78 else 3.6, round(x + 0.5, 2), 8.8 if x != 54.78 else 5.4)
rq = lambda a, b, c, d: [[a, b], [c, b], [c, d], [a, d]]
ringz = lambda x, z, r0, r1, a0, a1: [
    [x + r1 * math.cos(math.radians(a0 + (a1 - a0) * i / 20)), z + r1 * math.sin(math.radians(a0 + (a1 - a0) * i / 20))]
    for i in range(21)
] + [
    [x + r0 * math.cos(math.radians(a1 - (a1 - a0) * i / 20)), z + r0 * math.sin(math.radians(a1 - (a1 - a0) * i / 20))]
    for i in range(21)
]
P.print(
    "printed_icon",
    [485.6, 23.0, 495.2, 24.7],
    "RELEV",
    face="rear",
    icon="plug sign: minus, ring with a dot, plus",
    outlines=[
        R2(q)
        for q in (
            rq(494.0, 23.7, 495.2, 24.0),
            rq(491.3, 23.7, 494.0, 23.95),
            ringz(490.4, 23.85, 0.6, 0.85, 40, 320),
            ringz(490.4, 23.85, 0, 0.3, 0, 360),
            rq(486.9, 23.7, 490.2, 23.95),
            rq(485.6, 23.7, 486.8, 24.0),
            rq(486.05, 23.25, 486.35, 24.45),
        )
    ],
    color=WHITE,
)
for a, b, c, d, z in (
    (422.6, 430.0, 438.0, 445.2, 23.9),
    (118.6, 124.6, 135.4, 141.5, 24.0),
    (148.4, 155.7, 164.4, 171.4, 24.0),
    (46.0, 61.4, 85.9, 101.2, 28.2),
):
    P.print(
        "printed_path",
        [a, z - 2.7, b, z + 0.2],
        "RELEV",
        face="rear",
        points=[[a, z - 2.7], [a, z - 0.8], [a + 0.8, z], [b, z]],
        line_mm=0.35,
        color=WHITE,
    )
    P.print(
        "printed_path",
        [c, z - 2.7, d, z + 0.2],
        "RELEV",
        face="rear",
        points=[[c, z], [d - 0.8, z], [d, z - 0.8], [d, z - 2.7]],
        line_mm=0.35,
        color=WHITE,
    )


def front(t, x0, z0, x1, z1):
    P.print("printed_text", [x0, z0, x1, z1], "ELEV", face="front", text=t, size_mm=round(z1 - z0, 1), color=WHITE)


for w_ in (
    ("ON", 517.2, 27.8, 519.7, 29.6),
    ("OFF", 516.9, 14.1, 520.1, 15.8),
    ("CUE", 497.2, 12.9, 500.4, 14.4),
    ("PROGRAM", 504.2, 12.9, 512.3, 14.4),
    ("MIN", 527.7, 12.9, 530.9, 14.4),
    ("MAX", 536.1, 12.9, 539.9, 14.4),
):
    front(*w_)
P.print(
    "printed_icon",
    [33.8, 19.6, 39.1, 24.4],
    "ELEV",
    face="front",
    icon="headphones",
    outlines=[R2(q) for q in (ringz(36.45, 21.8, 2.1, 2.6, 0, 180), rq(33.85, 19.6, 35.1, 21.9), rq(37.8, 19.6, 39.05, 21.9))],
    color=WHITE,
)
P.brand([241.0, 14.0, 308.0, 27.6], "FRONT" if not II else "ANGLE", "maker logo in the middle of the front", face="front")
P.brand([111.5, 12.8, 206.2, 27.9], "SIDEL", "large maker logo on the left end", face="left")
P.brand([111.5, 12.8, 206.2, 27.9], "SIDER" if not II else "ANGLE2", "large maker logo on the right end", face="right")
P.brand([73.0, 34.7, 125.5, 43.8], "RELEV", "maker logo on the rear of the display housing", face="rear")
P.brand([424.0, 34.7, 477.0, 43.8], "RELEV", "maker logo on the rear of the display housing", face="rear")
if II:
    for f_ in ("left", "right"):
        for a, b in ((74.0, 110.5), (207.5, 244.0)):
            O = []
            u = a
            while u < b - 1:
                O.append(
                    [
                        [round(u, 2), 12.6],
                        [round(min(u + 0.9, b), 2), 12.6],
                        [round(min(u + 6.4, b), 2), 27.9],
                        [round(min(u + 5.5, b), 2), 27.9],
                    ]
                )
                u += 1.9
            P.print(
                "printed_icon",
                [a, 12.6, b, 27.9],
                "ANGLE2" if f_ == "right" else "ANGLE",
                face=f_,
                icon="slanting grey stripes beside the maker logo",
                outlines=O,
                color="#4a4c4f",
                note="length of the striped field read at an angle, 3 mm",
            )

# ---- spares ---------------------------------------------------------------------------------------------------------------
IP = "https://instrumentalparts.com/numark-spare-parts/all-numark-units-spare-parts/numark-nvii-spare-parts-nv-2-ii/"
for part, no, key_, shows in (
    ("fader_cap", "PT11106163", "CAPSHOP", "fader cap, white line on both short ends"),
    ("pitch_cap", "PT1110612401", "PITCHSHOP", "pitch slider cap"),
    ("fx_knob", "TWPT11106504", "FXSHOP", "knob of FX 1 to 3 and BEAT"),
    ("beat_knob", "TWPT11106504", "FXSHOP", "knob of FX 1 to 3 and BEAT"),
    ("filter_knob", "TWPT1110649801", "FILTSHOP", "FILTER knob, 18 mm"),
    ("knob", "TWPT11106502", "EQSHOP", "knob of GAIN, TREBLE, MID, BASS"),
    ("screen", "TFTVT043ALN05T0FT4", "LCDSHOP", "4.3 inch display"),
    ("front_knob", "BART-K00701", "MICSHOP", "small knob"),
    ("key_transport", "PT1110657403", "KEYSHOP", "set of SYNC, CUE and PLAY keys"),
    ("key_sync", "PT1110657403", "KEYSHOP", "set of SYNC, CUE and PLAY keys"),
    ("key_fx", "PT1110619507", "FX1SHOP", "FX 1 key"),
    ("jog_plate", "NP311MAR229", "WHEELSHOP", "wheel plate"),
    ("cable_hook", "MT1101878", "SCREWSHOP", "thumb screw"),
):
    P.spare(part, no, SPA + SHOP[key_][0], IP, shows + (", listed for the NV II" if not II else ""))
P.gaps = [
    "bottom: no picture of the underside was found on any page, shop or used listing (Yahoo Auctions, Marktplaats, Long & McQuade, reviews). The two blocks and the feet are known only from the front and rear elevation; screws, vents and labels of the underside are missing.",
    "No service manual or inside picture of this unit was found; one review photo shows the crossfader module on its own.",
    "The drawing from above is cut off on the right: the right deck was read on straight-on pictures and by mirroring the left deck.",
    "The guides draw the jog wheel with 22 flat facets; every photo of both units shows 27 grooves with a round lower end. The photos were used.",
    "Depth of the SHIFT dish, of the sunk fields and of the XLR sockets is not visible; the numbers are estimates.",
    "The published depth of 340 mm includes the rear sockets and the front knobs; the case itself is 319 mm deep.",
    "The straight-on picture was squared up with tools/rect.py before the flat check"
    + (
        " and the cameras: it was taken about 13 degrees off the vertical, which shortens the depth by 2.6 percent."
        if not II
        else " and the cameras; it was less than 1 mm off."
    ),
] + (
    [
        "left: no straight picture of the ends of the NV II was found; the ends were taken from the NV, the grey stripes from pictures at an angle.",
        "right: seen at an angle only.",
        "front: seen at an angle only; the front of the NV in the same case is drawn and photographed.",
        "inside: no picture was found; the crossfader module was seen on the NV.",
    ]
    if II
    else []
)
NEW = [
    "Display housing that leans 11 degrees toward the player and runs out to nothing at its front edge; end walls lean in 15 degrees.",
    "Jog wheel whose side leans in 33 degrees, with 27 grooves that have a round lower end.",
    "Saddle-shaped pitch cap: broad foot, hollow flanks, round crest.",
    "Tall fin-shaped fader caps with a white line on both short ends.",
    "Fluted knobs with a foot, a short cone and a spun metal disc on top.",
    "Translucent keys and pads: milky rim, black printed top.",
]
P.brief = dict(
    summary="Two-deck, four-channel controller in satin black with a gloss black mixer, two leaning displays and "
    + (
        "silver jog wheels with a black record-like plate, grey striped fields and red crescents beside the wheels."
        if II
        else "silver jog wheels with a brushed metal plate."
    ),
    start_from=(
        "The Numark NV build: same case and controls. Change: black jog plate, striped fields, crescents and SEARCH print, tick rings round FILTER, other words beside the displays."
        if II
        else "The Numark Mixtrack Pro 3 build for keys, pads and fader caps; the NV II is the same unit with another plate and print."
    ),
    new_shapes=NEW,
)
P.play = [
    "FX 1-3 and their knobs: effects; TOUCH FX on the left, FILTER ROLL on the right; BEAT sets the timing.",
    "BLEEP plays backward while held; SLIP keeps the track running below.",
    "SCRATCH: switches the jog between scratching and nudging. Jog: plate scratches, rim nudges.",
    "SYNC, CUE, PLAY: transport. SHIFT: second function in red print.",
    "CUES, AUTO, LOOP, SAMPLER, SLICER change what the eight pads do; PARAMETER ADJUST sets their length or bank.",
    "PITCH slider with PITCH BEND keys: tempo; the lamps beside it show which way to move after a deck change.",
    "DECK: switches this side to its second deck; the display shows it. SEL turns through the library"
    + (" and loads." if II else ", LOAD loads."),
    "GAIN, TREBLE, MID, BASS, FILTER, channel fader for each channel; A / OFF / B switch puts it on the crossfader.",
    "CF START, CF CONTOUR: crossfader start and curve. Front: headphone mix, split and volume.",
]
R = P.raw
for k, f in (
    ("ANGLE", "angle"),
    ("TOPANGLE", "topangle"),
    ("AWARD", "award"),
    ("ANGLE2", "angle2"),
    ("REAR", "rear"),
    ("SIDEL", "sidel"),
    ("FRONT", "front"),
    ("DET2", "det2"),
    ("DET1", "det1"),
    ("N1", "n1"),
):
    if os.path.exists(f"{R}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if os.path.exists(f"{R}/work/flat.json"):
    P.flat_file("ORTHO", "work/flat.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
