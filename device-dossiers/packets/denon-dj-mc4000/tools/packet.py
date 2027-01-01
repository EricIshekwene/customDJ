"""Denon DJ MC4000 packet. Run:  python3 packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("denon-dj-mc4000", raw=os.environ.get("RAW", "/home/user/raw/denon-dj-mc4000"), kit=KIT)
M = "manual/download_471780.pdf"
P.source("M4", M, page=4, title="User guide p.4: top view drawing", tag="drw", tol=0.3)
P.source("M6", M, page=6, title="User guide p.6: front view drawing", tag="drw", tol=0.2)
P.source("M7", M, page=7, title="User guide p.7: rear view drawing", tag="drw", tol=0.2)
P.source("M5", M, page=5, title="User guide p.5: what the top controls do")
P.source("M29", M, page=29, title="User guide p.29: specifications")
P.source("FLAT", "sera_denon-dj-mc4000-top-down-flat-xl.jpg", title="Maker render, straight-on top view, 1800 px")
P.source(
    "TOPANGLE",
    "sera_denon-dj-mc4000-top-down-angle-xl.jpg",
    title="Early maker render, three-quarter view with silver jog rims, 1800 px",
)
P.source("REAR", "sera_denon-dj-mc4000-reverse-xl.jpg", title="Maker render, rear view, 1800 px")
P.source("FEAT", "denondj_DenonDJ-img-MC4000Features.jpg", title="Maker render, three-quarter view, 1920 px")
P.source("HERO", "digitaldjtips_Denon-DJ-Angle.jpg", title="Maker render, three-quarter view, 1204 px")
P.source("EARLY", "audiofanzine_denon-dj-mc4000-231294.jpg", title="Early maker render, 3357 px (silver jogs, some other labels)")
P.source("METER", "digitaldjtips_Denon-DJ-MC4000-Metering.jpg", title="Maker close-up, level meter")
P.source("PADS", "digitaldjtips_Denon-DJ-MC4000-Pads.jpg", title="Maker close-up, pads")
P.source("SOCKETS", "digitaldjtips_Denon-MC4000-Rear.jpg", title="Rear sockets close-up")
P.source("UNDER", "yimg_i-img1200x900-17882443877210dz6zzb277182.jpg", title="Used unit, the whole underside, 1200 px")
P.source("REARU", "yimg_i-img900x1200-1793144700209347xsmu2c8.jpg", title="Used unit, three rear views")
P.source("FRONTU", "yimg_i-img900x1200-1793144700209355zzddye8.jpg", title="Used unit, three front views")
P.source(
    "ENDS",
    "yimg_i-img900x1200-1793144700209340lbmuc08.jpg",
    title="Used unit, left end (top picture) and right end (bottom picture)",
)
P.source("KNOBU", "yimg_i-img900x1200-1793144700209369hhigtw8.jpg", title="Used unit, knobs, keys and screws close up")
P.source("LIT", "yimg_i-img1200x900-17882443881605csfnle2838.jpg", title="Used unit, switched on, from above")
P.source("TOPU", "yimg_i-img1200x900-17882443879940x1uj1u954.jpg", title="Used unit, from above, off")
P.source("LITV", "ytimg_maxres2.jpg", title="Video still, real unit running, whole top with lit keys, 1280 px")
P.source("INSIDE", "squarespace-cdn_MC4000_inside_djkanoya_crossfader.webp", title="Inside, opened from below, 2500 px")
P.source("SKNOB", "bigcommerce_100-JC06-2634A__13112.1550566794.jpg", title="Spare part 100-JC06-2634A, rotary knob")
P.source("SENC", "bigcommerce_100-7000-2736V__82009.1550566683.jpg", title="Spare part 100-7000-2736V, encoder knob")
P.source("SPITCH", "bigcommerce_knob-pitch-denon-dj-3__57930.1544684409.jpg", title="Spare part 100-7K-3215, pitch fader cap")
P.source("SCAP", "bigcommerce_100-22-2824__86745.1648483803.jpg", title="Spare part 100-22-2824, fader cap")
P.source(
    "SKEYS",
    "bigcommerce_604-JC06-660__94676.1567174290.jpg",
    title="Spare part 604-JC06-660, hot cue and transport keys in one moulding",
)
P.source("SCUE", "bigcommerce_button-small-cue-denon-dj-1__32175.1544684410.jpg", title="Spare part 100-7KC-2909, small CUE key")
P.source(
    "SHOPX",
    "bigcommerce_crossfader-x-fader-denon-mc4000-other-etc-2__09992.1544686718.png",
    title="Spare part 704-MC4K-B173, crossfader",
)
T, F, R = P.drawing("work/top2.json", "M4"), P.drawing("work/front2.json", "M6"), P.drawing("work/rear2.json", "M7")
S = P.drawing("work/screws.json", "FLAT")


def N(x, y, w, tol=1.2, V=T):
    """the drawn shape of that width nearest to a place"""
    best = min(
        (q for q in V.F if abs(V[q].w - w) < 0.12 and abs(V[q].x - x) < tol and abs(V[q].y - y) < tol),
        key=lambda q: abs(V[q].x - x) + abs(V[q].y - y),
        default=None,
    )
    if best is None:
        raise SystemExit(f"no shape {w} wide at {x}, {y}")
    return V[best]


f_ = lambda v: round(float(v), 2)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D, H, FOOT = (
    pub(505, "M29", "manual p.29; the drawings are scaled to it"),
    drw(284.67, "M4", "body outline, scaled to the published width"),
    drw(47.6, "M6", "top face"),
    drw(2.5, "M6", "flat underside; the rubber itself is 1.5 high in a raised frame"),
)
DX, PX = float(T["F144"].x) - 116.788, float(T["F1938"].x) - float(
    T["F1932"].x
)  # right jog minus left jog; right pitch strip minus left
P.identity = dict(
    brand="Denon DJ",
    model="MC4000",
    maker="inMusic Brands",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2015, "M29", "manual dated December 2015"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(2.0, "KNOBU", "corner of the end cheek from above", 0.8),
    published=dict(
        width_mm=pub(505, "M29"),
        depth_mm=pub(312, "M29", "includes the front knobs and the cable hook at the rear"),
        height_mm=pub(69, "M29", "desk to knob top"),
        weight_kg=pub(4.06, "M29"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=drw(69.2, "M6", "tip of the knob pointer"),
        end_cut=dict(
            run_mm=drw(42.2, "M7", "rear wall corner"),
            rise_mm=drw(13.5, "M7", "rear wall corner"),
            note="below z 16 both ends and the front run inward to the flat underside; the rear wall goes straight down",
        ),
        front_cut=dict(
            run_mm=photo(43.6, "UNDER", "front edge of the flat field, solved camera", 1.5),
            rise_mm=drw(13.6, "M6", "z 2.5 to 16.1"),
        ),
        end_lean=dict(run_mm=drw(1.47, "M6", "top narrower on each side"), from_z=17.47, to_z=47.6),
    ),
    feet=dict(count=4, w_mm=47.6, d_mm=33.1, note="four flat rectangular rubber pads, each in a raised frame"),
    engine=dict(
        body_color="#121213",
        face_color="#141415",
        top_color="#19191a",
        legend_color="#e4e4e4",
        legend_dim_color="#a9a9a9",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[3.8, 183.5], finish="matt black"),
        dict(id="mixer", x=[183.5, 321.5], finish="matt black with a smooth field"),
        dict(id="deck_right", x=[321.5, 501.2], finish="matt black"),
    ],
    seams=[dict(x=3.77), dict(x=501.23)],
)
P.materials = [
    dict(
        part="top plate, front and rear wall",
        material="painted sheet metal (est)",
        finish="fine matt black paint",
        color="#19191a",
        src="KNOBU",
    ),
    dict(
        part="end cheeks",
        material="painted metal or plastic (not known)",
        finish="matt black, one large light grey lettering on each",
        color="#141415",
        src="ENDS",
    ),
    dict(part="bottom tub", material="ABS (est)", finish="smooth matt black", color="#121213", src="UNDER"),
    dict(part="jog rim", material="plastic", finish="silver paint with a turned look", color="#b4b4b2", src="ENDS"),
]
P.specs = dict(
    power="DC 5 V 3 A adapter (9.5 W) or USB",
    audio="24 bit, 44.1 or 48 kHz",
    weight_kg=4.06,
    jog="touch top",
    pads="4 hot cue keys per deck and 4 sampler keys, not velocity sensitive (est)",
    software="Serato DJ",
)
P.io = [
    dict(panel="rear", what="MIC 1, XLR/6.35 mm combo socket", count=1),
    dict(panel="rear", what="MIC 2, 6.35 mm jack", count=1),
    dict(panel="rear", what="AUX in, RCA pair", count=1),
    dict(panel="rear", what="MASTER OUT unbalanced, RCA pair, with stereo/mono switch", count=1),
    dict(panel="rear", what="MASTER OUT balanced, XLR male", count=2),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm jack", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="POWER switch, DC 5 V inlet, cable hook, security slot", count=1),
    dict(panel="front", what="PHONES, 3.5 mm and 6.35 mm", count=2),
]
P.check("front knob tip to cable hook: whole depth", 299.76 + 11.84, 312, "M29", 0.5)
P.check("desk to the tip of the knob pointer", 69.2, 69, "M29", 0.6)
P.check("depth of the top face on the straight-on render against the drawing", 284.86, 284.67, "FLAT", 0.5)
P.check("height of the rear wall: rear render against the drawing", 45.6, 45.1, "REAR", 1.5)

# ---- case pieces -----------------------------------------------------------------------------------------------------------
W_, D_, H_ = 505.0, 284.67, 47.6
CH = [[42.2, 2.5], [462.8, 2.5], [501.43, 14.89], [501.43, 45.6], [3.57, 45.6], [3.57, 14.89]]
P.part(
    "upper_case",
    "Folded case: front wall and rear wall under the top plate",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        pocket_w=est(490, "hollow case, so that slots and wells have depth", 5),
        pocket_d=est(274, "the same", 5),
        pocket_depth=est(9, "the same; the real case is hollow all the way down", 5),
        front_wall_bottom_z=drw(17.2, "M6", "lower edge of the front wall"),
        front_edge_r=drw(2.0, "M6", "line at z 45.6, the bend between top and wall", 0.4),
        rear_wall_bottom_z=FOOT,
        rear_corner_run=drw(42.2, "M7", "cut corner"),
        rear_corner_rise=drw(13.5, "M7", "cut corner"),
        wall_width=drw(497.9, "M6", "x 3.57 to 501.43"),
    ),
    profile=dict(
        what="front view between the end cheeks, and the end view: the front wall ends at z 17.2, the rear wall goes down to z 2.5; heights above the desk",
        pts=CH,
        side=[[0, 2.5], [0, 45.6], [D_, 45.6], [D_, 17.2], [2, 17.2], [2, 2.5]],
        c="drw",
        src="M7+M6",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="painted sheet metal (est)",
    colour="#19191a",
    finish="fine matt black paint",
    detail=[
        "Top plate, front wall and rear wall look like one folded sheet: the edges at the front and rear are rounded, about 2 mm, and have no joint.",
        "The rear wall is the full height, 2.5 to 47.6 mm, and its lower corners are cut away.",
        "The front wall ends at 17.2 mm; a dark joint about 1 mm high follows, then the bottom tub.",
    ],
    refs=[("M6", "front wall and joint"), ("M7", "rear wall outline"), ("FRONTU", "front wall"), ("REARU", "rear wall")],
    build=[
        "Pull both outlines and keep what they share.",
        "Round the upper front and rear edge 2 mm.",
        "Cut every socket opening.",
    ],
    unknown=["thickness of the sheet", "on used photos the lower rear edge looks 1 to 2 mm further in than the drawing shows"],
)
P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(w=drw(497.46, "M6", "x 3.77 to 501.23"), d=D, h=est(2.0, "the opening edges look 1.5 to 2 mm deep", 0.7)),
    dims=dict(
        front_and_rear_edge_r=drw(2.0, "M6", "line at z 45.6", 0.4),
        joint_w=photo(0.4, "KNOBU", "fine dark joint to the end cheeks", 0.2),
    ),
    look=dict(type="plate"),
    material="painted sheet metal (est)",
    colour="#19191a",
    finish="fine matt black paint; three smooth, slightly glossy fields",
    detail=[
        "19 countersunk hexagon-socket screws in flat round seats.",
        "Three smooth fields: FX 1, FX 2 and the middle of the mixer.",
        "The keys sit in openings 0.5 mm larger all round.",
    ],
    refs=[
        ("M4", "outline and every opening"),
        ("FLAT", "print and fields"),
        ("KNOBU", "paint, screw and joint at the end cheek"),
    ],
    build=["Flat plate with rounded front and rear edges.", "Cut the openings from assembly.json."],
    unknown=["true thickness"],
)
P.part(
    "end_cheek",
    "End cheek",
    "panel",
    dict(w=drw(3.8, "M6", "x 0 to 3.77"), d=D, h=drw(30.4, "M6", "z 17.2 to 47.6")),
    dims=dict(
        lean=drw(1.47, "M6", "the top stands 1.47 mm further in"), upper_edge_bevel=photo(0.6, "KNOBU", "narrow bright edge", 0.3)
    ),
    profile=dict(
        what="front view of the left cheek; the right one is its mirror image; heights from its lower edge",
        c="drw",
        src="M6",
        tol=0.2,
        solids=[dict(pts=[[-1.9, 0.27], [-0.43, 28.4], [-0.43, 30.4], [1.87, 30.4], [1.67, 0], [-1.8, 0]], d=D_)],
    ),
    look=dict(type="plate"),
    material="not known, painted",
    colour="#141415",
    finish="matt black",
    detail=[
        "Leans in 3 degrees toward the top.",
        "Large light grey lettering, 140 mm long: leave blank.",
        "No screw is visible from outside.",
    ],
    refs=[("M6", "both ends from the front"), ("ENDS", "both ends of a used unit"), ("TOPANGLE", "left end")],
    build=["Pull the outline along the depth.", "Mirror it for the right end."],
    unknown=["material", "how it is fixed"],
)
tub = [[-210.3, 0], [210.3, 0], [250.3, 13.6], [-250.3, 13.6]]
P.part(
    "bottom_tub",
    "Bottom tub with three sloping sides",
    "panel",
    dict(
        w=drw(500.6, "M6", "upper edge"),
        d=photo(280.4, "UNDER", "joint line round the underside", 1.0),
        h=drw(14.7, "M6", "z 2.5 to 17.2"),
    ),
    dims=dict(
        flat_w=drw(420.6, "M7", "x 42.2 to 462.8"),
        flat_d=photo(239.1, "UNDER", "rear joint to the front edge of the flat field", 1.5),
        slope_run_ends=drw(40.0, "M6", "each end"),
        slope_run_front=photo(41.3, "UNDER", "front", 1.5),
        slope_rise=drw(13.6, "M6", "z 2.5 to 16.1"),
        joint_inset=photo(2.2, "UNDER", "joint line inside the outer edge", 0.5),
        label_field=[photo(v, "UNDER", "rating label, x0 y0 x1 y1 as on the top", 1.0) for v in (168.8, 52.8, 324.1, 81.3)],
        serial_label=[photo(v, "UNDER", "white bar code label", 1.0) for v in (217.7, 84.9, 282.0, 99.4)],
    ),
    profile=dict(
        what="flat underside, both ends and the front rise to the joint; heights from the flat underside",
        c="photo",
        src="UNDER+M6",
        tol=1.0,
        solids=[
            dict(pts=tub, d=280.4),
            dict(side=[[99, -0.02], [142, 13.62], [142, -5], [99, -5]], w=520, cut=True),
            dict(box=[499, 279, 1.1], at=[0, 0, 13.5], colour="#050505"),
        ]
        + [
            dict(box=[27.4, 20, 0.5], r=3.5, at=[-0.2, -0.3, -0.4]),
            dict(cyl=[11, 0.8], at=[-0.4, -0.5, -0.75], colour="#1c1c1d"),
        ],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#121213",
    finish="smooth matt black",
    detail=[
        "Flat field 421 x 239 mm; from it the front and both ends rise in straight slopes that meet in sharp diagonal lines.",
        "12 screws in flat round seats, 7 mm wide.",
        "A round knob-like boss in a rounded frame 27 x 20 mm sits in the middle; from its place and look the fifth foot or a clip for a stand.",
        "Rating label behind the middle: maker lettering, leave blank. White serial label under it.",
        "No vents.",
    ],
    refs=[
        ("UNDER", "whole underside"),
        ("M6", "slopes from the front"),
        ("INSIDE", "the tub from inside with its ribs and screw posts, lying behind the open unit"),
    ],
    build=[
        "Prism from the front outline, cut the front slope.",
        "Set the dark joint strip on it.",
        "Add frame and boss in the middle.",
    ],
    unknown=["how high the middle boss stands", "ribs inside"],
)
P.part(
    "foot",
    "Rubber pad",
    "foot",
    dict(
        w=drw(47.6, "M6", "x 56.67 to 104.28"),
        d=photo(33.1, "UNDER", "mean of 33.7 and 32.5", 1.0),
        h=drw(1.6, "M6", "rubber from the desk to the frame"),
    ),
    look=dict(type="foot"),
    dims=dict(corner_r=photo(1.5, "UNDER", "corners", 0.5)),
    material="rubber",
    colour="#1d1d1e",
    finish="matt, fine grain",
    refs=[("M6", "two pads across"), ("UNDER", "all four")],
    build=["Thin rounded block."],
    detail=["Flat, no hollow, no screw."],
)
P.part(
    "foot_frame",
    "Raised frame round a rubber pad",
    "panel",
    dict(
        w=drw(53.4, "M6", "x 53.8 to 107.2"), d=photo(37.8, "UNDER", "mean of 36 and 38", 1.2), h=drw(1.0, "M6", "z 1.5 to 2.5")
    ),
    look=dict(type="plate"),
    dims=dict(corner_r=photo(1.5, "UNDER", "corners", 0.5), bevel=est(0.6, "its sides catch the light", 0.3)),
    material="part of the tub",
    colour="#121213",
    finish="as the tub",
    refs=[("UNDER", "bright bevelled rim round each pad"), ("M6", "frame under the pads")],
    build=["Low rounded block with bevelled sides under each pad."],
)
P.part(
    "top_screw",
    "Countersunk hexagon-socket screw",
    "screw",
    dict(dia=S["s2"].w, h=est(1.0, "the head lies level with the plate", 0.5)),
    dims=dict(head_dia=photo(5.4, "FLAT", "inner circle", 0.3), socket_w=photo(2.0, "KNOBU", "hexagon hole", 0.4)),
    profile=dict(
        what="head in its seat, level with the plate",
        c="photo",
        src="FLAT+KNOBU",
        tol=0.3,
        solids=[
            dict(cyl=[7.24, 0.12]),
            dict(cyl=[5.4, 0.12], at=[0, 0, 0.08], colour="#161617"),
            dict(cyl=[2.1, 0.3], at=[0, 0, 0.06], colour="#020202"),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#0c0c0d",
    finish="black; the paint wears off to bright steel",
    refs=[("KNOBU", "screw at the rear right corner"), ("FLAT", "all 19")],
    build=["Flat disc level with the plate, inner head 5.4 mm, hexagon hole 2 mm."],
    unknown=["thread"],
)
P.part(
    "case_screw",
    "Case screw with cross recess",
    "screw",
    dict(dia=photo(6.4, "REAR", "20 px at 3.16 px per mm", 0.4), h=est(1.6, "low pan head", 0.5)),
    dims=dict(cross_w=photo(3.0, "REAR", "cross recess", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#0e0e0f",
    finish="black",
    refs=[("REAR", "screws of the rear wall"), ("REARU", "the same on a used unit"), ("UNDER", "12 screws of the underside")],
    build=["Low round head with a cross recess."],
    unknown=["thread"],
)
P.part(
    "rca_screw",
    "Screw of a socket block",
    "screw",
    dict(dia=photo(4.4, "REAR", "14 px at 3.16 px per mm", 0.4), h=est(1.6, "low pan head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#0e0e0f",
    finish="black",
    refs=[("REAR", "beside both phono blocks and above USB"), ("REARU", "the same on a used unit")],
    build=["Low round head with a cross recess."],
    unknown=["thread"],
)


# ---- knobs ---------------------------------------------------------------------------------------------------------------
def flutes(n, r, w, z0, z1):
    return [
        dict(
            box=[w, 2, z1 - z0],
            r=0.3,
            at=[f_((r + 1) * math.sin(math.radians(a))), f_(-(r + 1) * math.cos(math.radians(a))), z0],
            turn=a,
            cut=True,
        )
        for a in [360 / n * i for i in range(n)]
    ]


def knob(id, name, rz, n, rf, wf, zf, ptr, size, dims, refs, **kw):
    s = [dict(rz=rz)] + flutes(n, rf, wf, *zf)
    if ptr:
        w, r0, r1, zt, zb = ptr
        s += [
            dict(box=[w, r1 - r0, 0.5], at=[0, -(r0 + r1) / 2, zt - 0.5], colour="#f0f0f0"),
            dict(box=[w, 0.5, zt - zb - 0.3], at=[0, -(r1 - 0.05), zb], colour="#f0f0f0"),
        ]
    P.part(
        id,
        name,
        kw.pop("kind", "knob"),
        size,
        dims=dims,
        profile=dict(
            what="turned body with flutes and pointer; heights from the top face",
            c="drw",
            src=kw.pop("src", "M6+M4"),
            tol=0.2,
            solids=s,
        ),
        refs=refs,
        material="plastic with a soft matt skin",
        colour="#0d0d0e",
        finish="matt black",
        **kw,
    )


RS = [
    [0, 0],
    [3, 0],
    [3, 1.11],
    [6.8, 1.11],
    [6.8, 2.2],
    [6.4, 2.61],
    [5.55, 2.61],
    [5.4, 19.24],
    [5.05, 20.0],
    [4.04, 20.7],
    [0, 21.0],
]
knob(
    "knob",
    "Rotary knob with white pointer",
    RS,
    12,
    4.95,
    1.2,
    (2.7, 19.4),
    (1.0, 1.8, 5.55, 21.4, 2.6),
    dict(
        dia=drw(11.1, "M6", "body at its foot"),
        skirt_dia=drw(13.6, "M6", "collar"),
        h=drw(21.1, "M6", "z 47.6 to 68.7"),
        top_dia=drw(8.08, "M6", "flat top"),
    ),
    dict(
        collar_h=drw(1.5, "M6", "z 48.71 to 50.21"),
        knob_underside_above_panel=drw(1.11, "M6", "z 48.71"),
        body_dia_top=drw(10.67, "M6", "at z 66.84"),
        pointer_w=drw(1.0, "M4", "F1842.w"),
        pointer_len=drw(4.2, "M4", "F1842.h, on the top"),
        pointer_rises_above_cap=drw(0.4, "M6", "z 69.1", 0.2),
        flute_count=drw(12, "M4", "outline counted", 0),
        flute_pitch_deg=drw(30, "M4", "outline", 1),
        flute_depth=drw(0.55, "M4", "F1840: radius 5.36 to 4.76"),
        shaft_dia=drw(6.0, "M6", "shaft below the collar", 0.3),
    ),
    [("M6", "side view"), ("M4", "plan"), ("SKNOB", "the spare part itself"), ("KNOBU", "close up on a used unit")],
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#101011", body_color="#0d0d0e", ribs=12),
    detail=[
        "12 round flutes between the collar and the rounded top edge.",
        "White pointer rib: from near the middle of the top, over the edge, down to the collar.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M4", "first and last dot at 210 and 150 degrees", 4)),
    mount="push fit on a 6 mm shaft",
    build=["Turn the profile.", "Cut 12 flutes.", "Add the pointer rib."],
    unknown=["bore"],
)
RL = [
    [0, 0],
    [4, 0],
    [4, 1.11],
    [8.35, 1.11],
    [8.35, 2.2],
    [7.9, 2.61],
    [7.09, 2.61],
    [6.6, 13.1],
    [6.3, 18.4],
    [5.66, 19.54],
    [4.6, 20.8],
    [0, 21.05],
]
knob(
    "knob_large",
    "Large rotary knob (FILTER, SAMPLER)",
    RL,
    12,
    6.45,
    1.4,
    (2.7, 18.6),
    (1.2, 2.2, 7.0, 21.4, 2.6),
    dict(
        dia=drw(14.1, "M4", "F2066.w"),
        skirt_dia=drw(16.6, "M4", "F4224.w"),
        h=drw(21.05, "M6", "z 47.6 to 68.65"),
        top_dia=drw(9.23, "M4", "F2068.w"),
    ),
    dict(
        collar_h=drw(1.5, "M6", "z 48.71 to 50.21"),
        knob_underside_above_panel=drw(1.11, "M6", "z 48.71"),
        pointer_w=drw(1.2, "M4", "F2069.w"),
        pointer_len=drw(5.6, "M4", "F2069.h, on the top"),
        flute_count=drw(12, "M4", "outline counted", 0),
        flute_depth=drw(0.58, "M4", "F2066: radius 7.09 to 6.51"),
    ),
    [("M6", "side view"), ("M4", "plan"), ("KNOBU", "SAMPLER and FILTER knobs")],
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#101011", body_color="#0d0d0e", ribs=12),
    detail=["The same shape as the small knob, 27 % wider and equally high.", "12 flutes, white pointer rib."],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M4", "first and last dot", 4)),
    build=["Turn the profile.", "Cut 12 flutes.", "Add the pointer rib."],
    unknown=["bore"],
)
RE = [[0, 0], [3, 0], [3, 1.11], [7.0, 1.11], [6.95, 3.11], [6.6, 13.14], [6.3, 13.7], [5.68, 14.11], [0, 14.11]]
knob(
    "encoder_knob",
    "Encoder knob (BEATS, library)",
    RE,
    18,
    6.0,
    1.0,
    (3.0, 13.2),
    None,
    dict(dia=T["F2256"].w, h=drw(14.11, "M7", "z 47.6 to 61.71")),
    dict(
        top_dia=drw(11.37, "M7", "line at z 61.7"),
        dia_at_top_edge=drw(13.2, "M7", "at z 60.74"),
        flute_count=drw(18, "M4", "F1911 to F1928", 0),
        flute_z0=drw(3.1, "M7", "z 50.71"),
        flute_z1=drw(13.1, "M7", "z 60.74"),
    ),
    [("M7", "side view"), ("M4", "plan"), ("SENC", "the spare part itself")],
    kind="encoder",
    src="M7+M4",
    look=dict(type="encoder", style="encoder_small fluted", cap_color="#101011", ribs=18),
    detail=["18 flutes, no pointer, slightly hollow top."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    build=["Turn the profile.", "Cut 18 flutes."],
    unknown=["detents per turn"],
)
RF = [[0, 0], [5.9, 0], [5.9, 0.9], [8.3, 0.9], [8.3, 3.2], [6.97, 3.9], [5.75, 4.9], [5.3, 13.4], [4.53, 15.1], [0, 15.1]]
s_ = (
    [dict(rz=RF)]
    + flutes(12, 5.0, 1.0, 4.6, 13.6)
    + [
        dict(box=[1.2, 5.6, 0.5], at=[0, -2.2 - 0.6, 14.95], colour="#f0f0f0"),
        dict(box=[1.2, 0.5, 9], at=[0, -5.5, 5.5], colour="#f0f0f0"),
    ]
)
P.part(
    "front_knob",
    "Front panel knob with collar",
    "knob",
    dict(dia=F["F1636"].w, protrude=drw(15.1, "M4", "y 284.67 to 299.76")),
    dims=dict(
        collar_protrude=drw(3.2, "M4", "y 285.6 to 287.9"),
        body_dia=F["F1637"].w,
        top_dia=F["F1638"].w,
        ring_dia=F["F1639"].w,
        pointer_w=F["F1640"].w,
        pointer_len=F["F1640"].h,
        flute_count=photo(12, "FRONTU", "looks the same as the top knob", 0),
    ),
    profile=dict(what="turned body, heights out of the front wall", c="drw", src="M4+M6", tol=0.3, solids=s_),
    look=dict(type="knob", style="knob_pointer fluted", body_color="#0d0d0e", ribs=12),
    material="plastic with a soft matt skin",
    colour="#0d0d0e",
    finish="matt black, white pointer",
    motion=dict(kind="rotate", axis="y", range_deg=drw(300, "M6", "first and last dot", 4)),
    refs=[("M6", "from the front"), ("M4", "from above, in front of the case"), ("FRONTU", "seven knobs on a used unit")],
    build=["Turn the profile.", "Cut 12 flutes.", "Add the pointer rib."],
    detail=["Wide collar 16.6 mm close to the wall."],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
OFF = "Off, the rim is milky light grey (about #b9bcbe) and the top black with light grey lettering; the colour comes only from the light."
KH = drw(2.0, "M6", "z 47.6 to 49.6, line over the key row")


def key(id, name, o, k, top, colour, light, refs, h=KH, kind="button", **kw):
    a, b = o, k
    P.part(
        id,
        name,
        kind,
        dict(w=b.w, d=b.h, h=h, corner_r=drw(0.6, "M4", "drawn corner", 0.3)),
        dims=dict(
            opening_w=a.w,
            opening_d=a.h,
            opening_corner_r=drw(1.0, "M4", "drawn corner", 0.3),
            top_print_w=top.w,
            top_print_d=top.h,
            top_bevel=est(0.4, "the edge catches a fine light line", 0.2),
        ),
        look=dict(
            type="performance_pad" if kind == "pad" else "button",
            style="framed pad_rgb" if kind == "pad" else "framed",
            hole=dict(w=plain(a.w), d=plain(a.h)),
            light=light,
            photo_color=light,
        ),
        colour=colour,
        finish="milky rim, gloss black printed top",
        material="milky translucent plastic with a printed top",
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        light=dict(colour=light, where="rim and lettering; the printed top stays dark"),
        refs=refs,
        detail=[OFF] + kw.pop("detail", []),
        build=[
            "Rounded box with a small top bevel.",
            "Black printed field on the top, 1.1 mm inside the edge.",
            "Cut the opening 0.5 mm larger all round.",
        ],
        **kw,
    )


BLUE, WHITE, ORANGE, RED, GREEN = "#39b4f5", "#f4f4f4", "#ff8a1e", "#ff2a2a", "#7ed63a"
MILK = "#b9bcbe rim, #0c0c0d top"
key(
    "key_fx",
    "FX key (ON, TAP)",
    T["F2204"],
    T["F2205"],
    T["F3915"],
    MILK,
    BLUE,
    [("M4", "plan"), ("FLAT", "lit blue"), ("TOPU", "off")],
)
key(
    "key_loop",
    "Loop key",
    T["F1836"],
    T["F2045"],
    T["F3931"],
    MILK,
    WHITE,
    [("M4", "plan"), ("FLAT", "lit white"), ("TOPU", "off"), ("LITV", "X 1/2 and X 2 lit white, RELOOP off")],
)
key(
    "key_browse",
    "BACK and LOAD PREP key",
    T["F2233"],
    T["F2235"],
    T["F4021"],
    MILK,
    ORANGE,
    [("M4", "plan"), ("FLAT", "lit orange"), ("TOPU", "off")],
)
key(
    "pad_hotcue",
    "Hot cue key",
    T["F2155"],
    T["F2156"],
    T["F3940"],
    MILK,
    BLUE,
    [
        ("M4", "plan"),
        ("PADS", "close up"),
        ("LITV", "three keys lit blue on a running unit"),
        ("SKEYS", "the spare part: eight keys in one moulding"),
    ],
    kind="pad",
)
SK = "#b9bcbe rim, #0c0c0d top"
for i, t, c in (("shift", "SHIFT", WHITE), ("sync", "SYNC", BLUE), ("cue", "CUE", RED), ("play", "Play / pause", GREEN)):
    key(
        f"key_{i}",
        f"{t} key",
        T["F2153"],
        T["F2154"],
        T["F3953"],
        SK,
        c,
        [("M4", "plan"), ("FLAT", "lit"), ("SKEYS", "the spare part: eight keys in one moulding")]
        + ([("LITV", "lit in this colour on a running unit")] if i != "sync" else [("LITV", "off, beside the lit keys")]),
    )
smp = N(238.01, 0, 24.16, tol=0) if False else None
SP = [
    N(238.0, 84.6, 23.985, tol=3),
    N(267.0, 84.6, 23.985, tol=3),
    N(238.0, 104.6, 23.985, tol=4),
    N(267.0, 104.6, 23.985, tol=4),
]


class Q:  # a shape made a little larger or smaller than a drawn one
    def __init__(s, q, g):
        s.x, s.y, s.w, s.h = q.x, q.y, q.w + g, q.h + g


key(
    "pad_sampler",
    "Sampler key",
    Q(SP[0], 0.18),
    Q(SP[0], -0.82),
    T["F4013"],
    MILK,
    WHITE,
    [("M4", "plan"), ("PADS", "close up"), ("FLAT", "lit white")],
    kind="pad",
)
key(
    "key_cue_mixer",
    "Headphone CUE key",
    T["F1889"],
    T["F1890"],
    T["F4100"],
    MILK,
    ORANGE,
    [("M4", "plan"), ("SCUE", "the spare part itself"), ("KNOBU", "key close up, off")],
    h=photo(2.0, "KNOBU", "as high as the sampler keys beside it", 0.4),
)


def rkey(id, name, o, k, top, h, light, refs, colour=MILK, **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=k.w, h=h),
        dims=dict(opening_dia=o.w, top_print_dia=top, top_bevel=est(0.3, "drawn as two close lines", 0.2)),
        look=dict(
            dict(type="button", style="round_icon" if light else "rubber", hole_dia=plain(o.w)),
            **({"light": light} if light else {"cap_color": "#141415"}),
        ),
        colour=colour,
        finish="milky rim, black printed top" if light else "satin black",
        material="milky translucent plastic with a printed top" if light else "black plastic",
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        light=dict(colour=light, where="rim and lettering; the printed top stays dark") if light else None,
        refs=refs,
        detail=([OFF] if light else []) + kw.pop("detail", []),
        build=["Low cylinder with a small bevel.", "Round opening 0.35 mm larger all round."] + kw.pop("build", []),
        **kw,
    )


RH = drw(1.6, "M6", "z 47.6 to 49.0 and 49.25", 0.3)
rkey(
    "key_round_amber",
    "Small round key (ECHO, TALK OVER, KEY LOCK)",
    T["F1832"],
    T["F2063"],
    T["F4096"].w,
    RH,
    "#ffb01e",
    [("M4", "plan"), ("FLAT", "lit amber"), ("ENDS", "off, from the side")],
)
rkey(
    "key_load",
    "LOAD key",
    T["F2183"],
    T["F2201"],
    T["F4041"].w,
    RH,
    ORANGE,
    [("M4", "plan"), ("FLAT", "lit orange"), ("TOPU", "off")],
)
dark = photo(8.6, "FLAT", "dark disc inside the lit rim", 0.3)
rkey(
    "key_vinyl",
    "VINYL key",
    T["F2171"],
    T["F2173"],
    dark,
    RH,
    RED,
    [("M4", "plan"), ("FLAT", "lit red"), ("ENDS", "off, from the side")],
)
rkey(
    "key_padmode",
    "PAD MODE key",
    T["F2172"],
    T["F2174"],
    dark,
    RH,
    BLUE,
    [("M4", "plan"), ("FLAT", "lit blue"), ("ENDS", "off, from the side")],
)
rkey(
    "key_bend",
    "PITCH BEND key",
    T["F1931"],
    T["F1932"],
    photo(7.6, "FLAT", "flat top", 0.3),
    RH,
    None,
    [("M4", "plan"), ("ENDS", "both keys in their well"), ("FLAT", "from above")],
    colour="#141415",
    detail=["Unlit, black, white sign on the top.", "It stands in the well: the side is visible 2.7 mm below the plate."],
    profile=dict(
        what="turned body; heights from the top plate, below zero it stands in the well",
        c="photo",
        src="FEAT+M4",
        tol=0.4,
        rz=[[0, -2.5], [4.08, -2.5], [4.08, 1.3], [3.8, 1.6], [0, 1.6]],
    ),
)
WD = photo(2.7, "FEAT", "the keys go down 2.7 mm below the plate on the solved render", 0.5)
pill = lambda w, d, n=12: [
    [f_(sx * (w - d) / 2 + d / 2 * math.cos(math.radians(a))), f_(d / 2 * math.sin(math.radians(a)))]
    for sx, a0 in ((1, -90), (-1, 90))
    for a in [a0 + 180 / n * k for k in range(n + 1)]
]
P.part(
    "bend_well",
    "Pill-shaped well of the two PITCH BEND keys",
    "bezel",
    dict(w=T["F1930"].w, d=T["F1930"].h, h=WD),
    dims=dict(
        opening_w=T["F1837"].w,
        opening_d=T["F1837"].h,
        opening_corner_r=drw(7.2, "M4", "half round ends", 0.1),
        edge_bevel=drw(0.5, "M4", "two outlines 0.5 mm apart"),
    ),
    profile=dict(
        what="tub with a flat floor; heights from its floor, the upper edge is level with the top plate",
        c="photo",
        src="FEAT+M4",
        tol=0.5,
        solids=[dict(xy=pill(27.4, 14.4), h=2.7), dict(xy=pill(26.46, 13.47), h=9, at=[0, 0, 0.2], cut=True)],
    ),
    look=dict(type="bezel"),
    material="same as the top plate",
    colour="#101011",
    finish="satin black",
    refs=[("M4", "two outlines, 0.5 mm apart"), ("FEAT", "depth, floor and edge"), ("ENDS", "well on a used unit")],
    build=[
        "Pill-shaped opening in the top plate, tub 2.7 mm deep under it.",
        "Both keys stand on its floor and rise 1.6 mm above the plate.",
    ],
)

# ---- jog, faders, meter ----------------------------------------------------------------------------------------------------
sc = lambda a, r, z=0: [f_(r * math.sin(math.radians(a))), f_(-r * math.cos(math.radians(a))), z]
JR = [[0, 0.2], [59.97, 0.2], [59.97, 0.8], [54.6, 10.4], [53.68, 11.3], [51.95, 11.3], [51.95, 10.9], [0, 10.9]]
arch = (
    [[6.6, -2]]
    + [[f_(6.4 * math.cos(math.radians(a))), f_(10.4 * math.sin(math.radians(a)))] for a in range(0, 181, 10)]
    + [[-6.6, -2]]
)
scoop = [
    dict(
        pts=arch,
        d=6,
        at=sc(a, 62.3, 2.68),
        axis=[-0.628 * math.sin(math.radians(a)), 0.628 * math.cos(math.radians(a)), 0.778],
        cut=True,
    )
    for a in range(0, 360, 20)
]  # flat floor: level with the rim at the foot, 1.8 deep at the top of the arch
rib = [
    dict(
        box=[0.7, 1.2, 12.4],
        at=sc(a, 60.2, 0.3),
        axis=[-0.5 * math.sin(math.radians(a)), 0.5 * math.cos(math.radians(a)), 1],
        turn=a,
        cut=True,
    )
    for a in range(10, 360, 20)
]
P.part(
    "jog_rim",
    "Jog wheel, silver rim with 18 finger scoops",
    "jog",
    dict(
        dia=drw(119.94, "M4", "F12.w"),
        top_dia=drw(107.36, "M4", "F15.w"),
        h=drw(11.3, "M6", "z 47.6 to 58.9"),
        recess_dia=drw(121.1, "M4", "F10.w"),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact scalloped metal",
        top_finish="dark",
        top_color="#101011",
        rim_color="#b4b4b2",
        hub_color="#101011",
        scallops=18,
        scallop_len_mm=12.7,
    ),
    dims=dict(
        opening_dia=drw(121.1, "M4", "F10.w"),
        rim_top_edge_dia=drw(109.2, "M6", "line at z 58.42", 0.6),
        scallop_count=drw(18, "M4", "shapes counted", 0),
        scallop_pitch_deg=drw(20, "M4", "360 / 18", 0.2),
        first_scallop_deg=drw(0, "M4", "F135, from the rear edge", 0.5),
        scallop_width_bottom=drw(12.75, "M4", "F135.w"),
        scallop_radius_top=drw(54.9, "M4", "F135 inner edge"),
        scallop_radius_bottom=drw(59.8, "M4", "F135 outer edge"),
        groove_count=drw(18, "M4", "double lines between the scoops", 0),
        scallop_depth=est(1.8, "at the top of the arch, from the dark wall on EARLY and FRONTU; nothing at the foot", 0.6),
        top_ring_w=drw(1.7, "M4", "bright ring between F15 and F57"),
    ),
    profile=dict(
        what="turned body with 18 round scoops and 18 fine grooves between them; heights from the top face",
        c="drw",
        src="M6+M4",
        tol=0.3,
        solids=[dict(rz=JR)] + scoop + rib,
    ),
    material="plastic",
    colour="#b4b4b2",
    finish="metallic silver paint",
    detail=[
        "The side leans in from 119.9 mm at the foot to 109 mm at the top edge.",
        "Each scoop is a tall round arch, 12.7 mm wide at the foot. Its floor is flat: level with the rim at the foot, deepest at the top, where the wall reads as a dark sickle.",
        "A fine double line runs down the side between two scoops.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.0, "capacitive top, does not move", 0.3)),
    refs=[
        ("M4", "plan with 18 scoops"),
        ("M6", "side"),
        ("ENDS", "scoops close up"),
        ("EARLY", "rim at an angle"),
        ("FRONTU", "arches close up"),
    ],
    build=[
        "Turn the profile.",
        "Cut 18 arches (12.8 wide, 10.4 high) whose flat floor leans 9.7 degrees more than the rim.",
        "Cut 18 fine grooves.",
        "Set the black plate into the top.",
    ],
    unknown=["exact depth of a scoop"],
)
P.part(
    "jog_plate",
    "Jog wheel, black spun plate",
    "jog",
    dict(dia=drw(103.81, "M4", "F57.w"), h=est(0.3, "thin sheet let into the rim", 0.2)),
    dims=dict(
        ray_ring_inner=[drw(5.0, "M4", "inner rays, from", 0.5), drw(16.0, "M4", "to", 0.5)],
        ray_ring_outer=[drw(18.9, "M4", "outer rays, from", 0.5), drw(24.9, "M4", "to", 0.5)],
        ray_count=drw(48, "M4", "shapes counted in each ring", 0),
    ),
    look=dict(type="jog_plate"),
    material="metal-look sheet",
    colour="#101011",
    finish="black, spun: fine circular lines with fan-shaped highlights",
    refs=[("M4", "two rings of 48 rays"), ("TOPU", "plate from above"), ("LIT", "plate from above")],
    build=["Flat disc with circular hairlines.", "Two rings of 48 grey rays, 7.5 degrees apart."],
    unknown=["thickness"],
)
P.part(
    "jog_ring",
    "Bright ring round the jog",
    "ring",
    dict(dia=drw(130.09, "M4", "F144.w"), h=est(0.5, "reads as a polished ring level with the plate", 0.4)),
    dims=dict(inner_dia=drw(121.1, "M4", "F10.w"), bevel_outer_dia=drw(127.1, "M4", "F148.w")),
    profile=dict(
        what="flat ring with an outer bevel",
        c="drw",
        src="M4",
        tol=0.3,
        rz=[[60.55, 0], [65.05, 0], [65.05, 0.1], [63.55, 0.5], [60.55, 0.5], [60.55, 0]],
    ),
    look=dict(type="bezel"),
    material="plastic or metal",
    colour="#a9a9a8",
    finish="bright silver, polished edge",
    refs=[("M4", "four circles"), ("ENDS", "ring close up"), ("TOPU", "ring from above")],
    build=["Turn the ring.", "Set it on the top plate round the jog opening."],
    unknown=["how far it stands above the plate"],
    detail=["On the maker's newer renders it is dark grey; on three used units it is silver."],
)
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F4233"].w,
            d=T["F4233"].h,
            h=photo(
                13.6,
                "ENDS+M6",
                "ridge at z 61.2 on the end photo of a used unit; the knobs beside it fit the drawing there; the drawing and the maker renders show it lower, z 59.0",
                0.6,
            ),
            color="#101011",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    dims=dict(
        ridge_w=T["F4235"].h,
        base_above_panel=photo(1.7, "ENDS", "lower edge at z 49.3", 0.6),
        line_w=T["F4236"].h,
        base_edge_h=photo(0.8, "ENDS", "thin front and rear lip", 0.3),
    ),
    look=dict(type="pitch_fader"),
    profile=dict(
        what="seen from its end: a ridge with a hollow on both sides",
        c="photo",
        src="ENDS+M4",
        tol=0.6,
        solids=[
            dict(
                side=[
                    [-9.99, 1.7],
                    [9.99, 1.7],
                    [9.99, 2.5],
                    [7.6, 3.1],
                    [5.6, 4.6],
                    [4.3, 6.9],
                    [3.7, 9.8],
                    [3.6, 13.2],
                    [3.3, 13.6],
                    [-3.3, 13.6],
                    [-3.6, 13.2],
                    [-3.7, 9.8],
                    [-4.3, 6.9],
                    [-5.6, 4.6],
                    [-7.6, 3.1],
                    [-9.99, 2.5],
                ],
                w=16.48,
            ),
            dict(box=[16.6, 1.17, 11.8], at=[0, 0, 1.9], colour="#f0f0f0"),
            dict(box=[3, 8, 2.5]),
        ],
    ),
    material="plastic",
    colour="#101011",
    finish="satin black, white line over the ridge and down both ends",
    refs=[("M4", "plan"), ("SPITCH", "the spare part itself"), ("ENDS", "side view on a used unit")],
    build=["Pull the hollow side outline across the width.", "White line over the ridge."],
    detail=["16.5 mm wide across, 20 mm long along the travel."],
)
P.part(
    "fader_cap",
    "Channel and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F4241"].w,
            d=T["F4241"].h,
            h=drw(16.4, "M6", "z 47.6 to 64.0"),
            color="#0e0e0f",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=drw(1.4, "M6", "z 49.0"),
        top_w=drw(17.65, "M6", "x 194.07 to 211.72"),
        top_d=drw(4.26, "M6", "x 250.37 to 254.63 of the crossfader"),
        line_w=drw(1.0, "M6", "crossfader from the front"),
        line_d=drw(1.0, "M6", "crossfader from the front"),
    ),
    profile=dict(
        kind="two outlines",
        wide=[[-9.99, 1.4], [9.99, 1.4], [8.95, 15.8], [8.6, 16.4], [-8.6, 16.4], [-8.95, 15.8]],
        narrow=[[-4.5, 1.4], [4.5, 1.4], [2.35, 15.7], [2.13, 16.4], [-2.13, 16.4], [-2.35, 15.7]],
        c="drw",
        src="M6",
        tol=0.2,
    ),
    material="plastic",
    colour="#0e0e0f",
    finish="satin black, white line over the top and down both ends",
    refs=[("M6", "both side views"), ("M4", "plan"), ("SCAP", "the spare part itself")],
    build=["Keep what the two outlines share.", "White line through the middle."],
    detail=["Upright wedge: 9 mm at the foot, 4.3 mm at the top."],
)
P.part(
    "meter_lens",
    "Level meter light bar",
    "lens",
    dict(w=T["F1825"].w, d=T["F1825"].h, h=est(0.6, "stands a little above the plate on the close-up", 0.4)),
    dims=dict(
        opening_w=drw(3.08, "M4", "F2190.w"),
        opening_d=drw(43.45, "M4", "F2190.h"),
        segment_count=photo(7, "LIT", "red, 2 amber, 4 green", 0),
        rib_pitch=photo(1.5, "KNOBU", "fine cross ribs in the clear bar", 0.3),
    ),
    look=dict(type="led_meter", style="ribbed bar"),
    light=dict(colour="red, amber, amber, green, green, green, green from the rear", count=7),
    material="clear acrylic with cross ribs",
    colour="#8d8d92",
    finish="clear, ribbed",
    refs=[("M4", "two bars"), ("LIT", "seven lit fields"), ("METER", "close up"), ("KNOBU", "bar close up, off")],
    build=["Clear bar with fine cross ribs in a tight opening.", "Seven fields 6.2 mm long glow behind it."],
)
P.part(
    "led",
    "Small round peak light",
    "led",
    dict(dia=T["F1835"].w, h=est(0.4, "flush lens", 0.3)),
    dims=dict(opening_dia=T["F1835"].w),
    look=dict(type="led", style="round"),
    material="translucent plastic",
    colour="#6b2a22",
    finish="clear",
    light=dict(colour=GREEN, where="whole lens; green = low, amber = normal, red = peak (user guide p.6)"),
    refs=[("M4", "two dots beside MIC 1 and MIC 2"), ("FLAT", "lit green")],
    build=["Flush round lens."],
)
P.part(
    "library_ring",
    "Lit ring of the library knob",
    "ring",
    dict(dia=T["F1887"].w, h=drw(1.0, "M6", "z 47.6 to 48.63")),
    dims=dict(inner_dia=drw(14.6, "M4", "just wider than the knob", 0.5), top_edge_dia=T["F2236"].w),
    profile=dict(
        what="low ring with an outer bevel",
        c="drw",
        src="M4+M6",
        tol=0.3,
        rz=[[7.3, 0], [9.14, 0], [9.14, 0.4], [8.52, 1.0], [7.3, 1.0], [7.3, 0]],
    ),
    look=dict(type="bezel"),
    light=dict(colour=ORANGE, where="whole ring"),
    material="milky translucent plastic",
    colour="#b9bcbe",
    finish="milky",
    refs=[("M4", "circles round the knob"), ("FLAT", "lit orange")],
    build=["Turn the ring; it glows orange."],
)

# ---- sockets -------------------------------------------------------------------------------------------------------------
NICK, BLK = "#c3c3c0", "#0b0b0c"
P.part(
    "jack_635",
    "6.35 mm jack with hexagon nut",
    "socket",
    dict(dia=drw(18.0, "M7", "F1563.w"), protrude=drw(5.1, "M4", "stands out of the rear wall")),
    dims=dict(
        washer_dia=drw(20.0, "M7", "F1562.w"),
        nut_across_flats=drw(14.0, "M7", "hexagon"),
        nut_across_corners=drw(16.15, "M7", "hexagon"),
        bush_dia=drw(10.0, "M7", "F1567.w"),
        hole_dia=drw(6.3, "M7", "F1568.w"),
        washer_h=est(1.0, "usual washer", 0.4),
        nut_h=est(2.2, "usual nut", 0.6),
    ),
    profile=dict(
        what="washer, nut and bush; heights out of the wall",
        c="drw",
        src="M7",
        tol=0.3,
        solids=[
            dict(cyl=[18, 1.0], colour=NICK, metal=True),
            dict(
                xy=[[f_(8.08 * math.cos(math.radians(a))), f_(8.08 * math.sin(math.radians(a)))] for a in range(0, 360, 60)],
                h=2.2,
                at=[0, 0, 1.0],
                colour=NICK,
                metal=True,
            ),
            dict(cyl=[10, 1.9], at=[0, 0, 3.2], colour=BLK),
            dict(cyl=[6.3, 0.3], at=[0, 0, 4.85], colour="#000000"),
        ],
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="nickel washer and nut, black bush",
    colour="#c3c3c0",
    finish="nickel",
    standard="jack-6.35-panel",
    refs=[("M7", "circles and nut"), ("REARU", "booth jacks close up"), ("FRONTU", "phones jack")],
    build=["Washer, hexagon nut, black bush, dark hole."],
)
for cn, ch in (("white", "#ececec"), ("red", "#c8202a")):
    P.part(
        f"rca_socket_{cn}",
        f"RCA socket, {cn} insert",
        "socket",
        dict(
            dia=drw(8.3, "M7", "F1602.w"),
            protrude=drw(8.5, "M4", "as the usual panel socket; the drawing ends at 3.9 with the ring", 5),
        ),
        dims=dict(
            ring_dia=drw(11.0, "M7", "F1600.w"),
            insert_dia=drw(6.5, "M7", "F1603.w"),
            pin_hole_dia=drw(3.4, "M7", "F1604.w"),
            ring_protrude=drw(3.9, "M4", "y -3.9"),
        ),
        profile=dict(
            what="ring, barrel, coloured insert and hole; heights out of the wall",
            c="drw",
            src="M7+M4",
            tol=0.5,
            solids=[
                dict(cyl=[11, 3.9], colour=NICK, metal=True),
                dict(cyl=[8.3, 8.5], colour=NICK, metal=True),
                dict(cyl=[6.5, 0.1], at=[0, 0, 8.45], colour=ch),
                dict(cyl=[3.4, 0.1], at=[0, 0, 8.5], colour="#0a0a0a"),
            ],
        ),
        look=dict(type="socket", style=f"rca_{cn}"),
        material="nickel barrel, plastic insert",
        colour=NICK,
        finish="nickel barrel, coloured insert",
        standard="rca-panel-jack",
        refs=[("M7", "four circles"), ("REAR", "white and red inserts"), ("REARU", "used unit")],
        build=["Ring 11 mm, barrel 8.3 mm, coloured insert, dark hole."],
        unknown=["how far the barrel stands out"],
    )
P.part(
    "rca_plate",
    "Mounting plate of an RCA pair",
    "panel",
    dict(w=drw(17.5, "M7", "plate"), d=drw(28.5, "M7", "plate"), h=est(0.6, "thin black plate", 0.3)),
    dims=dict(corner_r=drw(7.0, "M7", "rounded ends", 1.5)),
    look=dict(type="plate"),
    material="black plastic",
    colour="#101011",
    finish="satin black",
    refs=[("M7", "outline round two sockets"), ("REAR", "plate")],
    build=["Thin rounded plate behind both sockets with a side lug for its screw."],
)
P.part(
    "xlr_male",
    "XLR male socket",
    "socket",
    dict(dia=drw(17.0, "M7", "inner circle"), protrude=est(1.2, "round flange", 0.5)),
    dims=dict(
        flange_dia=drw(22.0, "M7", "round flange", 0.8),
        pin_dia=drw(2.4, "M7", "F1628.w"),
        pin_radius=drw(4.7, "M7", "from the middle", 0.3),
    ),
    profile=dict(
        what="flange, dark well and three pins",
        c="drw",
        src="M7",
        tol=0.5,
        solids=[
            dict(rz=[[8.5, 0], [11, 0], [11, 0.9], [10.6, 1.2], [8.5, 1.2], [8.5, 0]], colour="#161617"),
            dict(cyl=[17, 0.2], colour="#050505"),
        ]
        + [dict(cyl=[2.4, 1.0], at=[x, y, 0], colour="#d9b45a", metal=True) for x, y in ((0, 3.8), (-3.85, 0), (3.85, 0))],
    ),
    look=dict(type="socket", style="xlr_male"),
    material="black shell, gold pins",
    colour="#161617",
    finish="satin black",
    standard="xlr-male-panel",
    refs=[("M7", "flange and pins"), ("REAR", "two sockets"), ("REARU", "close up")],
    build=["Use the shared XLR male socket.", "Two lugs with a screw each, upper right and lower left as on the pictures."],
)
P.part(
    "combo_socket",
    "XLR / 6.35 mm combo socket",
    "socket",
    dict(dia=drw(22.0, "M7", "round flange", 1.5), protrude=drw(3.9, "M4", "y -3.9")),
    dims=dict(face_dia=drw(15.8, "M7", "inner circle"), plate_w=drw(26.5, "M7", "plate"), plate_h=drw(29.5, "M7", "plate")),
    profile=dict(
        what="flange with the plug face",
        c="drw",
        src="M7+M4",
        tol=0.5,
        solids=[
            dict(rz=[[7.9, 0], [11, 0], [11, 3.2], [10.3, 3.9], [7.9, 3.9], [7.9, 0]], colour=BLK),
            dict(cyl=[15.8, 1.6], colour="#2a2a2c"),
            dict(cyl=[6.5, 0.3], at=[0, 0, 1.5], colour="#000000"),
        ]
        + [dict(cyl=[2.6, 0.3], at=[x, y, 1.5], colour="#000000") for x, y in ((0, 4.6), (-4.6, 0), (4.6, 0))],
    ),
    look=dict(type="socket", style="combo_xlr"),
    material="black plastic",
    colour="#0b0b0c",
    finish="satin black",
    standard="neutrik-combo",
    refs=[("M7", "outline"), ("REAR", "MIC 1"), ("REARU", "close up")],
    build=["Use the shared combo socket."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=drw(12.5, "M7", "metal plate"), hgt=drw(11.1, "M7", "metal plate"), protrude=est(0.4, "plate lies on the wall", 0.3)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        shell_w=drw(9.6, "M7", "opening"),
        shell_h=drw(7.8, "M7", "opening"),
        lug_w=drw(15.1, "M7", "cut-out with lug"),
        lug_h=drw(19.7, "M7", "cut-out with lug"),
    ),
    profile=dict(
        what="plate, opening and tongue",
        c="drw",
        src="M7",
        tol=0.4,
        solids=[
            dict(box=[12.5, 11.1, 0.4], colour=NICK, metal=True),
            dict(box=[9.6, 7.8, 0.1], at=[0, 0, 0.38], colour="#050505"),
            dict(box=[5.6, 3.2, 0.1], at=[0, 0, 0.46], colour="#e0662a"),
        ],
    ),
    material="steel shell, orange tongue",
    colour="#c3c3c0",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("M7", "plate and opening"), ("REARU", "orange tongue close up")],
    build=["Use the shared USB-B socket with an orange tongue.", "Lug above it with a screw."],
)
P.part(
    "dc_inlet",
    "DC inlet",
    "socket",
    dict(w=drw(11.0, "M7", "frame"), hgt=drw(13.0, "M7", "frame"), protrude=est(0.5, "thin rim", 0.3)),
    look=dict(type="socket", style="dc_barrel"),
    dims=dict(
        inner_w=drw(9.0, "M7", "inner square"),
        inner_h=drw(11.0, "M7", "inner square"),
        hole_dia=R["F1551"].w,
        pin_dia=R["F1552"].w,
    ),
    profile=dict(
        what="frame, hole and pin",
        c="drw",
        src="M7",
        tol=0.3,
        solids=[
            dict(box=[11, 13, 0.5]),
            dict(cyl=[6, 0.1], at=[0, 0, 0.47], colour="#000000"),
            dict(cyl=[3, 0.3], at=[0, 0, 0.5], colour="#4a4a4a", metal=True),
        ],
    ),
    material="black plastic",
    colour="#101011",
    finish="satin black",
    refs=[("M7", "frame, hole, pin"), ("REARU", "inlet close up")],
    build=["Square frame with a round hole and centre pin."],
)
P.part(
    "power_button",
    "Power push button in its frame",
    "button",
    dict(
        w=drw(17.0, "M7", "button"),
        hgt=drw(13.0, "M7", "button"),
        protrude=photo(3.0, "REARU", "the frame wings stand about as far out as the button", 1.2),
    ),
    dims=dict(
        frame_w=drw(23.0, "M7", "frame with side wings"),
        frame_h=drw(18.0, "M7", "frame"),
        cap_w=drw(16.26, "M7", "top of the button"),
        cap_h=drw(12.26, "M7", "top of the button"),
    ),
    profile=dict(
        what="button and two side wings",
        c="drw",
        src="M7",
        tol=0.4,
        solids=[
            dict(box=[17, 13, 2.6], r=0.8, bevel=0.4),
            dict(box=[2.4, 18, 3.0], at=[-10.3, 0, 0], r=1),
            dict(box=[2.4, 18, 3.0], at=[10.3, 0, 0], r=1),
            dict(box=[20, 17, 0.5]),
        ],
    ),
    look=dict(type="switch", style="push", cap_color="#121213"),
    material="black plastic",
    colour="#121213",
    finish="satin black",
    motion=dict(kind="push, stays in", axis="y", travel_mm=est(2, "usual push switch", 1)),
    refs=[("M7", "three outlines"), ("REARU", "button and wings close up")],
    build=["Button between two upright wings on a flat frame."],
    unknown=["stand-out in mm"],
)
sw = lambda s: [
    dict(box=[11.8, 7.2, 0.4]),
    dict(box=[7.5, 4.0, 0.1], at=[0, 0, 0.38], colour="#000000"),
    dict(box=[4.55, 3.05, 1.6], at=[s * 1.45, 0, 0.3], colour="#141415"),
]
P.part(
    "slide_switch",
    "Two-position slide switch",
    "switch",
    dict(w=F["F1629"].w, hgt=F["F1629"].h, protrude=est(1.9, "low tab", 0.6)),
    dims=dict(
        window_w=F["F1635"].w,
        window_h=F["F1635"].h,
        tab_w=F["F1631"].w,
        tab_h=F["F1631"].h,
        travel=drw(2.95, "M6", "window minus tab"),
    ),
    profile=dict(what="frame, window and ribbed tab", c="drw", src="M6", tol=0.3, solids=sw(1)),
    look=dict(type="switch", style="slide"),
    material="black plastic",
    colour="#0f0f10",
    finish="satin black",
    motion=dict(kind="slide", axis="x", travel_mm=drw(2.95, "M6", "window minus tab")),
    refs=[("M6", "SPLIT CUE switch"), ("FRONTU", "close up"), ("REARU", "STEREO / MONO")],
    build=["Frame, dark window, tab with four fine ribs."],
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(w=drw(3.12, "M7", "slot"), hgt=drw(8.05, "M7", "slot"), recess=est(4, "usual depth of the standard slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    profile=dict(what="dark slot, level with the wall", c="drw", src="M7", tol=0.3, solids=[dict(box=[3.12, 8.05, 0.06], r=0.8)]),
    material="opening in the wall",
    colour="#020202",
    finish="dark",
    standard="kensington-slot",
    refs=[("M7", "slot"), ("REAR", "slot under the lock sign")],
    build=["Rounded slot cut into the wall."],
)
P.part(
    "cable_hook",
    "Cable hook with a silver thumb screw",
    "hinge",
    dict(w=drw(8.3, "M7", "hook"), hgt=drw(17.5, "M7", "hook"), protrude=drw(11.84, "M4", "y -11.84")),
    dims=dict(
        screw_dia=drw(9.0, "M7", "F1619.w"),
        screw_above_middle=drw(4.55, "M7", "z 24.11 against 19.56"),
        head_h=photo(4.0, "REARU", "knurled head", 1),
    ),
    profile=dict(
        what="hook on the wall and thumb screw; own y runs down",
        c="drw",
        src="M7+M4",
        tol=0.8,
        solids=[
            dict(box=[8.3, 17.5, 1.6], r=1),
            dict(cyl=[8.3, 7.8], at=[0, -4.55, 0]),
            dict(box=[8.3, 5, 7.8], at=[0, 5.2, 0], r=1),
            dict(cyl=[9.0, 4.0], at=[0, -4.55, 7.84], colour=NICK, metal=True),
        ],
    ),
    look=dict(type="bracket"),
    material="black plastic hook, nickel screw",
    colour="#101011",
    finish="satin black, knurled bright screw",
    refs=[("M7", "outline and screw"), ("M4", "from above, behind the case"), ("REARU", "close up")],
    build=["Hook under a post, thumb screw through the post."],
    unknown=["how deep the hook is"],
)
P.part(
    "jack_35",
    "3.5 mm phones jack",
    "socket",
    dict(dia=F["F1617"].w, protrude=photo(0.8, "FRONTU", "thin bright ring", 0.4)),
    dims=dict(ring_inner_dia=drw(5.5, "M6", "F1619.w"), bush_dia=F["F1620"].w, hole_dia=F["F1621"].w),
    profile=dict(
        what="ring, bush, hole",
        c="drw",
        src="M6",
        tol=0.3,
        solids=[
            dict(cyl=[7.5, 0.5], colour="#1a1a1b"),
            dict(cyl=[5.5, 0.8], colour=NICK, metal=True),
            dict(cyl=[3.6, 0.1], at=[0, 0, 0.75], colour="#000000"),
        ],
    ),
    look=dict(type="socket", style="jack_3_5"),
    material="nickel ring",
    colour="#c3c3c0",
    finish="nickel",
    standard="jack-3.5-panel",
    refs=[("M6", "four circles"), ("FRONTU", "close up")],
    build=["Bright ring with a dark hole."],
)

# ---- placement: case -------------------------------------------------------------------------------------------------------
P.place("upper_case", "case", W_ / 2, D_ / 2, 0)
P.place("top_cover", "cover", W_ / 2, D_ / 2, H - 2.0)
P.place("end_cheek", "cheek_left", 1.9, D_ / 2, 17.2, parent="case")
P.place("end_cheek", "cheek_right", W_ - 1.9, D_ / 2, 17.2, parent="case", mirror=True)
P.place("bottom_tub", "bottom", W_ / 2, photo(142.2, "UNDER", "middle of the joint line", 1.0), FOOT, parent="case")
for n, x, y in (("lrear", 80.48, 30.45), ("rrear", 424.5, 30.45), ("lfront", 80.48, 215.15), ("rfront", 424.5, 215.15)):
    P.place(
        "foot_frame",
        f"frame_{n}",
        drw(x, "M6", "middle of the pad"),
        photo(y, "UNDER", "middle of the pad", 1.5),
        1.5,
        parent="bottom",
    )
    P.place(
        "foot", f"foot_{n}", drw(x, "M6", "middle of the pad"), photo(y, "UNDER", "middle of the pad", 1.5), 0, parent="bottom"
    )
for i in range(1, 20):
    q = S[f"s{i}"]
    P.place("top_screw", f"top_screw_{i}", q.x, q.y, H - 0.06, face="top", parent="cover")
for i, (x, y) in enumerate(
    (
        (47.8, 12.2),
        (170.3, 26.2),
        (336.8, 18.4),
        (457.2, 12.2),
        (47.8, 122.9),
        (182.9, 122.9),
        (322.3, 122.9),
        (457.2, 122.9),
        (47.8, 233.9),
        (182.9, 231.3),
        (322.3, 231.3),
        (457.2, 233.9),
    )
):
    P.place(
        "case_screw",
        f"bottom_screw_{i + 1}",
        photo(x, "UNDER", "solved camera; pairs averaged", 0.7),
        photo(y, "UNDER", "solved camera; pairs averaged", 1.5),
        3.6,
        face="bottom",
        parent="bottom",
    )
RS_ = lambda v, tol=0.4: photo(v, "REAR", "rear render laid flat on the eight dotted lines", tol)
for i, (x, z) in enumerate(
    (
        (445.7, 37.1),
        (439.4, 11.0),
        (372.2, 37.1),
        (290.6, 37.1),
        (290.6, 10.9),
        (209.9, 37.1),
        (168.7, 10.9),
        (112.4, 37.1),
        (112.4, 10.9),
        (277.5, 34.5),
        (257.7, 15.2),
        (246.2, 34.5),
        (226.3, 15.2),
        (102.0, 38.1),
        (82.1, 16.0),
    )
):
    P.place("case_screw", f"rear_screw_{i + 1}", RS_(x), 0, RS_(z), face="rear", parent="case")
for i, (x, z) in enumerate(((175.6, 26.0), (150.2, 25.9), (385.2, 27.0))):
    P.place("rca_screw", f"socket_screw_{i + 1}", RS_(x), 0 if i == 2 else -0.6, RS_(z), face="rear", parent="case")
for n, x in (("left", 16.2), ("right", 489.2)):
    P.place(
        "top_screw",
        f"front_screw_{n}",
        photo(x, "FRONTU+FEAT", "front wall laid flat, against the printed dots; two pictures averaged", 0.8),
        D,
        photo(28.1, "FRONTU+FEAT", "the same", 0.5),
        face="front",
        parent="case",
    )

# ---- placement: decks -----------------------------------------------------------------------------------------------------
kn = lambda x, y, w=13.77: N(x, y, w, 0.6)
for s, i, OP in (
    (
        "deck_left",
        0,
        dict(
            fx=("F2204", "F2207", "F2211", "F2214"),
            loop=("F1836", "F2046", "F2049", "F2051"),
            hot=("F2155", "F2159", "F2163", "F2167"),
            run=("F2153", "F2157", "F2161", "F2165"),
            v="F2171",
            p="F2172",
            jog="F12",
            cap="F4233",
        ),
    ),
    (
        "deck_right",
        1,
        dict(
            fx=("F2218", "F2221", "F2225", "F2228"),
            loop=("F2054", "F2056", "F2059", "F2061"),
            hot=("F2139", "F2143", "F2147", "F2151"),
            run=("F2137", "F2141", "F2145", "F2149"),
            v="F1827",
            p="F1828",
            jog="F152",
            cap="F4237",
        ),
    ),
):
    dx, px, m = i * DX, i * PX, dict(manual_ref="top panel")
    for k, x in enumerate((74.05, 102.43, 130.86)):
        P.put(
            "knob",
            f"{s}.fx_level{k + 1}",
            kn(x + i * 271.7, 36.34),
            s,
            f"FX {i + 1} amount {k + 1}",
            scale=dict(dots=11, r_mm=8.3),
            **m,
        )
    P.put(
        "encoder_knob",
        f"{s}.beats",
        N(159.2 + dx, 36.4, 13.99, 1.2),
        s,
        f"FX {i + 1} beats",
        label="BEATS",
        scale=dict(arc=True, arc_r_mm=9.8, color="#e4e4e4"),
        **m,
    )
    for k, f in enumerate(OP["fx"]):
        P.put(
            "key_fx",
            f"{s}.fx{k + 1}" if k < 3 else f"{s}.fx_tap",
            T[f],
            s,
            f"FX {i + 1} on {k + 1}" if k < 3 else f"FX {i + 1} tap",
            cap_text="ON" if k < 3 else "TAP",
            **(dict(label=str(k + 1), sublabel="FX SELECT") if k < 3 else {}),
            **m,
        )
    for k, (f, t, u) in enumerate(zip(OP["loop"], ("AUTO", "X 1/2", "X 2", "RELOOP"), ("AUTO 4", "IN", "OUT", None))):
        P.put(
            "key_loop",
            f'{s}.loop_{("auto", "half", "double", "reloop")[k]}',
            T[f],
            s,
            f"Loop {t.lower()}",
            cap_text=t,
            group_label="LOOP",
            **(dict(sublabel=u) if u else {}),
            **m,
        )
    P.put("jog_rim", f"{s}.jog", T[OP["jog"]], s, "Jog wheel", **m)
    P.place("jog_plate", f"{s}.jog_plate", T[OP["jog"]].x, T[OP["jog"]].y, H + 10.9, parent=f"{s}.jog")
    P.place("jog_ring", f"{s}.jog_ring", T[OP["jog"]].x, T[OP["jog"]].y, H, parent="cover")
    P.put("key_vinyl", f"{s}.vinyl", T[OP["v"]], s, "Vinyl mode", cap_text="VINYL", sublabel="CENSOR", **m)
    P.put("key_padmode", f"{s}.pad_mode", T[OP["p"]], s, "Pad mode", cap_text="PAD MODE", **m)
    for k, f in enumerate(OP["hot"]):
        P.put("pad_hotcue", f"{s}.hot_cue{k + 1}", T[f], s, f"Hot cue {k + 1}", group_label="HOT CUES", **m)
    for f, p, t, u in zip(
        OP["run"], ("shift", "sync", "cue", "play"), ("SHIFT", "SYNC", "CUE", None), (None, "OFF", "|◄", "STUTTER")
    ):
        P.put(
            f"key_{p}",
            f"{s}.{p}",
            T[f],
            s,
            {"play": "Play / pause"}.get(p, p.title()),
            **(dict(cap_text=t) if t else dict(cap_icon="play_pause")),
            **(dict(sublabel=u) if u else {}),
            **m,
        )
    sl = (T["F3118"].x0 + T["F3119"].x1) / 2 if not i else T["F3237"].x
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        T[OP["cap"]],
        s,
        "Pitch fader",
        slot=dict(x=sl, y0=T["F3118"].y0, y1=T["F3118"].y1, w=T["F3118"].w),
        scale=dict(note="two rows of 41 lines, printed below"),
        **m,
    )
    P.put(
        "key_round_amber",
        f"{s}.key_lock",
        N(28.55 + px, 228.6, 8.87, 0.6),
        s,
        "Key lock",
        cap_icon="note",
        label="KEY LOCK",
        sublabel="RANGE",
        **m,
    )
    P.place("bend_well", f"{s}.bend_well", T["F1837"].x + px, T["F1837"].y, H - 2.7, parent="cover")
    for f, n, t in ((("F1931", "F1937")[i], "down", "−"), (("F1933", "F1939")[i], "up", "+")):
        P.put("key_bend", f"{s}.bend_{n}", T[f], s, f"Pitch bend {n}", cap_text=t, group_label="PITCH BEND", **m)
# ---- placement: left and right strip, mixer ---------------------------------------------------------------------------------
for k, y in ((1, 16.92), (2, 44.99)):
    P.put(
        "knob",
        f"mic.level_{k}",
        kn(28.8, y),
        "mic",
        f"Microphone {k} level",
        label=f"MIC {k}",
        scale=dict(dots=11, r_mm=8.3),
        manual_ref="mic",
    )
    P.put(
        "led",
        f"mic.peak_{k}",
        N(14.45, y + 0.01, 2.476, 0.3),
        "mic",
        f"Microphone {k} peak light",
        label="PEAK",
        manual_ref="mic",
    )
P.put("key_round_amber", "mic.echo", T["F1832"], "mic", "Microphone echo", label="ECHO")
P.put("key_round_amber", "mic.talk_over", T["F1833"], "mic", "Talk over", label="TALK OVER", sublabel="POST")
for y, n in ((16.92, "MASTER"), (44.99, "BOOTH"), (73.11, "AUX")):
    P.put("knob", f"output.{n.lower()}", kn(476.45, y), "output", f"{n.title()} level", label=n, scale=dict(dots=11, r_mm=8.3))
for c, x in ((1, 202.93), (2, 302.07)):
    for y, n in ((16.92, "LEVEL"), (44.99, "HI"), (73.11, "MID"), (101.15, "LOW")):
        P.put(
            "knob",
            f"mixer.{n.lower()}_{c}",
            kn(x, y),
            "mixer",
            f"{n}, channel {c}",
            label=n,
            scale=dict(dots=11, r_mm=8.3, centre_mark=n != "LEVEL"),
        )
    P.put(
        "knob_large",
        f"mixer.filter_{c}",
        kn(x, 131.14, 16.766),
        "mixer",
        f"Filter, channel {c}",
        label="FILTER",
        scale=dict(arc=True, arc_r_mm=10.3, color="#e4e4e4"),
    )
    P.put("key_cue_mixer", f"mixer.cue_{c}", N(x, 153.83, 18.364, 0.6), "mixer", f"Headphone cue, channel {c}", cap_text="CUE")
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        T["F4241" if c == 1 else "F4251"],
        "mixer",
        f"Channel fader {c}",
        slot=dict(
            x=(T["F2043"].x0 + T["F2044"].x1) / 2 + (c - 1) * (T["F4251"].x - T["F4241"].x),
            y0=T["F2043"].y0,
            y1=T["F2043"].y1,
            w=T["F2044"].x1 - T["F2043"].x0,
        ),
        scale=dict(note="two rows of 11 lines, printed below"),
    )
    P.put("key_load", f"mixer.load_{c}", T[("F2183", "F2181")[c - 1]], "mixer", f"Load, deck {c}", label=f"LOAD {c}")
P.place("library_ring", "mixer.library_ring", T["F1887"].x, T["F1887"].y, H, parent="cover")
P.put(
    "encoder_knob",
    "mixer.library",
    N(252.5, 36.4, 13.99, 1.2),
    "mixer",
    "Library: turn to scroll, press to open",
    label="LIBRARY",
)
P.put("key_browse", "mixer.back", T["F2233"], "mixer", "Back", cap_text="BACK", sublabel="PANEL")
P.put("key_browse", "mixer.load_prep", T["F2231"], "mixer", "Load prepare", cap_text="LOAD PREP.", sublabel="OPEN PREP")
for k, q in enumerate(SP):
    P.put("pad_sampler", f"mixer.sampler_{k + 1}", q, "mixer", f"Sampler {k + 1}", group_label="SAMPLER")
P.put(
    "knob_large",
    "mixer.sampler_level",
    kn(252.52, 153.76, 16.766),
    "mixer",
    "Sampler level",
    label="SAMPLER",
    scale=dict(dots=11, r_mm=9.8),
)
SEG = dict(
    count=7,
    pitch=6.18,
    y0=184.25,
    w=2.6,
    d=5.9,
    colors=["#ff3b30", "#ffb02e", "#ffb02e", "#9be01e", "#9be01e", "#9be01e", "#9be01e"],
    shape="rect",
)
for c, f in ((1, "F1825"), (2, "F1823")):
    P.put("meter_lens", f"mixer.meter_{c}", T[f], "mixer", f"Level meter, channel {c}", leds=dict(SEG, columns=[f_(T[f].x)]))
P.put(
    "fader_cap",
    "mixer.crossfader",
    T["F4246"],
    "mixer",
    "Crossfader",
    cap=dict(
        w=T["F4246"].w,
        d=T["F4246"].h,
        h=drw(16.4, "M6", "z 64.0"),
        color="#0e0e0f",
        finish="satin",
        line=True,
        line_color="#f0f0f0",
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=(T["F2041"].y0 + T["F2042"].y1) / 2, x0=T["F2041"].x0, x1=T["F2041"].x1, w=T["F2042"].y1 - T["F2041"].y0),
    scale=dict(note="two rows of 11 lines, printed below"),
)
# ---- placement: front ------------------------------------------------------------------------------------------------------
P.put("jack_35", "front.phones_35", F["F1617"], "front", "Headphones, 3.5 mm", face="front")
P.put("jack_635", "front.phones_635", F["F1622"], "front", "Headphones, 6.35 mm", face="front")
FK = (
    ("phones_level", 74.28, "Headphones level"),
    ("phones_pan", 102.68, "Headphones cue / master mix"),
    ("mic1_low", 345.98, "Mic 1 low"),
    ("mic1_hi", 374.32, "Mic 1 high"),
    ("mic2_low", 402.71, "Mic 2 low"),
    ("mic2_hi", 431.12, "Mic 2 high"),
    ("mic_echo", 459.46, "Mic echo"),
)
for n, x, t in FK:
    P.put("front_knob", f"front.{n}", N(x, 29.84, 16.6, 0.4, F), "front", t, face="front", scale=dict(dots=11, r_mm=9.8))
P.put("slide_switch", "front.split_cue", F["F1629"], "front", "Split cue", face="front", label="SPLIT CUE")
# ---- placement: rear -------------------------------------------------------------------------------------------------------
r = lambda x, z, how="M7": (drw(x, "M7", "middle"), drw(z, "M7", "middle"))
P.put("combo_socket", "rear.mic1", r(92.6, 27.2), "rear", "Microphone 1 in", face="rear", label="MIC 1")
P.put("jack_635", "rear.mic2", R["F1577"], "rear", "Microphone 2 in", face="rear", label="MIC 2")
for n, x, X in (("aux", "F1612", 157.38), ("master", "F1602", 182.9)):
    P.place(
        "rca_plate",
        f"rear.{n}_plate",
        drw({"aux": 155.87, "master": 181.39}[n], "M7", "plate"),
        0,
        drw(25.91, "M7", "plate"),
        face="rear",
        parent="case",
    )
    for z, c, st in ((32.91, "L", "rca_white"), (18.90, "R", "rca_red")):
        P.put(
            "rca_socket_white" if c == "L" else "rca_socket_red",
            f"rear.{n}_{c.lower()}",
            r(X, z),
            "rear",
            f'{"Aux in" if n == "aux" else "Master out"}, {"left" if c == "L" else "right"}',
            face="rear",
            label=c,
            style=st,
            **(dict(group_label="AUX") if n == "aux" else dict(group_label="UNBALANCED")),
        )
P.put("slide_switch", "rear.stereo_mono", r(203.7, 17.43), "rear", "Stereo / mono", face="rear", label="STEREO", sublabel="MONO")
P.put(
    "xlr_male",
    "rear.xlr_l",
    r(236.45, 25.21),
    "rear",
    "Master out balanced, left",
    face="rear",
    label="L",
    group_label="BALANCED",
)
P.put(
    "xlr_male",
    "rear.xlr_r",
    r(267.5, 25.21),
    "rear",
    "Master out balanced, right",
    face="rear",
    label="R",
    group_label="BALANCED",
)
P.put("lock_slot", "rear.lock", r(302.72, 18.31), "rear", "Security slot", face="rear")
P.put("jack_635", "rear.booth_l", R["F1570"], "rear", "Booth out, left", face="rear", label="L", group_label="BOOTH OUT")
P.put("jack_635", "rear.booth_r", R["F1563"], "rear", "Booth out, right", face="rear", label="R", group_label="BOOTH OUT")
P.put("usb_b", "rear.usb", r(385.33, 18.0), "rear", "USB", face="rear", label="USB")
P.put("power_button", "rear.power", r(408.91, 18.91), "rear", "Power", face="rear", label="POWER")
P.put("dc_inlet", "rear.dc", r(429.01, 18.0), "rear", "DC 5 V inlet", face="rear", label="5V DC 3A")
P.place("cable_hook", "rear.cable_hook", drw(446.41, "M7", "middle"), 0, drw(19.56, "M7", "middle"), face="rear", parent="case")

# ---- printing: top --------------------------------------------------------------------------------------------------------
INK = "#e4e4e4"


def say(t, b, src="M4", face="top", **k):
    P.print(
        "printed_text",
        [round(float(v), 2) for v in b],
        src,
        face=face,
        text=t,
        size_mm=round(abs(float(b[3]) - float(b[1])), 2),
        color=k.pop("color", INK),
        **k,
    )


def frame(b, lw=0.35, src="M4", face="top", cr=0.9):
    P.print(
        "printed_box",
        [round(float(v), 2) for v in b],
        src,
        face=face,
        color=INK,
        inner=[round(float(b[0]) + lw, 2), round(float(b[1]) + lw, 2), round(float(b[2]) - lw, 2), round(float(b[3]) - lw, 2)],
        line_mm=lw,
        corner_r=cr,
        note="only a thin light frame; inside it the plate shows",
    )


def tag(t, b, src="M4", dark=True, **k):
    if dark:
        return P.print(
            "printed_box",
            [round(float(v), 2) for v in b],
            src,
            text=t,
            text_color="#121212",
            color=INK,
            corner_r=0.5,
            note="white field with dark letters: second use with SHIFT",
            **k,
        )
    frame(b, src=src)
    q = T.box(b[0] + 0.6, b[1] + 0.6, b[2] - 0.6, b[3] - 0.6)
    say(t, [q.x0, q.y0, q.x1, q.y1], src=src)


def line(b, w=0.44, src="M4", face="top", **k):
    P.print("printed_line", [round(float(v), 2) for v in b], src, face=face, line_mm=w, color=k.pop("color", INK), **k)


def dash(x0, x1, y, step=1.24, d=0.7, w=0.53, up=False):
    P.print(
        "printed_lines",
        [x0 - 0.3, y - 0.3, x1, y + 0.3] if not up else [y - 0.3, x0, y + 0.3, x1],
        "M4",
        points=[
            (
                [round(x0 + i * step, 2), y, round(x0 + i * step + d, 2), y]
                if not up
                else [y, round(x0 + i * step, 2), y, round(x0 + i * step + d, 2)]
            )
            for i in range(int((x1 - x0) / step + 0.5))
        ],
        line_mm=w,
        color=INK,
        note="dotted line",
    )


def dots(cx, cy, r=8.35, d=0.7, big=(), src="M4", face="top", step=30, bd=1.2):
    A = list(range(-150, 151, step))
    rect = [round(cx - r - 0.5, 2), round(cy - r - 0.5, 2), round(cx + r + 0.5, 2), round(cy + r + 0.5, 2)]
    P.print(
        "printed_dots",
        rect,
        src,
        face=face,
        centre=[round(cx, 2), round(cy, 2)],
        r_mm=r,
        dot_mm=d,
        angles_deg=[a for a in A if a not in big],
        color=INK,
    )
    if big:
        P.print(
            "printed_dots",
            rect,
            src,
            face=face,
            centre=[round(cx, 2), round(cy, 2)],
            r_mm=r,
            dot_mm=bd,
            angles_deg=list(big),
            color=INK,
            note="larger dot",
        )


def minmax(cx, y0, a="MIN", b="MAX", l=(-9.6, -4.7), q=(4.63, 10.5), h=1.76, **k):
    say(a, [cx + l[0], y0, cx + l[1], y0 + h], **k)
    say(b, [cx + q[0], y0, cx + q[1], y0 + h], **k)


for f in ("F2177", "F2175", "F2176"):
    q = T[f]
    P.print(
        "printed_box",
        q.rect,
        "M4",
        corner_r=3.2 if f != "F2176" else 3.0,
        color="#0c0c0d",
        line_color="#1d1d1f",
        line_mm=0.3,
        note="smooth, slightly glossy field; checked on a used unit laid flat. The straight-on render draws it up to 2 mm larger with a grey edge",
    )
P.brand([221.7, 6.9, 283.3, 11.6], "M4", "maker logo")
P.brand([234.8, 18.7, 270.2, 21.7], "M4", "model name")
P.brand([238.8, 126.7, 266.4, 134.2], "FLAT", "software partner logo")
for i in (0, 1):
    dx, px = i * DX, i * PX
    at = lambda b, d=dx: [b[0] + d, b[1], b[2] + d, b[3]]
    say(f"FX {i + 1}", at([111.1, 19.1, 124.0, 22.6]))
    dash(73.9 + dx, 109.4 + dx, 20.72)
    dash(124.4 + dx, 159.5 + dx, 20.72, step=1.234)
    for x in (74.18, 159.28):
        dash(20.7, 25.2, x + dx, up=True)
    for k, x in enumerate((74.05, 102.43, 130.86)):
        x = float(kn(x + i * 271.7, 36.34).x)
        y = 36.34
        dots(x + (0.11, 0.11, 0.06)[k] * (1 - i), y + 0.1)
        minmax(x, 44.84)
        say(str(k + 1), [x - 0.7, 49.35, x + 0.9, 51.8], src="FLAT")
        tag("FX SELECT", at([65.91 + 28.38 * k, 62.13, 82.31 + 28.38 * k, 64.72]))
        if k < 2:
            line(at([86.14 + 28.38 * k, 57.09, 90.51 + 28.38 * k, 57.53]))
            line(at([86.14 + 28.38 * k, 74.56, 90.51 + 28.38 * k, 75.0]))
        tag(("AUTO 4", "IN", "OUT")[k], at([65.91 + 28.38 * k, 79.62, 82.31 + 28.38 * k, 82.21]))
    x, y = 159.26 + dx, 36.4
    P.print(
        "printed_arc",
        [x - 9.81, y - 9.81, x + 9.81, y + 9.81],
        "M4",
        centre=[round(x, 2), y],
        r_outer=9.81,
        arcs=[dict(a0=-146, a1=146)],
        w_centre=0.7,
        w_ends=0.7,
        color=INK,
    )
    say("BEATS", at([155.27, 44.71, 163.68, 46.57]))
    say("LOOP", at([110.6, 66.47, 122.84, 69.39]))
    tag("CENSOR", at([67.47, 223.22, 80.7, 225.81]))
    say("HOT CUES", at([105.27, 223.29, 128.61, 226.22]))
    dash(222.08, 229.4, 159.36 + dx, step=1.31, d=0.66, w=0.34, up=True)
    for k in range(3):
        line(at([86.46 + 28.38 * k, 237.65, 90.66 + 28.38 * k, 238.09]))
    tag("OFF", at([94.05, 267.81, 110.45, 270.4]))
    say("|◄", at([129.13, 267.71, 132.82, 270.39]))
    tag("STUTTER", at([151.33, 267.81, 167.73, 270.4]))
    p = lambda b: at(b, px)
    say("KEY LOCK", p([20.1, 220.23, 37.6, 222.6]))
    tag("RANGE", p([22.7, 234.62, 34.17, 237.2]))
    say("PITCH BEND", p([18.4, 243.8, 39.5, 246.12]))
    tag("◄◄", p([18.76, 263.74, 25.33, 266.37]))
    tag("►►", p([31.76, 263.74, 38.33, 266.37]))
    for a, b in ((15.59, 25.41), (31.68, 41.5)):
        q0, q1 = a + px, b + px
        ys = [103.86 + 2.4984 * k for k in range(41)]
        e = 0.465
        P.print(
            "printed_lines",
            [q0, 103.5, q1, 204.1],
            "M4",
            points=[
                [round(q0 + (e if a < 20 else 0), 2), round(ys[k], 2), round(q1 - (e if a > 20 else 0), 2), round(ys[k], 2)]
                for k in range(41)
                if k % 5
            ],
            line_mm=0.4,
            color=INK,
        )
        P.print(
            "printed_lines",
            [q0, 103.5, q1, 204.1],
            "M4",
            points=[[round(q0, 2), round(ys[k], 2), round(q1, 2), round(ys[k], 2)] for k in range(0, 41, 5)],
            line_mm=0.6,
            color=INK,
            note="every fifth line is stronger; the middle one is .8 mm",
        )
    mx = (43.39, 46.09) if not i else (458.9, 461.6)
    say("−", [mx[0], 103.5, mx[1], 104.01])
    say("0", [mx[0], 152.23, mx[1], 155.43])
    say("+", [mx[0], 202.63, mx[1], 205.29])
    jx, jy = 116.788 + dx, 153.128
    for r0, r1, w in ((5.2, 16.0, 0.55), (18.9, 24.9, 0.75)):
        P.print(
            "printed_lines",
            [round(jx - r1, 2), jy - r1, round(jx + r1, 2), jy + r1],
            "M4",
            level=11.25,
            points=[
                [
                    (
                        round(jx + q * math.sin(math.radians(7.5 * n)), 2)
                        if j == 0
                        else round(jy - q * math.cos(math.radians(7.5 * n)), 2)
                    )
                    for q in (r0, r1)
                    for j in (0, 1)
                ]
                for n in range(48)
            ],
            line_mm=w,
            color="#77787a",
            note="48 rays on the jog plate",
        )
for y, n in ((16.92, "MIC 1"), (44.99, "MIC 2")):
    dots(28.71, y + 0.05, big=(30,), bd=1.5)
    minmax(28.8, y + 8.0, "-∞", "+20", (-9.4, -4.8), (4.0, 9.3), 2.05)
    say(n, [24.4, y + 11.24, 33.05, y + 13.62])
    say("PEAK", [11.83, y + 3.56, 17.87, y + 5.07])
say("ECHO", [13.68, 64.53, 23.6, 66.92])
say("TALK OVER", [29.6, 64.53, 47.64, 66.92])
tag("POST", [34.13, 79.62, 43.13, 82.21])
for y, n, a, b in ((16.92, "MASTER", 469.8, 483.9), (44.99, "BOOTH", 470.8, 483.0), (73.11, "AUX", 473.3, 480.5)):
    dots(476.6, y + 0.05, big=(30,), bd=1.5)
    minmax(476.45, y + 7.9, "-∞", "+10", (-9.15, -4.5), (4.3, 8.9), 2.05)
    say(n, [a, y + 11.26, b, y + 13.6])
for x in (202.93, 302.07):
    for y, n, a, b in (
        (16.92, "LEVEL", -5.1, 5.35),
        (44.99, "HI", -1.55, 1.55),
        (73.11, "MID", -3.05, 3.2),
        (101.15, "LOW", -3.85, 4.15),
    ):
        dots(x - 0.08, y + 0.05, big=() if n == "LEVEL" else (0,))
        minmax(x, y + 8.4)
        say(n, [x + a, y + 11.6, x + b, y + 13.9])
    y = 131.14
    P.print(
        "printed_arc",
        [x - 10.33, y - 10.33, x + 10.33, y + 10.33],
        "M4",
        centre=[x, y],
        r_outer=10.33,
        arcs=[dict(a0=-150, a1=-10), dict(a0=10, a1=150)],
        w_centre=0.7,
        w_ends=0.7,
        color=INK,
    )
    P.print("printed_dots", [x - 0.9, 120.3, x + 0.9, 122.1], "M4", points=[[x, 121.19]], dot_mm=1.7, color=INK)
    say("LPF", [x - 9.52, 140.89, x - 4.83, 142.66])
    say("HPF", [x + 4.92, 140.89, x + 10.17, 142.66])
    say("FILTER", [x - 5.5, 143.97, x + 5.47, 146.23])
    P.print(
        "printed_lines",
        [x - 12.9, 183.7, x + 12.9, 220.1],
        "M4",
        points=[
            [round(x + a, 2), round(183.94 + 4.4966 * k, 2), round(x + b, 2), round(183.94 + 4.4966 * k, 2)]
            for k in range(9)
            for a, b in ((-12.86, -3.6), (3.6, 12.87))
        ],
        line_mm=0.35,
        color=INK,
    )
    P.print(
        "printed_lines",
        [x - 12.9, 179.0, x + 12.9, 224.8],
        "M4",
        points=[[round(x + a, 2), y, round(x + b, 2), y] for y in (179.44, 224.41) for a, b in ((-12.86, -3.6), (3.6, 12.87))],
        line_mm=0.7,
        color=INK,
    )
say("LOAD 1", [225.19, 27.94, 236.65, 30.2])
say("LOAD 2", [268.21, 27.94, 280.6, 30.2])
line([235.16, 36.05, 243.36, 36.76], 0.7)
line([261.64, 36.05, 269.85, 36.76], 0.7)
tag("LIBRARY", [245.0, 47.32, 259.99, 49.91])
tag("PANEL", [229.1, 62.41, 246.91, 65.0])
tag("OPEN PREP", [258.08, 62.41, 275.89, 65.0])
tag("SAMPLER", [242.72, 68.02, 262.28, 73.37], dark=False)
line([228.21, 70.34, 242.11, 71.05], 0.7)
line([262.89, 70.34, 276.79, 71.05], 0.7)
dots(252.52, 153.7, r=9.85, d=0.82)
minmax(252.52, 163.36, l=(-10.44, -5.5), q=(5.64, 11.6))
say("SAMPLER", [244.13, 166.37, 260.7, 168.76])
frame([248.33, 181.19, 256.67, 224.4])
for t, a, b, y in (
    ("PEAK", 249.68, 255.73, 184.41),
    ("+10", 250.51, 254.51, 190.2),
    ("+6", 251.06, 253.97, 196.13),
    ("0", 251.79, 253.22, 202.05),
    ("-6", 251.25, 253.82, 207.97),
    ("-10", 250.7, 254.36, 213.89),
    ("-20", 250.42, 254.64, 219.82),
):
    say(t, [a, y, b, y + (1.51 if t == "PEAK" else 1.78)])
for t, a in (("1", 232.51), ("2", 264.7)):
    frame([a, 180.68, a + 7.78, 188.46], cr=1.0)
    say(t, [a + (2.2, 1.9)[t == "2"], 182.62, a + (4.5, 5.9)[t == "2"], 186.62])
XS = [229.66 + 0.35 + 4.4972 * k for k in range(11)]
for ks, w in ((range(1, 10), 0.35), ((0, 10), 0.7)):
    P.print(
        "printed_lines",
        [229.6, 243.8, 275.4, 269.6],
        "M4",
        points=[[round(XS[k], 2), a, round(XS[k], 2), b] for k in ks for a, b in ((243.85, 253.11), (260.31, 269.57))],
        line_mm=w,
        color=INK,
    )
line([3.96, 272.75, 501.04, 273.26], 0.5, note="fine white line along the front, from end to end")
say("▲", [407.53, 2.94, 410.07, 5.15])
say("POWER", [402.51, 6.23, 415.35, 8.61])


def lab(t, b):
    tag(t, b, dark=False)


lab("PHONES", [27.48, 276.12, 52.13, 280.47])
line([52.68, 278.13, 68.89, 278.47], 0.34)
say("LEVEL", [69.8, 277.57, 77.35, 279.33])
lab("MONITOR", [81.48, 276.12, 96.26, 280.47])
say("PAN", [100.6, 277.57, 105.9, 279.33])
lab("SPLIT CUE", [121.18, 276.12, 138.07, 280.47])
for k, (a, b, c, d) in enumerate(((342.6, 353.64, 367.71, 372.8), (399.4, 410.39, 424.46, 429.5))):
    say("LOW", [a, 277.55, a + 6.3, 279.4])
    lab(f"MIC {k + 1} EQ", [b, 276.12, c, 280.47])
    say("HI", [d, 277.57, d + 2.35, 279.33])
lab("MIC ECHO", [451.03, 276.12, 467.92, 280.47])
for a in (77.7, 96.74, 349.6, 368.6, 406.0, 425.4):
    P.print(
        "printed_lines",
        [a, 278.1, a + 3.4, 278.5],
        "M4",
        points=[[round(a + 1.35 * k, 2), 278.3, round(a + 1.35 * k + 0.67, 2), 278.3] for k in range(3)],
        line_mm=0.34,
        color=INK,
        note="dotted line",
    )
# ---- printing: front --------------------------------------------------------------------------------------------------------
ff = dict(src="M6", face="front")
P.brand([181.7, 26.7, 323.3, 37.4], "M6", "maker logo", face="front")
for n, x, t in FK:
    a, b, l, q = (
        ("CUE", "MASTER", (-11.4, -4.4), (6.55, 17.6)) if n == "phones_pan" else ("MIN", "MAX", (-11.3, -6.35), (6.55, 12.5))
    )
    minmax(x, 20.4, a, b, l, q, 1.78, **ff)
    dots(x, 29.84, r=9.85, d=0.82, big=() if n in ("phones_level", "mic_echo") else (0,), bd=1.37, **ff)
P.print(
    "printed_lines",
    [32.0, 29.5, 39.6, 30.1],
    "M6",
    face="front",
    points=[[round(32.1 + 1.24 * k, 2), 29.8, round(32.1 + 1.24 * k + 0.7, 2), 29.8] for k in range(6)],
    line_mm=0.4,
    color=INK,
    note="dotted line between the two sockets",
)
say("SPLIT CUE", [122.04, 38.21, 135.71, 40.07], **ff)
say("OFF", [124.0, 34.99, 128.1, 36.38], **ff)
say("ON", [130.0, 34.99, 133.1, 36.38], **ff)
P.print(
    "printed_dots", [126, 33, 132, 34], "FRONTU", face="front", points=[[126.05, 33.4], [131.55, 33.4]], dot_mm=0.7, color=INK
)
# ---- printing: rear ---------------------------------------------------------------------------------------------------------
rr = dict(src="M7", face="rear")
P.brand([8.3, 19.1, 67.5, 31.3], "M7", "maker logo and model name", face="rear")
for x in (72.85, 107.75, 144.9, 169.65, 311.55, 364.05, 395.2, 455.6):
    P.print(
        "printed_dots",
        [x - 0.4, 5.7, x + 0.4, 44.5],
        "M7",
        face="rear",
        points=[[x, round(6.05 + 1.313 * k, 2)] for k in range(30)],
        dot_mm=0.6,
        color=INK,
        note="dotted line between two groups",
    )
for t, *b in (
    ("MIC 1", 88.0, 41.0, 97.4, 43.55),
    ("MIC 2", 126.8, 41.35, 137.2, 43.95),
    ("AUX", 153.4, 41.35, 161.4, 43.95),
    ("MASTER OUT", 239.8, 41.35, 264.9, 43.95),
    ("BOOTH OUT", 325.0, 41.35, 348.2, 43.95),
    ("USB", 381.3, 31.5, 388.8, 34.1),
    ("POWER", 402.1, 31.5, 416.4, 34.1),
    ("5V DC 3A", 420.5, 31.5, 438.3, 34.1),
    ("UNBALANCED", 171.7, 6.2, 195.9, 8.5),
    ("BALANCED", 242.7, 6.2, 261.7, 8.5),
    ("L", 235.4, 6.2, 237.1, 8.4),
    ("R", 266.4, 6.2, 268.5, 8.4),
    ("L", 324.6, 5.75, 326.3, 8.0),
    ("R", 346.5, 5.75, 348.6, 8.0),
    ("R", 165.8, 17.2, 167.8, 19.5),
    ("L", 165.8, 31.2, 167.5, 33.5),
    ("R", 191.2, 17.2, 193.2, 19.5),
    ("L", 191.2, 31.2, 192.9, 33.5),
    ("STEREO", 204.2, 24.3, 213.3, 25.8),
    ("MONO", 195.2, 24.3, 202.6, 25.8),
):
    say(t, b, **rr)
P.print("printed_dots", [200, 22, 208, 23.5], "M7", face="rear", points=[[201.0, 22.75], [206.65, 22.75]], dot_mm=0.7, color=INK)
for L, b in (
    (("TIP: HOT", "RING: COLD", "SLEEVE: GND"), [126.3, 30.7, 138.1, 37.5]),
    (("TIP: HOT", "RING: COLD", "SLEEVE: GND"), [330.9, 30.7, 342.7, 37.5]),
    (("1: GND", "2: HOT", "3: COLD"), [281.5, 21.8, 289.2, 28.5]),
    (("1: GND", "2: HOT", "3: COLD"), [88.8, 6.8, 96.5, 13.5]),
):
    frame(b, 0.3, "M7", "rear")
    [say(t, [b[0] + 0.8, b[3] - 2.1 - 1.9 * k, b[2] - 0.9, b[3] - 0.9 - 1.9 * k], **rr) for k, t in enumerate(L)]
P.print("printed_icon", [301.2, 25.0, 304.3, 29.5], "M7", face="rear", icon="padlock (draw a plain one)", color=INK)
P.print("printed_icon", [423.1, 26.8, 435.0, 29.3], "M7", face="rear", icon="polarity: minus, ring round a dot, plus", color=INK)
P.brand([71.9, 26.2, 212.0, 37.9], "ENDS", "maker logo, light grey, 140 mm long", face="left")
P.brand([72.7, 26.2, 212.8, 37.9], "ENDS", "maker logo, light grey, 140 mm long", face="right")

# ---- spare parts ------------------------------------------------------------------------------------------------------------
import json

SH = {r["url"]: r for r in P.saved if "bigcommerce" in r["url"]}
PAGE = "https://instrumentalparts.com/denon-audio-and-dj-parts/denon-dj-mc4000-controller-spare-parts/"


def spare(part, number, bit, shows):
    P.spare(part, number, next(u for u in SH if bit in u), PAGE, shows)


spare("knob", "100-JC06-2634A", "100-JC06-2634A", "the small knob")
spare("encoder_knob", "100-7000-2736V", "100-7000-2736V", "the encoder knob")
spare("pitch_cap", "100-7K-3215", "knob-pitch-denon", "the hollow pitch cap")
spare("fader_cap", "100-22-2824", "100-22-2824", "the wedge cap with its white line")
spare(
    ["pad_hotcue", "key_shift", "key_sync", "key_cue", "key_play"],
    "604-JC06-660",
    "604-JC06-660",
    "eight keys in one milky moulding",
)
spare("key_cue_mixer", "100-7KC-2909", "button-small-cue", "the small CUE key with its milky body")
spare("pitch_cap", "418-MC4K-737", "418-MC4K-737", "the slider under the pitch cap")

P.gaps = [
    "Key colours are settled on a real running unit (LITV): CUE and VINYL red, PLAY green, hot cues, PAD MODE and TAP blue, SHIFT and loop keys white, KEY LOCK, LOAD, BACK and LOAD PREP orange. FLAT, HERO, METER and PADS agree. FEAT disagrees: CUE green, PLAY red, right hot cues pink, last loop key ROLL. EARLY and TOPANGLE are older still, with pink hot cues. The real key says RELOOP, as does the user guide p.5.",
    "SYNC blue and ECHO and TALK OVER amber are seen lit only on maker renders.",
    "Underside, end lettering and pitch cap height are read from used-unit photos through a camera fitted by hand on screws and edges (rest error about 1.3 px, 0.6 mm); these fits are not among the listed cameras.",
    "The three listed cameras are maker renders. The early one (TOPANGLE) carries other words, but the same places.",
    "The pitch cap stands 2.2 mm higher on the used unit than in the drawing and on the renders; the used unit is taken.",
    "No straight end view was found: both ends are measured on one used-unit photo (ENDS), taken at an angle.",
    "Right end: the picture ENDS shows it in its lower half; it is listed there as left.",
    "The thickness of the sheet, the fixing of the end cheeks and the screw lengths can not be seen.",
    "The maker changed the look before the start of sale: the oldest renders (EARLY, TOPANGLE) carry other words on some keys. This packet follows the manual, the straight-on render and three used units.",
    "Jog rim: silver on the used units and the early renders, dark grey on the newest renders. Silver is taken.",
    "The inside is known from one picture from below: main board, two smaller boards at the front, a metal plate over the rear half.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller in a low black metal-look case with silver jog wheels, milky keys and seven knobs on the front wall.",
    start_from="No measured sibling. The DDJ-SB3 packet has the same kind of layout; sockets are the shared ones.",
    new_shapes=[
        "Case with a full-height rear wall and a bottom tub that slopes in at the front and both ends.",
        "Jog rim with 18 round scoops and 18 fine grooves, in a bright ring.",
        "Hollow pitch cap with a narrow ridge.",
        "Milky keys with a black printed top.",
        "Knobs with a collar and 12 flutes, on the top and on the front wall.",
        "Cable hook with a silver thumb screw.",
    ],
)
P.play = [
    "FX 1 to 3 ON: effect on or off; the knob above sets its amount. BEATS and TAP: effect timing. With SHIFT: choose the effect.",
    "AUTO, X 1/2, X 2, RELOOP: loops. With SHIFT: AUTO 4, IN, OUT.",
    "Jog: scratch on the plate in VINYL mode, bend on the rim.",
    "HOT CUES: four cue points per deck; PAD MODE switches what the four keys do.",
    "SHIFT, SYNC, CUE, PLAY/PAUSE: transport.",
    "Pitch fader, KEY LOCK, PITCH BEND: tempo.",
    "LEVEL, HI, MID, LOW, FILTER, CUE and the channel fader: per channel. Crossfader: between the two decks.",
    "Library knob: turn to scroll, press to open; LOAD 1 and 2 put the track on a deck; BACK and LOAD PREP move through the list.",
    "Four SAMPLER keys and their level knob.",
    "MIC 1, MIC 2, ECHO, TALK OVER, and on the front wall LOW and HI for each microphone and the echo amount.",
    "MASTER, BOOTH, AUX: levels.",
    "Front: phones level, cue/master mix, SPLIT CUE.",
]
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json", note="")
for k, f in (
    ("FEAT", "feat"),
    ("HERO", "hero"),
    ("UNDER", "below"),
    ("ENDS", "ends"),
    ("EARLY", "early"),
    ("TOPANGLE", "topangle"),
):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
