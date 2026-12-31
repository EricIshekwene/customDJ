"""Gemini GMX packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
How the numbers were made: six photos (three of the maker, 3000 px; three plus one of a review unit) were solved together on 1587 printed marks
(0.36 to 0.71 px rest at 3000 px width), the scale comes from the published width of 514 mm. Places at panel level were read on pictures laid flat through
those cameras; heights by drawing each outline into three or four pictures at once until it sat on the edges."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("gemini-gmx", raw=os.environ.get("RAW", "/home/user/raw/gemini-gmx"), kit=KIT)
P.source("SPEC", url="https://www.geminisound.com/products/gmx", title="Maker product page: 514 x 281 x 64 mm, 3 kg", kind="page")
P.source("MAN", "manual/gemini_gmx.pdf", page=2, title="Manual (October 2014) p.2: list of controls")
P.source(
    "MDRAW",
    "manual/gemini_gmx.pdf",
    page=3,
    title="Manual p.3: line drawings of an earlier layout; outline of the case only",
    tag="drw",
    tol=1.0,
)
P.source("TOP", "sonovente_48916_2.jpg", title="Maker picture from straight above, 3000 px", tag="photo", tol=0.2)
P.source("HERO", "sonovente_48916_1.jpg", title="Maker picture, three-quarter view, 3000 px", tag="photo", tol=0.4)
P.source("REAR", "sonovente_48916_3.jpg", title="Maker picture of the rear, 3000 px", tag="photo", tol=0.5)
P.source(
    "B1",
    "bonedo_01_Gemini_GMX_Teaser.jpg",
    title="Review unit, three-quarter view from the front left (bonedo)",
    tag="photo",
    tol=0.4,
)
P.source("B2", "bonedo_02_Gemini_GMX.jpg", title="Review unit, high front view (bonedo)", tag="photo", tol=0.4)
P.source("B3", "bonedo_03_Gemini_GMX.jpg", title="Review unit, high rear view (bonedo)", tag="photo", tol=0.5)
P.source("B5", "bonedo_05_Gemini_GMX.jpg", title="Review unit from above (bonedo)", tag="photo", tol=0.25)
P.source("B6", "bonedo_06_Gemini_GMX.jpg", title="Review unit, right jog wheel close up (bonedo)")
P.source(
    "LIVE", "bonedo_Gemini_GMX_USB_Datentraeger.jpg", title="Review unit, rear with cables, USB stick in the top port (bonedo)"
)
P.source("CLOSE", "audiofanzine_gemini-dj-gmx-1734509.jpg", title="Real unit, close view of mixer, pads and jog (Audiofanzine)")
P.source("BAY", "musicmax_mm35148_38983-600x800.jpg", title="Front bay straight on (earlier version, same pieces)")
P.source("REAR2", "geminisound_medium_9abd3e79-328b-44fe-9c9c-af60bc88889b.jpg", title="Maker picture, rear sockets, 2400 px")

ph = lambda v, s="TOP", how=None, tol=0.2: photo(v, s, how, tol)
A4 = "outline drawn into the solved pictures HERO, REAR, B1 and B2 until it sat on the edges"
hp = lambda v, tol=0.4, how=A4: photo(v, "HERO+REAR+B1+B2", how, tol)

# ---- body ----------------------------------------------------------------------------------------------------------------
W = pub(514, "SPEC")
D = photo(
    272.6,
    "TOP+B3+B5",
    "front edge of the case at the level of the top face: 272.3, 271.9 and 272.9; the published 281 includes the cable clip and the power button at the rear",
    0.7,
)
CASE = photo(
    39.3,
    "REAR+B3+HERO+B2",
    "top face to the flat underside: 38.5 and 39.7 at the rear, 39.4 at the front, manual drawing 39.8",
    0.7,
)
FOOT = est(7.2, "never seen; published height 64 less the case (39.3) and the highest cap over the panel (17.5)", 2.0)
H = CASE + FOOT
Hf, Df, Wf, F0, C = float(H), float(D), float(W), float(FOOT), float(CASE)
P.identity = dict(
    brand="Gemini",
    model="GMX",
    maker="Gemini Sound Products (GCI Technologies)",
    category="all-in-one",
    decks=2,
    mixer_channels=2,
    year_released=pub(2014, "MAN", "manual dated October 2014; reviewed in 2015"),
    status="current on the maker site",
    naming='Show as "in the style of a 2-deck media controller"; never as the maker\'s product.',
    colours=["black panel, dark grey case"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=ph(10.7, "TOP", "outer corner seen from above", 0.5),
    published=dict(
        width_mm=W,
        depth_mm=pub(281, "SPEC", "over the cable clip and power button"),
        height_mm=pub(64, "SPEC", "over the caps"),
        weight_kg=pub(3.0, "SPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        end_cut_away=dict(
            run_mm=photo(19.5, "REAR+B3", "and manual drawing 19.5", 0.8),
            note="both ends are undercut: the end wall stops 24.2 mm below the top face, a slope runs in to 19.5 mm from the end at 31.6 mm, then straight down",
        ),
    ),
    feet=dict(
        count=4,
        dia_mm=12,
        centres_mm=[[45, 30], [469, 30], [45, 240], [469, 240]],
        note="ESTIMATE: no picture shows the feet or the underside",
    ),
    engine=dict(
        body_color="#4a4e52",
        face_color="#4a4e52",
        top_color="#303031",
        legend_color="#e6e6e6",
        legend_dim_color="#cfcfcf",
        top_roughness=0.5,
        top_metalness=0.1,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="black sheet with a fine brushed grain that runs left to right",
        finish="satin black, prints white and light blue",
        color="#303031",
        src="TOP",
    ),
    dict(part="case", material="ABS (est)", finish="fine matt texture", color="#4a4e52", src="B2"),
    dict(part="jog rim", material="plastic, silver paint", finish="satin silver", color="#a4a7a7", src="B6"),
]
P.specs = dict(
    power="DC 12 V 2.0 A (printed on the rear; the manual says 5 V)",
    weight_kg=3.0,
    media="USB stick on the top or at the rear, or MIDI and 24 bit audio over USB",
    jog="touch sensitive",
)
P.io = [
    dict(panel="top", what="USB type A under a flap", count=1),
    dict(panel="rear", what="USB type A", count=1),
    dict(panel="rear", what="USB type B to the computer", count=1),
    dict(panel="rear", what="DC in 12 V 2.0 A", count=1),
    dict(panel="rear", what="MASTER out, RCA pair", count=1),
    dict(panel="rear", what="BOOTH out, RCA pair", count=1),
    dict(panel="rear", what="MASTER out, balanced XLR", count=2),
    dict(panel="front", what="microphone in 6.35 mm", count=1),
    dict(panel="front", what="headphones 6.35 mm and 3.5 mm", count=2),
]
P.check("depth over the parts that stick out: case plus cable clip", Df + 7.5, 281, "SPEC", 1.0)
P.check("width of an XLR shell on the rear picture against its standard 24.0", 24.1, 24.0, "REAR", 1.5)
P.check("width of the USB B shell on the rear picture against its standard 12.0", 12.1, 12.0, "REAR", 2)
P.check("case height against the manual drawing (its width set to 514)", C, 39.8, "MDRAW", 2.5)
P.check("overall height (the foot height was chosen for it, so this is no proof)", Hf + 17.5, 64, "SPEC", 1)

# ---- case ------------------------------------------------------------------------------------------------------------------
w2, d2 = Wf / 2, Df / 2
RUN, Z1, Z2 = 19.5, C - 31.6, C - 24.2  # undercut ends: how far in, foot and head of the slope, above the underside
BAYX0, BAYX1, BAYD, BAYZ = 207.6, 307.4, 14.1, C - 8.0
arc = lambda cx, cz, r, a, b, n=6: [
    [
        round(cx + r * math.cos(math.radians(a + (b - a) * i / n)), 2),
        round(cz + r * math.sin(math.radians(a + (b - a) * i / n)), 2),
    ]
    for i in range(n + 1)
]
bay = (
    [[BAYX1 - 257, -2], [BAYX1 - 257, 5], [306.4 - 257, 20]]
    + arc(306.4 - 257 - 6.5, BAYZ - 6.5, 6.5, 0, 90)
    + arc(208.7 - 257 + 6.5, BAYZ - 6.5, 6.5, 90, 180)
    + [[208.7 - 257, 20], [BAYX0 - 257, 5], [BAYX0 - 257, -2]]
)
yy = lambda y: round(y - d2, 2)
xx = lambda x: round(x - w2, 2)
rear = lambda x, z: dict(at=[xx(x), 0, C + z], axis=[0, 1, 0])  # not used for boxes
case = [
    dict(inset=[[1.0, 0], [0, C - Z2 - 0.8], [0.25, C - Z2 - 0.2], [0.8, C - Z2]], w=Wf, d=Df, r=10.7, at=[0, 0, Z2]),
    dict(
        pts=[[-(w2 - RUN), 0], [w2 - RUN, 0], [w2 - RUN, Z1], [w2 - 8.3, Z2 + 0.3], [-(w2 - 8.3), Z2 + 0.3], [-(w2 - RUN), Z1]],
        d=Df,
        within=dict(side=[[-d2, 0], [d2 - 6.7, 0], [d2 - 1.6, Z2 + 0.3], [-d2, Z2 + 0.3]], w=Wf),
    ),
    dict(box=[Wf - 2.4, Df - 2.4, 5], r=9.6, at=[0, 0, C - 1.6], cut=True),
    dict(box=[Wf - 46, Df - 24, C - 4.6], r=3, at=[0, -1.5, 3], cut=True),
    dict(box=[Wf - 8, Df - 12, 12.6], r=6, at=[0, 0, C - 14.2], cut=True),
    # the bay for the front sockets and the well of the rear sockets
    dict(box=[106, 13.5, C - 2.5], at=[0.5, yy(263.3), 0.5]),
    dict(pts=bay, d=60, at=[0, yy(Df - BAYD + 30), 0], cut=True),
    dict(box=[106, 11, 34], at=[xx(239), yy(11.5), 3.2]),
    dict(box=[30.7, 9.2, 31.1], at=[xx(274.1), yy(0), C - 34.2], cut=True),
    dict(box=[69.9, 1.6, 31.1], at=[xx(223.8), yy(0), C - 34.2], cut=True),
    dict(cyl=[17.6, 30], at=[xx(239.5), yy(-17.5), C - 18.1], axis=[0, 1, 0], cut=True),
    dict(cyl=[17.6, 30], at=[xx(206.1), yy(-17.5), C - 18.1], axis=[0, 1, 0], cut=True),
    dict(cyl=[16.0, 20], at=[xx(439.6), yy(-14), C - 24.3], axis=[0, 1, 0], cut=True),
]
P.part(
    "case",
    "Case: rim, four walls and floor",
    "chassis",
    dict(w=W, d=D, h=CASE),
    dims=dict(
        rim_w=ph(1.2, "TOP", "light edge round the black plate", 0.3),
        joint=ph(0.3, "TOP", "dark line between rim and plate", 0.15),
        pocket_depth=est(1.6, "as deep as the plate is thick", 0.6),
        wall=est(3.0, "usual wall of a moulded case", 1),
        end_wall_h=photo(24.2, "REAR+B3", "23.7 to 24.5", 0.6),
        slope_run=photo(11.2, "REAR+B3", "from 8.3 to 19.5 mm in from the end", 0.8),
        slope_rise=photo(7.4, "REAR+B3", "from 31.6 to 24.2 below the top face", 0.7),
        end_lean=photo(1.0, "REAR+B3", "the end walls lean in below", 0.6),
        front_crease_below_top=photo(24.3, "HERO+B2", "line that divides the front wall", 0.8),
        front_upper_set_back=photo(1.6, "HERO+B1+B2", "at the crease", 0.8),
        front_lower_set_back=photo(6.7, "HERO+B1+B2", "at the lower edge; three points read 5.9 to 8.2", 1.2),
        bay_x0=photo(BAYX0, "B2+HERO+B1", "front bay, left side", 0.5),
        bay_x1=photo(BAYX1, "B2+HERO+B1", "front bay, right side", 0.5),
        bay_top_below_top_face=photo(8.0, "B2", "upper edge of the bay", 0.5),
        bay_corner_r=photo(6.5, "B2+BAY", "upper corners", 0.8),
        bay_depth=photo(BAYD, "B1+B2", "front edge to the wall with the sockets, triangulated on the 3.5 mm jack", 1.0),
        rca_well_x0=photo(258.7, "REAR", None, 0.5),
        rca_well_x1=photo(289.4, "REAR", None, 0.5),
        rca_well_top=photo(3.1, "REAR", "below the top face", 0.4),
        rca_well_bottom=photo(34.2, "REAR", "below the top face", 0.5),
        rca_well_depth=photo(4.6, "REAR+B3", "the black collars shift 1.5 mm between the two pictures", 1.2),
        xlr_field_x0=photo(188.8, "REAR", None, 0.5),
        xlr_field_depth=est(0.8, "only a thin dark edge can be seen", 0.4),
    ),
    profile=dict(what="heights from the flat underside of the case", c="photo", src="REAR+B3+HERO+B1+B2", tol=0.8, solids=case),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#4a4e52",
    finish="fine matt texture, dark blue grey",
    detail=[
        "Seen from above a light rim 1.2 mm wide runs round the black plate.",
        "Both ends are undercut: the end wall stops 24.2 mm below the top face; a slope leads to the narrower lower box.",
        "The front wall has a crease 24.3 mm below the top face; below it the wall leans in.",
        "The bay in the middle of the front is open below and holds the jacks and the MIC knob on a wall 14 mm further in.",
        "Rear: one frame round the sockets; its RCA half is a deep well, its XLR half is hardly sunk.",
        "Maker lettering on the front (both ends) and on the rear: blank zones.",
    ],
    refs=[
        ("REAR", "rear wall and both undercut ends"),
        ("B3", "the same on a real unit"),
        ("B2", "front wall, crease and bay"),
        ("B1", "front left corner"),
        ("HERO", "front wall and right end"),
        ("MDRAW", "outline of front and rear"),
    ],
    build=[
        "Rounded box for the upper 24 mm, prism with sloping ends for the lower 15 mm.",
        "Lean the front wall in below the crease.",
        "Cut the pocket for the top plate.",
        "Cut the front bay and the rear well.",
        "Round the outer top edge by 0.8 mm.",
    ],
    unknown=["the whole underside: feet, screws, vents, label", "whether top and bottom are two shells", "wall thickness"],
)
P.part(
    "top_plate",
    "Top plate",
    "plate",
    dict(w=W - 2.6, d=D - 2.6, h=est(1.6, "thickness not visible", 0.6)),
    dims=dict(corner_r=ph(9.5, "TOP", None, 0.5)),
    look=dict(type="plate"),
    material="black sheet, metal or plastic (not known)",
    colour="#303031",
    finish="satin black, fine brushed grain left to right",
    detail=["One plate from end to end, no seams.", "Level with the rim of the case, a fine dark joint round it."],
    refs=[
        ("TOP", "outline, every opening and print"),
        ("HERO", "brushed grain"),
        ("B5", "real unit"),
        ("CLOSE", "real unit, close"),
    ],
    build=[
        "Flat plate with rounded corners.",
        "Cut one opening for every control from assembly.json.",
        "Brushed texture along x.",
    ],
    unknown=["material", "thickness"],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=est(12, "not seen; usual size", 5), h=FOOT),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#0d0d0d",
    finish="matt",
    refs=[
        ("SPEC", "total height 64 mm, from which the foot height follows"),
        ("B2", "the unit stands clear of the table; the feet themselves are hidden"),
    ],
    build=["Plain cylinder until a picture of the underside turns up."],
    unknown=["shape, size, count and place: all estimated"],
)


# ---- keys ------------------------------------------------------------------------------------------------------------------
def crown(w, d, edge, top, rnd):
    t = [i / 8 - 1 for i in range(17)]
    return [
        dict(
            side=[[-d / 2, 0]] + [[round(u * d / 2, 3), round(edge + (top - edge) * (1 - u * u), 3)] for u in t] + [[d / 2, 0]],
            w=w,
            round=rnd,
        )
    ]


BLUE = "#18a4f0"
OFFW = "Off, the key is milky white."


def key(
    id,
    name,
    w,
    d,
    edge,
    top,
    rnd,
    colour,
    finish,
    refs,
    light=None,
    open=(15.5, 11.5),
    extra=(),
    detail=(),
    kind="button",
    look=None,
    **kw,
):
    P.part(
        id,
        name,
        kind,
        dict(w=ph(w, "TOP+HERO", None, 0.4), d=ph(d, "TOP+HERO", None, 0.4), h=hp(top, 0.4)),
        dims=dict(
            opening_w=ph(open[0], "TOP+B5", "mean of all openings of this size", 0.15),
            opening_d=ph(open[1], "TOP+B5", "mean of all openings of this size", 0.15),
            opening_corner_r=ph(0.6, "TOP", None, 0.3),
            edge_h=hp(edge, 0.4),
        ),
        look=dict(
            dict(type="button", style="rubber" if not light else "lit", cap_color=colour, hole=dict(w=open[0], d=open[1])),
            **({"light": light} if light else {}),
            **(look or {}),
        ),
        profile=dict(
            what="top bent about the long axis like a piece of a cylinder; heights from the panel",
            c="photo",
            src="HERO+REAR+B1+B2",
            tol=0.4,
            solids=crown(w, d, edge, top, rnd) + list(extra),
        ),
        colour=colour,
        finish=finish,
        material="plastic" if not light else "milky translucent plastic",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3)),
        light=dict(colour=light, where="the whole key") if light else None,
        detail=list(detail),
        refs=refs,
        build=[
            "Block whose top is a shallow arch from front to rear.",
            "Round the edges.",
            "Opening in the plate 0.3 to 0.6 mm wider all round, black below.",
        ],
        unknown=["depth of the well"],
        **kw,
    )


key(
    "key_dark",
    "Black key",
    14.4,
    10.6,
    0.8,
    2.1,
    0.25,
    "#1b1b1c",
    "satin black",
    [("TOP", "thirteen of these from above"), ("HERO", "arched top"), ("REAR", "height"), ("CLOSE", "real unit")],
    detail=["The arch gives a soft light band across the middle."],
)
key(
    "key_midi",
    "MIDI key",
    14.4,
    10.6,
    0.8,
    2.1,
    0.25,
    "#1b1b1c",
    "satin black, blue see-through lettering",
    [("TOP", "lit lettering"), ("CLOSE", "real unit, switched off"), ("B2", "front view")],
    detail=["The same key as the black ones, with lettering that lights blue."],
    look=dict(light=BLUE),
)
key(
    "key_lit",
    "White lit key",
    14.9,
    11.0,
    1.1,
    2.4,
    0.6,
    "#e4e6e8",
    "satin, translucent",
    [("TOP", "lit"), ("HERO", "lit, rounded edges"), ("B1", "switched off: white"), ("CLOSE", "real unit")],
    BLUE,
    detail=[OFFW, "Lit, the middle is nearly white (#b8dcf5) and the edges are strong blue."],
)
key(
    "key_phones",
    "Headphone cue key",
    14.9,
    11.2,
    1.3,
    2.4,
    0.5,
    "#e4e6e8",
    "translucent frame, gloss black window with a headphone symbol",
    [("TOP", "both keys, lit"), ("HERO", "frame and black window"), ("B2", "switched off"), ("CLOSE", "real unit")],
    BLUE,
    extra=[
        dict(
            side=[[-3.4, 1.9], [-3.4, 2.05], [-1.7, 2.35], [0, 2.46], [1.7, 2.35], [3.4, 2.05], [3.4, 1.9]],
            w=11.0,
            colour="#08090b",
        )
    ],
    detail=[OFFW, "Black window 11.0 x 6.8 mm on top; frame and symbol light blue."],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=ph(20.4, "TOP+HERO", None, 0.3), d=ph(20.2, "TOP+HERO", None, 0.3), h=hp(2.6, 0.5)),
    dims=dict(
        opening_w=ph(21.0, "TOP+B5", "mean of 16", 0.3),
        opening_d=ph(20.6, "TOP+B5", "mean of 16", 0.3),
        edge_h=hp(2.0, 0.5),
        corner_r=ph(1.2, "TOP", None, 0.4),
    ),
    look=dict(
        type="performance_pad", style="pad_rgb", light=BLUE, photo_color="#e4e6e8", cap_color="#e4e6e8", hole=dict(w=21.0, d=20.6)
    ),
    profile=dict(
        what="rounded block with a slightly domed top; heights from the panel",
        c="photo",
        src="HERO+REAR+B1+B2",
        tol=0.5,
        solids=[dict(inset=[[0, 0], [0.1, 1.6], [0.35, 2.0], [1.2, 2.25], [4, 2.5], [7, 2.6]], w=20.4, d=20.2, r=1.2)],
    ),
    material="milky translucent plastic or silicone (not known)",
    colour="#e4e6e8",
    finish="satin",
    light=dict(colour=BLUE, where="a round, nearly white glow (#bfe0f7) that turns strong blue in the four corners"),
    detail=[OFFW],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "switch under the pad", 0.3)),
    refs=[("TOP", "sixteen pads, lit"), ("HERO", "sides and corners"), ("CLOSE", "real unit, switched off")],
    build=["Rounded block, top edge softened.", "Emission strongest in a circle of 17 mm."],
    unknown=["depth of the well"],
)


def transport(id, name, light):
    P.part(
        id,
        name,
        "button",
        dict(dia=ph(23.9, "TOP+HERO+B2", None, 0.4), h=hp(2.4, 0.4)),
        dims=dict(opening_dia=ph(25.6, "TOP+B5", "circle fit on four holes: 25.59 to 25.63", 0.15), top_bevel=hp(0.7, 0.3)),
        look=dict(type="button", style="transport", light=light, cap_color="#1c1c1d", hole_dia=25.6),
        profile=dict(
            kind="revolve",
            rz=[[11.95, 0], [11.95, 1.6], [11.75, 2.0], [11.3, 2.3], [10.8, 2.4]],
            base="panel",
            c="photo",
            src="HERO+REAR+B1+B2",
            tol=0.4,
        ),
        material="plastic",
        colour="#1c1c1d",
        finish="satin black, flat top with a rounded edge",
        detail=[
            "Only the lettering lights (colour in look.light); the cap stays black.",
            "Switched off, the lettering is light grey.",
        ],
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
        refs=[("TOP", "from above"), ("HERO", "edge"), ("B2", "switched off"), ("B6", "real unit, lit")],
        build=["Low cylinder with a rounded edge.", "Lettering lies in the surface."],
        unknown=["depth of the well"],
    )


transport("key_cue", "CUE key", "#fb5054")
transport("key_play", "PLAY / PAUSE key", "#14dd8a")


# ---- knobs, caps, switch -----------------------------------------------------------------------------------------------------
def flutes(n, r0, r1, h, cut, dia, z=0.0, first=15):
    # n round grooves that follow a tapered side: r0 below, r1 above
    L = []
    for i in range(n):
        a = math.radians(first + 360 / n * i)
        q0, q1 = r0 - cut + dia / 2, r1 - cut + dia / 2
        s, c = math.sin(a), math.cos(a)
        L.append(
            dict(
                cyl=[dia, math.hypot(h, q0 - q1) + 3],
                at=[round(q0 * s, 3), round(-q0 * c, 3), z],
                axis=[round((q1 - q0) * s, 4), round(-(q1 - q0) * c, 4), h],
                cut=True,
            )
        )
    return L


WHITE = "#f0f0f0"
KNOB = [[6.6, 0], [6.55, 0.5], [6.15, 0.9], [5.5, 14.4], [5.35, 14.8], [5.0, 15.1]]
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=hp(12.3, 0.3, "fluted body at its foot"),
        skirt_dia=hp(13.2, 0.3),
        h=hp(15.1, 0.6, "top edge redrawn over four pictures: maker unit HERO 15.4, REAR 14.9; review unit B1 and B2 14.8"),
        top_dia=hp(10.0, 0.4),
    ),
    dims=dict(
        opening_dia=ph(16.8, "TOP+B5", "circle fit on nine holes: 16.77 to 16.86", 0.1),
        body_dia_top=hp(11.0, 0.3),
        flute_count=ph(12, "TOP", "scallops counted on the lower half", 0),
        flute_depth=est(0.35, "wavy outline of the top", 0.15),
        pointer_w=ph(1.0, "TOP", None, 0.15),
        pointer_len=ph(5.2, "TOP", "on the top, from the edge", 0.4),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#1a1a1b", body_color="#0f0f10", ribs=12, hole_dia=16.8),
    profile=dict(
        what="turned body with 12 round grooves and a white line; the skirt ring sits at panel level in a hole of 16.8 mm",
        c="photo",
        src="HERO+REAR+B1+B2",
        tol=0.4,
        solids=[dict(rz=KNOB)]
        + flutes(12, 6.15, 5.4, 13.9, 0.35, 2.6, 1.0)
        + [
            dict(box=[1.0, 5.2, 0.3], at=[0, -2.75, 14.95], colour=WHITE),
            dict(box=[1.0, 0.5, 13.9], at=[0, -6.02, 0.9], axis=[0, 0.047, 1], colour=WHITE),
        ],
    ),
    material="plastic, soft touch (est)",
    colour="#1a1a1b",
    finish="matt black, white pointer",
    detail=[
        "12 flutes from the skirt to the top.",
        "The white line runs over the top and down the whole side.",
        "A dark ring gap 1.8 mm wide lies between skirt and plate.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=ph(300, "TOP", "end marks at -150 and +150 degrees", 3)),
    mount="push fit on a 6 mm shaft (est)",
    refs=[("TOP", "from above, with scales"), ("HERO", "side"), ("REAR", "height"), ("CLOSE", "real unit")],
    build=[
        "Revolve the profile.",
        "Cut 12 round flutes that follow the taper.",
        "Add the white line.",
        "Hole of 16.8 mm in the plate, black below.",
    ],
    unknown=["shaft bore", "depth of the hole round the knob"],
)
P.part(
    "browse_knob",
    "Browse knob",
    "encoder",
    dict(dia=hp(19.0, 0.3), h=hp(12.8, 0.6), top_dia=hp(14.2, 0.5, "flat top inside the slope")),
    dims=dict(
        opening_dia=ph(22.8, "TOP+B5", "circle fit: 22.69 to 22.88", 0.2),
        shoulder_h=hp(10.0, 0.4),
        groove_count=ph(12, "TOP", "dimples 29 to 30 degrees apart", 0),
        groove_w=ph(0.8, "HERO+REAR", None, 0.3),
    ),
    look=dict(type="encoder", style="encoder fluted", cap_color="#1a1a1b", ribs=12, hole_dia=22.8),
    profile=dict(
        what="turned body, sloping shoulder, slightly domed top, 12 fine grooves",
        c="photo",
        src="HERO+REAR+B1+B2",
        tol=0.5,
        solids=[dict(rz=[[9.5, 0], [9.2, 10.0], [8.9, 10.5], [7.3, 11.9], [6.6, 12.25], [4, 12.6], [2, 12.75], [0.4, 12.8]])]
        + flutes(12, 9.5, 9.2, 9.0, 0.35, 0.8, 0.6, 0),
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, top smooth",
    detail=["12 fine grooves end in small bright dimples under the shoulder.", "No pointer."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[("REAR", "side view"), ("HERO", "shoulder and dimples"), ("TOP", "from above"), ("CLOSE", "real unit")],
    build=["Revolve the profile.", "Cut 12 grooves.", "Hole of 22.8 mm in the plate, black below."],
    unknown=["detents per turn"],
)
NAR = [
    [-4.55, 1.2],
    [4.55, 1.2],
    [3.9, 3.2],
    [3.4, 6.7],
    [3.0, 10.7],
    [2.75, 15.0],
    [2.55, 15.6],
    [2.2, 15.9],
    [-2.2, 15.9],
    [-2.55, 15.6],
    [-2.75, 15.0],
    [-3.0, 10.7],
    [-3.4, 6.7],
    [-3.9, 3.2],
]
WID = [[-9.75, 1.2], [9.75, 1.2], [9.35, 15.2], [8.9, 15.9], [-8.9, 15.9], [-9.35, 15.2]]
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=hp(19.5, 0.3),
            d=hp(9.1, 0.4),
            h=hp(15.9, 0.8, "top above the panel: 15.1 to 16.5; the two channel caps of the maker unit stand up to 2 mm higher"),
            color="#1d1d1e",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    dims=dict(base_above_panel=hp(1.2, 0.7), top_w=hp(18.7, 0.3), top_d=hp(5.3, 0.3), line_w=ph(1.0, "TOP", None, 0.2)),
    look=dict(type="channel_fader"),
    profile=dict(
        what="saddle: seen from the end it narrows in a hollow curve from 9.1 to 5.3 mm; heights from the panel, underside at 1.2",
        c="photo",
        src="HERO+REAR+B1+B2",
        tol=0.5,
        solids=[
            dict(box=[4.0, 1.4, 2.5], colour="#0b0b0c"),
            dict(side=NAR, w=22, within=dict(pts=WID, d=20), round=0.3),
            dict(box=[18.3, 1.0, 0.3], at=[0, 0, 15.68], colour=WHITE),
        ]
        + [dict(box=[0.4, 1.0, 14.2], at=[s * 9.68, 0, 1.4], axis=[-s * 0.029, 0, 1], colour=WHITE) for s in (-1, 1)],
    ),
    material="plastic",
    colour="#1d1d1e",
    finish="satin black",
    detail=[
        "The white line runs over the top and down both ends.",
        "The same cap on both tempo sliders, both channel faders and the crossfader.",
        "A shadow under it: it does not touch the panel.",
    ],
    motion=dict(kind="slide", travel_mm=pub(60, "MAN", "the manual calls them 60 mm faders")),
    refs=[
        ("HERO", "three caps at an angle"),
        ("REAR", "crossfader cap end on, channel caps broadside"),
        ("B2", "end and side"),
        ("CLOSE", "real unit"),
    ],
    build=[
        "Prism from the end outline, sides leaning in slightly.",
        "Add the white line over the top and both ends.",
        "Thin stem in the slot.",
    ],
    unknown=["fit on the stem"],
)
P.part(
    "cue_switch",
    "CUE / MSTR slide switch",
    "switch",
    dict(
        w=ph(9.2, "TOP", None, 0.2),
        d=ph(4.7, "TOP", None, 0.2),
        h=est(0.7, "the knob just rises over the plate on HERO and B2", 0.5),
    ),
    dims=dict(
        opening_w=ph(9.2, "TOP", None, 0.2),
        opening_d=ph(4.7, "TOP", None, 0.2),
        knob_w=ph(3.5, "TOP", None, 0.3),
        knob_offset=ph(1.9, "TOP", "left of the middle in the CUE position", 0.3),
    ),
    look=dict(type="switch", style="slide"),
    profile=dict(
        what="knob in its window, left position",
        c="photo",
        src="TOP",
        tol=0.4,
        solids=[
            dict(box=[9.0, 4.5, 0.1], at=[0, 0, -1.4], colour="#4a4a4b"),
            dict(box=[3.5, 4.2, 2.2], r=0.2, at=[-1.9, 0, -1.5]),
            dict(box=[0.5, 3.8, 0.1], at=[-1.9, 0, 0.66], colour=WHITE),
        ],
    ),
    material="plastic",
    colour="#2a2a2b",
    finish="satin",
    detail=["Small sliding knob with a white line across it.", "The free half of the window shows a grey floor."],
    motion=dict(kind="slide", travel_mm=ph(3.8, "TOP", "width of the free half", 0.4)),
    refs=[("TOP", "from above"), ("HERO", "at an angle"), ("B2", "front view")],
    build=["Window in the plate.", "Knob with a white line."],
    unknown=["depth of the floor"],
)
P.part(
    "usb_flap",
    "Rubber flap over the top USB port",
    "panel",
    dict(w=ph(19.9, "TOP+HERO", None, 0.3), d=ph(15.1, "TOP+HERO", None, 0.3), h=hp(2.6, 0.6)),
    dims=dict(
        opening_w=ph(20.3, "TOP+B5", None, 0.2),
        opening_d=ph(15.6, "TOP+B5", None, 0.2),
        flap_h=hp(1.5, 0.4),
        tab_r=ph(5.4, "TOP", None, 0.4),
    ),
    look=dict(type="button", style="rubber", cap_color="#242425"),
    profile=dict(
        what="flat flap with a raised half-round finger tab at its front edge",
        c="photo",
        src="HERO+REAR+TOP",
        tol=0.5,
        solids=[
            dict(inset=[[0, 0], [0, 1.2], [0.35, 1.5]], w=19.9, d=15.1, r=0.8),
            dict(rz=[[5.4, 0], [5.4, 1.5], [4.6, 2.1], [3, 2.45], [0.4, 2.6]], at=[0, 7.4, 0], within=dict(box=[14, 15.1, 6])),
        ],
    ),
    material="rubber (est)",
    colour="#242425",
    finish="matt black",
    detail=["Covers a USB type A socket that points up; a stick then stands upright in the panel (LIVE)."],
    motion=dict(kind="hinge", axis="x", note="opens from the front; hinge side not seen"),
    refs=[("TOP", "from above"), ("HERO", "finger tab"), ("LIVE", "open, with a stick in the port"), ("REAR", "height")],
    build=["Flat pad with a small edge.", "Half dome at the front edge."],
    unknown=["the socket below it: no picture without the flap"],
)
P.part(
    "screen",
    "Display window",
    "display",
    dict(
        w=ph(96.3, "TOP+B5", "both windows", 0.2),
        d=ph(36.2, "TOP+B5", "both windows", 0.25),
        h=est(0.1, "flush with the plate on every picture", 0.3),
    ),
    dims=dict(
        opening_w=ph(96.6, "TOP", "fine dark gap", 0.3),
        opening_d=ph(36.5, "TOP", "fine dark gap", 0.3),
        corner_r=ph(2.7, "TOP", None, 0.4),
        lcd_w=ph(54.5, "TOP", "lit field, both displays", 0.3),
        lcd_d=ph(27.5, "TOP", "lit field, both displays", 0.3),
        lcd_offset_x=ph(-0.2, "TOP", "middle of the lit field from the middle of the window", 0.3),
        lcd_offset_y=ph(0.5, "TOP", "middle of the lit field from the middle of the window", 0.3),
    ),
    look=dict(type="display", style="lcd", screen=dict(w=54.5, d=27.5), color="#050505"),
    material="gloss black acrylic (est)",
    colour="#060607",
    finish="gloss",
    light=dict(colour="#5fe6ff", where="dot characters light cyan on dark navy (#030527); on the review unit light grey blue"),
    detail=["The lit field is much narrower than the window.", "Shows deck time, BPM, pitch, track name and a wave."],
    refs=[("TOP", "both displays switched on"), ("HERO", "angled"), ("CLOSE", "real unit, switched off"), ("B5", "real unit")],
    build=["Gloss black plate with rounded corners, flush.", "Emissive field 54.5 x 27.5 mm."],
    unknown=["display type and pixel count"],
)
P.part(
    "led_red",
    "Lock indicator, red LED",
    "led",
    dict(dia=ph(3.0, "TOP+HERO", None, 0.2), h=hp(1.2, 0.4)),
    dims=dict(opening_dia=ph(3.5, "TOP", None, 0.2)),
    look=dict(type="led", color="#ff1a1a"),
    profile=dict(
        kind="revolve",
        rz=[[1.5, 0], [1.5, 0.2], [1.3, 0.7], [0.8, 1.05], [0.1, 1.2]],
        base="panel",
        c="photo",
        src="HERO+REAR",
        tol=0.4,
    ),
    material="red tinted epoxy",
    colour="#c8141c",
    finish="gloss",
    light=dict(colour="#ff1a1a", where="whole dome"),
    refs=[("TOP", "lit"), ("HERO", "dome"), ("REAR", "dome from behind")],
    build=["3 mm LED dome in a 3.5 mm hole."],
    standard="led-3mm",
)
for n, c, q in (("red", "#f3373d", "two upper"), ("green", "#04dd9d", "five lower")):
    P.part(
        f"meter_{n}",
        f"Level meter window, {n}",
        "led",
        dict(w=ph(2.6, "TOP", None, 0.15), d=ph(3.6, "TOP", None, 0.15), h=est(0.05, "flush with the plate", 0.1)),
        dims=dict(opening_w=ph(2.6, "TOP", None, 0.15), opening_d=ph(3.6, "TOP", None, 0.15)),
        look=dict(type="led", color=c, shape="rect"),
        material="translucent window",
        colour="#7e8c96",
        finish="flush, switched off grey blue",
        light=dict(colour=c, where="whole window"),
        detail=[f"The {q} of each row of seven."],
        refs=[("TOP", "lit"), ("B5", "switched off"), ("HERO", "lit")],
        build=["Small flush window, evenly lit."],
    )

# ---- jog -------------------------------------------------------------------------------------------------------------------
RIM = [[57.2, 0.2], [57.1, 0.9], [56.2, 2.6], [54.7, 5.4], [54.1, 6.4], [53.0, 6.9], [52.3, 7.0]]


def scoop(a):
    a = math.radians(a)
    r = 84.1
    return dict(
        cyl=[59.4, 9],
        at=[round(r * math.sin(a), 2), round(-r * math.cos(a), 2), 4.6],
        axis=[round(-0.1 * math.sin(a), 4), round(0.1 * math.cos(a), 4), 1],
        cut=True,
    )


P.part(
    "jog_rim",
    "Jog wheel, silver rim with nine scoops",
    "jog",
    dict(
        dia=hp(114.4, 0.5),
        top_dia=ph(104.0, "HERO+B2+REAR", "edge of the black plate", 0.3),
        h=hp(7.0, 0.3, "solved together with the six cameras on the white ring of both jogs"),
        recess_dia=ph(118.0, "TOP+B5", "circle fit: 117.9 to 118.1", 0.2),
    ),
    dims=dict(
        opening_dia=ph(118.0, "TOP+B5", "circle fit: 117.9 to 118.1", 0.2),
        chamfer_outer_dia=hp(108.4, 1.0),
        scoop_count=ph(9, "TOP", "40 degrees apart", 0),
        first_scoop_deg=ph(26, "TOP", "left jog, clockwise from the rear edge; the wheel turns", 3),
        scoop_len=ph(18.7, "TOP", None, 1.0),
        scoop_depth=est(2.2, "shaded floor of the scoops", 0.6),
        scoop_ledge_h=hp(1.6, 0.6, "lower end of the scoops"),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact scalloped metal",
        top_finish="flat black",
        top_color="#39393a",
        rim_color="#a4a7a7",
        hub_color="#39393a",
        scallops=9,
        scallop_len_mm=18.7,
    ),
    profile=dict(
        what="turned rim with nine scoops; heights from the panel",
        c="photo",
        src="HERO+REAR+B2+TOP",
        tol=0.6,
        solids=[dict(rz=RIM)] + [scoop(26 + 40 * i) for i in range(9)],
    ),
    material="plastic",
    colour="#a4a7a7",
    finish="satin silver paint",
    detail=[
        "Bright chamfer 2 mm wide at the top, below it a side that widens in a hollow curve.",
        "Nine shallow scoops, each ends in a sharp ledge above the foot.",
        "Black gap 1.8 mm wide round the foot.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="touch sensitive top"),
    refs=[
        ("TOP", "nine scoops from above"),
        ("HERO", "rim and scoops"),
        ("B6", "real unit, close"),
        ("REAR", "side"),
        ("CLOSE", "real unit"),
    ],
    build=[
        "Revolve the rim.",
        "Cut nine scoops with a big leaning cylinder, 59.4 mm across: deepest at the ledge, running out below the bright chamfer.",
        "Hole of 118 mm in the plate, black below.",
    ],
    unknown=["exact depth of a scoop", "depth of the well"],
)
P.part(
    "jog_plate",
    "Jog wheel, black top plate",
    "jog",
    dict(dia=ph(104.0, "HERO+B2+REAR", None, 0.3), h=est(0.3, "thin disc, level with the rim", 0.3)),
    dims=dict(ring_outer_dia=ph(40.8, "TOP+HERO", "white ring", 0.4), ring_inner_dia=ph(38.2, "TOP+HERO", "white ring", 0.4)),
    look=dict(type="jog_plate"),
    material="plastic or metal disc (not known)",
    colour="#39393a",
    finish="satin black, very smooth",
    detail=["White ring in the middle, 1.3 mm wide. Inside it stands the maker sign: leave blank."],
    refs=[("TOP", "from above"), ("B6", "real unit, close"), ("HERO", "at an angle")],
    build=["Flat disc let into the rim.", "Print the white ring only."],
    unknown=["thickness"],
)


# ---- rear and front pieces ---------------------------------------------------------------------------------------------------
def rca(id, name, tip):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=photo(8.3, "REAR+B3", None, 0.3),
            protrude=photo(7.0, "REAR+B3", "from the floor of the well; the tip stands about 2.4 mm in front of the wall", 1.2),
        ),
        dims=dict(collar_dia=photo(11.8, "REAR+B3", "black collar", 0.3)),
        look=dict(type="socket", style="rca"),
        profile=dict(
            what="from the floor of the well outward",
            c="photo",
            src="REAR+B3",
            tol=1.0,
            solids=[
                dict(rz=[[1.7, 0], [3.45, 0], [3.45, 6.5], [1.7, 6.5], [1.7, 0]], colour=tip),
                dict(cyl=[11.8, 1.6], colour="#0b0b0c"),
                dict(rz=[[3.45, 0], [4.15, 0], [4.15, 6.8], [3.95, 7.0], [3.45, 7.0], [3.45, 0]], colour="#c9c9ca", metal=True),
                dict(cyl=[3.4, 4.5], colour="#050505"),
            ],
        ),
        material="nickel plated shell, plastic insulator",
        colour=tip,
        finish="bright",
        refs=[("REAR", "four sockets"), ("B3", "real unit"), ("REAR2", "maker close view")],
        build=["Black collar on the floor of the well.", "Nickel tube with a coloured insulator."],
        standard="rca-jack",
    )


rca("rca_white", "RCA socket, white", "#e8e8e8")
rca("rca_red", "RCA socket, red", "#d3161e")
P.part(
    "xlr_male",
    "XLR output, male, 3 pins",
    "socket",
    dict(dia=photo(24.1, "REAR+B3", "both sockets, both pictures: 24.1 to 24.3", 0.2), protrude=est(1.4, "low shell edge", 0.8)),
    dims=dict(
        cavity_dia=photo(17.6, "REAR", None, 0.5),
        cavity_depth=est(13, "usual depth of a male chassis socket", 3),
        pin_dia=est(2.4, "XLR standard pin", 0.2),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        what="from the panel outward; the cavity lies behind it",
        c="photo",
        src="REAR+B3",
        tol=0.8,
        solids=[
            dict(
                rz=[[8.8, -12.5], [12.05, -0.2], [12.05, 0.8], [11.4, 1.4], [9.6, 1.4], [8.8, 0.4], [8.8, -12.5]],
                colour="#111112",
            ),
            dict(cyl=[17.5, 0.5], at=[0, 0, -12.9], colour="#0a0a0b"),
        ]
        + [
            dict(cyl=[2.4, 10.5], at=[x, y, -12.5], colour="#cfcfd0", metal=True)
            for x, y in ((-3.7, -1.9), (3.8, -1.9), (0, 1.9))
        ],
    ),
    material="black plastic shell, silvered pins",
    colour="#111112",
    finish="satin black",
    detail=["No flange plate: the shell sits in the panel, two screws hold it from outside.", "A key slot at the top."],
    refs=[("REAR", "both sockets"), ("B3", "real unit"), ("REAR2", "maker close view")],
    build=["Ring round a deep black cavity.", "Three pins."],
    standard="xlr-3-male-chassis",
    unknown=["depth of the cavity"],
)
P.part(
    "screw",
    "Socket screw, pan head",
    "screw",
    dict(dia=photo(5.8, "REAR", "five heads", 0.3), h=est(1.8, "usual pan head", 0.5)),
    look=dict(type="screw"),
    profile=dict(
        what="head only",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(cyl=[5.8, 1.8], bevel=0.7),
            dict(box=[3.2, 0.8, 2], at=[0, 0, 1.0], cut=True),
            dict(box=[0.8, 3.2, 2], at=[0, 0, 1.0], cut=True),
        ],
    ),
    material="steel",
    colour="#141415",
    finish="black, cross recess",
    refs=[("REAR", "five screws round the sockets"), ("B3", "real unit")],
    build=["Pan head with a cross recess."],
    unknown=["thread"],
)
P.part(
    "usb_a",
    "USB type A socket",
    "socket",
    dict(
        w=photo(14.6, "REAR+B3", "metal shell with its lips", 0.4),
        hgt=photo(7.2, "REAR+B3", None, 0.4),
        protrude=est(0.4, "level with the wall", 0.4),
    ),
    dims=dict(cut_w=photo(15.2, "REAR+B3", "opening in the wall", 0.3), cut_h=photo(7.6, "REAR+B3", "opening in the wall", 0.3)),
    look=dict(type="socket", style="usb_a"),
    profile=dict(
        what="from the wall outward",
        c="photo",
        src="REAR+B3",
        tol=0.4,
        solids=[
            dict(box=[15.2, 7.6, 0.05], colour="#080808"),
            dict(box=[13.6, 6.4, 0.4], r=0.6),
            dict(box=[12.2, 4.8, 1], at=[0, 0, -0.05], cut=True),
            dict(box=[12.2, 4.8, 0.08], colour="#0a0a0a"),
            dict(box=[10.8, 1.9, 0.3], at=[0, -0.6, 0.05], colour="#e9e9ea"),
        ],
    ),
    standard="usb-a-receptacle",
    material="nickel plated steel",
    colour="#c4c5c7",
    finish="bright",
    refs=[("REAR", "rear"), ("B3", "real unit"), ("LIVE", "with a plug in it")],
    build=["Shell with a white tongue."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(12.1, "REAR+B3", None, 0.3), hgt=photo(11.0, "REAR+B3", None, 0.3), protrude=est(0.4, "level with the wall", 0.4)
    ),
    dims=dict(cut_w=photo(12.9, "REAR+B3", "opening in the wall", 0.3), cut_h=photo(11.4, "REAR+B3", "opening in the wall", 0.3)),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        what="from the wall outward",
        c="photo",
        src="REAR+B3",
        tol=0.4,
        solids=[
            dict(box=[12.9, 11.4, 0.05], colour="#080808"),
            dict(box=[12.1, 11.0, 0.4], r=0.3),
            dict(
                pts=[[-4.2, -3.9], [4.2, -3.9], [4.2, 2.2], [2.6, 3.9], [-2.6, 3.9], [-4.2, 2.2]],
                d=2,
                at=[0, 0, 0.95],
                axis=[0, 1, 0],
                cut=True,
            ),
            dict(box=[8.4, 7.8, 0.06], colour="#17303a"),
            dict(box=[5.2, 3.0, 0.3], colour="#dfeef0"),
        ],
    ),
    standard="usb-b-receptacle",
    material="white plastic in a nickel shell",
    colour="#d9dad6",
    finish="satin",
    refs=[("REAR", "rear"), ("B3", "real unit"), ("LIVE", "with a plug in it")],
    build=["Shell, bevelled opening, tongue."],
)
P.part(
    "dc_jack",
    "DC power jack",
    "socket",
    dict(
        w=photo(10.0, "REAR+B3", None, 0.3), hgt=photo(11.4, "REAR+B3", None, 0.3), protrude=est(0.3, "level with the wall", 0.4)
    ),
    dims=dict(hole_dia=photo(6.2, "REAR+B3", None, 0.4), hole_above_middle=photo(1.0, "REAR", None, 0.4)),
    look=dict(type="socket", style="dc"),
    profile=dict(
        what="from the wall outward",
        c="photo",
        src="REAR+B3",
        tol=0.4,
        solids=[
            dict(box=[10.0, 11.4, 0.3], r=0.2),
            dict(cyl=[6.2, 2], at=[0, -1.0, -0.05], cut=True),
            dict(cyl=[6.2, 0.08], at=[0, -1.0, 0], colour="#030303"),
            dict(cyl=[2.0, 0.28], at=[0, -1.0, 0], colour="#bdbdbd", metal=True),
        ],
    ),
    standard="dc-jack-5.5-2.1",
    material="black plastic",
    colour="#101011",
    finish="satin",
    refs=[("REAR", "rear"), ("B3", "real unit, centre pin")],
    build=["Black block with a round hole and a centre pin."],
    unknown=["pin size: 2.1 mm assumed"],
)
P.part(
    "power_button",
    "POWER push button",
    "button",
    dict(
        dia=photo(13.0, "REAR+B3", "12.8 and 13.5", 0.4),
        protrude=photo(6.0, "REAR+B3", "front face shifts between the pictures: 4.9 to 8", 1.5),
    ),
    dims=dict(hole_dia=photo(16.0, "REAR+B3", None, 0.3)),
    look=dict(type="button", style="power_push", cap_color="#46484b"),
    profile=dict(
        what="from the wall outward",
        c="photo",
        src="REAR+B3",
        tol=1.0,
        solids=[dict(cyl=[12.9, 9], at=[0, 0, -3], bevel=0.5), dict(cyl=[15.9, 0.2], at=[0, 0, -3.5], colour="#070707")],
    ),
    material="plastic",
    colour="#46484b",
    finish="satin dark grey",
    motion=dict(kind="push, latching", axis="-y", travel_mm=est(2, "usual latching switch", 1)),
    refs=[("REAR", "rear"), ("B3", "real unit")],
    build=["Plain round button in a round hole."],
    unknown=["travel"],
)
P.part(
    "cable_clip",
    "Cable clip with its screw",
    "terminal",
    dict(
        w=photo(12.3, "REAR+B3", None, 0.5),
        hgt=photo(20.2, "REAR+B3", None, 0.8),
        protrude=photo(7.5, "REAR+B3", "and published depth 281 less the case", 1.5),
    ),
    dims=dict(
        loop_dia=photo(7.0, "REAR", None, 0.8),
        screw_dia=photo(7.3, "REAR+B3", None, 0.4),
        tab_t=est(1.3, "thin plastic strap", 0.5),
    ),
    look=dict(type="terminal", style="clip"),
    profile=dict(
        what="from the wall outward; its own y runs down",
        c="photo",
        src="REAR+B3",
        tol=1.0,
        solids=[
            dict(
                xy=[[-6.1, -7]]
                + [[6.1, -7]]
                + [
                    [round(6.1 * math.cos(math.radians(t)), 2), round(4.0 + 6.1 * math.sin(math.radians(t)), 2)]
                    for t in range(0, 181, 15)
                ],
                h=1.3,
                colour="#d9dbdc",
                alpha=0.8,
            ),
            dict(cyl=[7.0, 12.2], at=[-6.1, -6.6, 3.6], axis=[1, 0, 0], colour="#d9dbdc", alpha=0.8),
            dict(cyl=[4.4, 14], at=[-7, -6.6, 3.6], axis=[1, 0, 0], cut=True),
            dict(cyl=[7.3, 2.2], at=[0, 3.3, 1.3], bevel=0.8, colour="#121213"),
        ],
    ),
    material="clear plastic strap, black screw",
    colour="#d9dbdc",
    finish="milky clear",
    detail=["A strap folded into a loop, held by one black pan-head screw: strain relief for the power lead."],
    refs=[("REAR", "rear"), ("B3", "real unit"), ("REAR2", "maker view of the same wall")],
    build=["Strap with a round lower end.", "Loop along x at its top.", "Black screw."],
    unknown=["which way the loop closes"],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(w=photo(3.6, "REAR+B3", None, 0.2), hgt=photo(7.1, "REAR+B3", None, 0.2), protrude=est(0.05, "a hole", 0.05)),
    look=dict(type="socket", style="kensington"),
    profile=dict(
        what="black slot; the hole itself is as deep as the wall",
        c="photo",
        src="REAR+B3",
        tol=0.3,
        solids=[dict(box=[3.6, 7.1, 0.05], r=1.7)],
    ),
    material="hole",
    colour="#040404",
    finish="black",
    refs=[("REAR", "rear"), ("B3", "real unit")],
    build=["Cut a slot with round ends."],
    standard="kensington-slot",
)
hexa = [
    [round(8.7 * math.cos(math.radians(60 * i + 30)), 2), round(8.7 * math.sin(math.radians(60 * i + 30)), 2)] for i in range(6)
]
P.part(
    "jack_635",
    "6.35 mm jack socket with nut",
    "socket",
    dict(dia=photo(17.4, "B2", "nut over its corners", 0.5), protrude=photo(5.5, "B1+B2", "tip triangulated at y 264.3", 1.0)),
    dims=dict(
        nut_flats=photo(15.1, "B2", None, 0.5),
        sleeve_dia=photo(9.0, "B2+B1", "bright ring", 0.3),
        bore_dia=est(6.5, "6.35 mm plug", 0.2),
        nut_h=est(3.0, "usual nut", 0.8),
    ),
    look=dict(type="socket", style="jack_635"),
    profile=dict(
        what="from the wall of the bay outward",
        c="photo",
        src="B1+B2+BAY",
        tol=0.8,
        solids=[
            dict(xy=hexa, h=3.0),
            dict(cyl=[11.0, 4.6]),
            dict(cyl=[9.0, 5.5], colour="#c9cacc", metal=True),
            dict(cyl=[6.5, 4], at=[0, 0, 2.2], cut=True),
            dict(cyl=[6.4, 0.3], at=[0, 0, 2.1], colour="#050505"),
        ],
    ),
    standard="jack-6.35",
    material="black plastic nut, nickel sleeve",
    colour="#111112",
    finish="satin",
    refs=[("B2", "both jacks"), ("B1", "at an angle"), ("BAY", "straight on")],
    build=["Hexagon nut, threaded neck, bright sleeve."],
)
P.part(
    "jack_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=photo(7.3, "B2", "dark ring", 0.4), protrude=est(0.4, "nearly level with the wall", 0.5)),
    dims=dict(bore_dia=est(3.6, "3.5 mm plug", 0.2)),
    look=dict(type="socket", style="jack_35"),
    profile=dict(
        what="from the wall of the bay outward",
        c="photo",
        src="B2+BAY",
        tol=0.4,
        solids=[
            dict(cyl=[7.3, 0.4]),
            dict(cyl=[5.0, 2], at=[0, 0, 0.15], cut=True),
            dict(cyl=[5.0, 0.2], colour="#8d8e90", metal=True),
            dict(cyl=[3.6, 2], at=[0, 0, 0.05], cut=True),
            dict(cyl=[3.6, 0.1], colour="#040404"),
        ],
    ),
    standard="jack-3.5",
    material="black plastic",
    colour="#111112",
    finish="satin",
    refs=[("B2", "front bay"), ("BAY", "straight on")],
    build=["Small dark ring with a metal sleeve."],
)
P.part(
    "mic_knob",
    "MIC level knob",
    "knob",
    dict(dia=photo(13.4, "B2", None, 0.4), protrude=photo(10.7, "B1+B2", "front face triangulated", 1.2)),
    dims=dict(
        opening_front_dia=photo(15.6, "B2", "dark hole round it", 0.6),
        flute_count=est(12, "the same family as the mixer knobs", 0),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#1a1a1b", ribs=12),
    profile=dict(
        what="from the wall of the bay outward",
        c="photo",
        src="B1+B2+BAY",
        tol=0.8,
        solids=[
            dict(cyl=[15.6, 0.05], colour="#060606"),
            dict(rz=[[6.7, 0.05], [6.6, 0.5], [6.1, 9.9], [5.9, 10.4], [5.5, 10.7]]),
        ]
        + flutes(12, 6.55, 6.1, 9.5, 0.3, 2.6, 1.0)
        + [
            dict(box=[1.0, 5.4, 0.3], at=[0, -2.9, 10.55], colour=WHITE),
            dict(box=[1.0, 0.5, 9.6], at=[0, -6.5, 0.6], axis=[0, 0.045, 1], colour=WHITE),
        ],
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="matt black, white pointer",
    detail=["Looks like the mixer knobs, pushed on deeper."],
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "as the mixer knobs", 15)),
    refs=[("B2", "front bay"), ("B1", "at an angle"), ("BAY", "straight on")],
    build=["As the mixer knob, shorter."],
    unknown=["whether it is the mixer knob itself"],
)

# ---- places ----------------------------------------------------------------------------------------------------------------
P.place("case", "case", Wf / 2, Df / 2, FOOT)
P.place("top_plate", "top_plate", Wf / 2, Df / 2, H - 1.6, parent="case")
for i, (x, y) in enumerate(((45, 30), (469, 30), (45, 240), (469, 240))):
    P.place(
        "foot",
        f"foot_{i + 1}",
        est(x, "not seen: a usual place near the corner", 15),
        est(y, "not seen: a usual place near the corner", 15),
        0,
        parent="case",
    )
at = lambda x, y, s="TOP", tol=0.15: (photo(x, s, None, tol), photo(y, s, None, tol))
DECK = dict(
    left=dict(
        key_lock=(21.2, 20.0),
        bpm=(45.2, 20.0),
        time=(75.2, 20.0),
        auto_cue=(100.2, 20.0),
        repeat=(125.25, 20.0),
        wave=(150.3, 19.95),
        back=(184.9, 47.9),
        hot_cue=(172.95, 87.85),
        shift=(196.95, 87.9),
        loop_in=(172.95, 109.85),
        loop_out=(196.95, 109.85),
        reloop=(184.9, 134.85),
        scratch=(21.25, 134.9),
        search=(45.3, 134.9),
        reverse=(33.4, 160.0),
    ),
    right=dict(
        key_lock=(492.8, 20.0),
        bpm=(468.55, 19.95),
        time=(363.0, 19.95),
        auto_cue=(388.1, 19.95),
        repeat=(413.15, 20.0),
        wave=(438.1, 20.05),
        back=(329.1, 47.9),
        hot_cue=(341.1, 87.75),
        shift=(317.1, 87.85),
        loop_in=(317.0, 109.9),
        loop_out=(341.1, 109.8),
        reloop=(329.1, 134.9),
        scratch=(468.65, 134.7),
        search=(492.6, 134.8),
        reverse=(480.7, 159.85),
    ),
)
NAMES = dict(
    key_lock=("Key lock", "KEY LOCK", "RANGE", "key_lit"),
    bpm=("BPM tap / mode", "BPM TAP/MODE", "LOCK", "key_dark"),
    time=("Time", "TIME", "TEXT", "key_dark"),
    auto_cue=("Auto cue", "AUTO CUE", None, "key_dark"),
    repeat=("Repeat", "REPEAT", None, "key_dark"),
    wave=("Wave zoom", "- WAVE +", None, "key_dark"),
    back=("Back", "BACK", None, "key_dark"),
    hot_cue=("Hot cue", "HOT CUE", "AUTO LOOP", "key_lit"),
    shift=("Shift", None, "SHIFT", "key_dark"),
    loop_in=("Loop in", "IN", "/2", "key_lit"),
    loop_out=("Loop out", "OUT", "X2", "key_lit"),
    reloop=("Reloop / exit", "RELOOP/EXIT", None, "key_dark"),
    scratch=("Scratch", "SCRATCH", None, "key_lit"),
    search=("Search", "SEARCH", None, "key_lit"),
    reverse=("Reverse", "REVERSE", None, "key_lit"),
)
PADX = dict(left=(71.3, 96.4, 121.5, 146.5), right=(367.5, 392.6, 417.8, 442.75))
JX = dict(left=(108.95, 195.95), right=(405.4, 195.7))
TX = dict(left=33.2, right=480.4)
CX = dict(left=(28.05, 210.1, 241.35), right=(324.3, 209.75, 240.75))
lab = lambda a, b: {k: v for k, v in (("label", a), ("sublabel", b)) if v}
for n, (s, q) in enumerate(DECK.items()):
    g, t = f"deck_{s}", f"deck {n + 1}"
    for k, (x, y) in q.items():
        nm, a, b, part = NAMES[k]
        P.put(part, f"{g}.{k}", at(x, y, "TOP+B5"), g, f"{nm}, {t}", **lab(a, b))
    for i in range(8):
        P.put(
            "pad",
            f"{g}.pad{i + 1}",
            at(PADX[s][i % 4], 91.95 if i < 4 else 116.95, "TOP+B5"),
            g,
            f"Pad {i + 1}, {t}",
            label=("1/8", "1/4", "1/2", "1", "2", "4", "8", "16")[i],
        )
    P.put("screen", f"{g}.screen", at(*((108.65, 53.35) if n == 0 else (405.2, 53.4)), "TOP+B5"), g, f"Display, {t}")
    P.put("led_red", f"{g}.lock_led", at(60.1 if n == 0 else 453.4, 22.1), g, f"Pitch lock indicator, {t}")
    P.put(
        "browse_knob",
        f"{g}.browse",
        at(184.85 if n == 0 else 329.05, 19.95, "TOP+B5"),
        g,
        f"Browse and select, {t}",
        label="BROWSE/SELECT",
    )
    P.put(
        "fader_cap",
        f"{g}.tempo",
        at(TX[s], 75.7),
        g,
        f"Tempo slider, {t}",
        type="pitch_fader",
        slot=dict(x=ph(TX[s]), y0=ph(40.7), y1=ph(111.2), w=ph(3.5)),
        scale=dict(x0=22.8 if n == 0 else 469.9, x1=43.7 if n == 0 else 491.0, y0=45.4, y1=106.05, ticks=17, major_every=16),
    )
    P.put("jog_rim", f"{g}.jog", at(*JX[s], "TOP+B5"), g, f"Jog wheel, {t}")
    P.place("jog_plate", f"{g}.jog_plate", ph(JX[s][0], "TOP+B5"), ph(JX[s][1], "TOP+B5"), H + 6.75, parent=f"{g}.jog")
    P.put("key_cue", f"{g}.cue", at(CX[s][0], CX[s][1], "TOP+B5"), g, f"Cue, {t}", cap_text="CUE")
    P.put("key_play", f"{g}.play", at(CX[s][0], CX[s][2], "TOP+B5"), g, f"Play / pause, {t}", cap_icon="play_pause")
MX = {1: 222.9, 2: 291.0}
KY = dict(gain=28.85, high=53.85, mid=78.85, low=103.85, filter=128.85)
SC = dict(ticks=11, r_mm=9.5, color="#e6e6e6")
for c in (1, 2):
    for k, y in KY.items():
        P.put(
            "knob",
            f"mixer.{k}_{c}",
            at(MX[c], y, "TOP+B5", 0.1),
            "mixer",
            f"{k.upper()}, channel {c}",
            label=k.upper(),
            scale=dict(arc=True, arc_r_mm=10.6, color="#73b9ee") if k == "filter" else SC,
        )
    P.put(
        "key_phones",
        f"mixer.cue_{c}",
        at(222.95 if c == 1 else 291.2, 152.75, "TOP+B5", 0.4),
        "mixer",
        f"Headphone cue, channel {c}",
        cap_icon="headphones",
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        at(222.95 if c == 1 else 291.1, 199.6),
        "mixer",
        f"Channel fader {c}",
        type="channel_fader",
        slot=dict(x=ph(222.95 if c == 1 else 291.1), y0=ph(169.4), y1=ph(230.0), w=ph(3.6)),
        scale=dict(x0=212.4 if c == 1 else 280.6, x1=233.4 if c == 1 else 301.6, y0=176.6, y1=222.7, ticks=11, major_every=5),
    )
    for i in range(7):
        P.put(
            "meter_red" if i < 2 else "meter_green",
            f"mixer.meter_{c}_{7 - i}",
            at(251.45 if c == 1 else 262.5, 176.0 + 7.96 * i),
            "mixer",
            f"Level meter {c}, step {7 - i}",
        )
for k, y, t in (
    ("master", 68.8, "MASTER"),
    ("booth", 93.8, "BOOTH"),
    ("cue_vol", 118.8, "CUE VOL"),
    ("cue_mix", 143.75, "CUE MIX"),
):
    P.put("knob", f"mixer.{k}", at(256.95, y, "TOP+B5", 0.1), "mixer", t.title(), label=t, scale=SC)
P.put("usb_flap", "mixer.usb_flap", at(257.4, 26.0, "TOP+B5"), "mixer", "Flap over the top USB port")
P.put("key_midi", "mixer.midi", at(256.95, 47.9, "TOP+B5"), "mixer", "MIDI mode", cap_text="MIDI")
P.put("cue_switch", "mixer.cue_switch", at(256.9, 160.65), "mixer", "Meter switch CUE / MSTR", label="CUE", sublabel="MSTR")
P.put(
    "fader_cap",
    "mixer.crossfader",
    at(257.15, 244.75),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=ph(244.75), x0=ph(226.7), x1=ph(287.6), w=ph(3.6)),
    scale=dict(x0=234.0, x1=280.25, y0=234.2, y1=255.0, ticks=11, major_every=5),
)
zz = lambda v: photo(round(Hf + v, 2), "REAR+B3", "below the top face, plus the estimated foot height", 0.5)
wall = lambda x, v, tol=0.6: (photo(x, "REAR+B3", "mean of the maker unit and the review unit", tol), zz(v))
for k, x, nm in (("booth", 281.0, "Booth"), ("master", 267.1, "Master")):
    P.put(
        "rca_white",
        f"rear.{k}_l",
        wall(x, -10.1),
        "rear",
        f"{nm} out, left",
        face="rear",
        face_y=4.6,
        style="rca_white",
        label=k.upper(),
    )
    P.put(
        "rca_red",
        f"rear.{k}_r",
        wall(x, -24.1),
        "rear",
        f"{nm} out, right",
        face="rear",
        face_y=4.6,
        style="rca_red",
        label=k.upper(),
    )
P.put("xlr_male", "rear.xlr_l", wall(239.5, -18.1, 0.3), "rear", "Balanced master out, left", face="rear", face_y=0.8, label="L")
P.put("xlr_male", "rear.xlr_r", wall(206.1, -18.1, 0.3), "rear", "Balanced master out, right", face="rear", face_y=0.8, label="R")
P.put("usb_a", "rear.usb_media", wall(359.8, -27.0, 0.5), "rear", "USB port for a storage stick", face="rear")
P.put("usb_b", "rear.usb_pc", wall(396.7, -25.3, 0.5), "rear", "USB to the computer", face="rear", label="TO PC")
P.put("dc_jack", "rear.dc", wall(420.6, -25.2, 0.6), "rear", "Power input", face="rear", label="DC IN", sublabel="12V 2.0A")
P.put("power_button", "rear.power", wall(439.7, -24.3, 0.6), "rear", "Power", face="rear", label="POWER")
P.put("lock_slot", "rear.lock", wall(32.4, -24.4, 0.7), "rear", "Security lock slot", face="rear")
P.place("cable_clip", "rear.cable_clip", photo(482.5, "REAR+B3", None, 0.6), 0, zz(-28.6), face="rear", parent="case")
for i, (x, z, y) in enumerate(
    ((273.7, -16.6, 4.6), (248.3, -6.8, 0.8), (230.9, -30.2, 0.8), (215.0, -6.8, 0.8), (197.5, -30.0, 0.8))
):
    P.place("screw", f"rear.screw_{i + 1}", photo(x, "REAR+B3", None, 0.4), y, zz(z), face="rear", parent="case")
fz = lambda v: photo(round(Hf + v, 2), "B1+B2", "triangulated below the top face, plus the estimated foot height", 0.8)
fy = Df - BAYD
P.put("jack_635", "front.mic", (photo(220.2, "B1+B2", None, 0.5), fz(-26.0)), "front", "Microphone in", face="front", face_y=fy)
P.put(
    "mic_knob",
    "front.mic_level",
    (photo(244.4, "B1+B2", None, 0.5), fz(-26.3)),
    "front",
    "Microphone level",
    face="front",
    face_y=fy,
)
P.put(
    "jack_35",
    "front.phones_35",
    (photo(269.2, "B1+B2", None, 0.5), fz(-25.8)),
    "front",
    "Headphones, 3.5 mm",
    face="front",
    face_y=fy,
)
P.put(
    "jack_635",
    "front.phones_635",
    (photo(294.1, "B1+B2", None, 0.5), fz(-26.0)),
    "front",
    "Headphones, 6.35 mm",
    face="front",
    face_y=fy,
)

# ---- printing: read off the flat pictures of TOP; tile = (x0, y0, px per mm) ------------------------------------------------------------
TILE = {
    1: (8, 5, 18),
    2: (108, 5, 18),
    3: (8, 60, 18),
    4: (108, 60, 18),
    5: (205, 5, 18),
    6: (205, 98, 18),
    7: (310, 5, 14),
    8: (410, 5, 14),
    9: (302, 74, 14),
    10: (410, 74, 14),
    11: (8, 195, 7),
    12: (255, 195, 7),
}


def mm(t, *v):
    a, b, k = TILE[t]
    return [round((a if i % 2 == 0 else b) + p / k, 2) for i, p in enumerate(v)]


LB = "#4db4f2"
INK = "#1d3a52"
say = lambda t, words, *v, **k: P.text(words, mm(t, *v), "TOP", color=k.pop("color", WHITE), **k)


def tag(t, words, *v, tv=None):
    P.print(
        "printed_box",
        mm(t, *v),
        "TOP",
        text=words,
        text_color=INK,
        color=LB,
        corner_r=0.7,
        note="light blue field with dark letters: second use with SHIFT",
    )


def frame(t, words, f, v):
    P.print("printed_frame", mm(t, *f), "TOP", color=LB, line_mm=0.35, corner_r=0.8)
    say(t, words, *v)


def line(t, pts, w=0.75, color=LB, note=None):
    q = [mm(t, *p) for p in pts]
    X, Y = [p[0] for p in q], [p[1] for p in q]
    P.print(
        "printed_path" if len(q) > 2 else "printed_line",
        [
            min(X) - w / 2 * (len(q) > 2 or min(X) == max(X)),
            min(Y) - w / 2 * (len(q) > 2 or min(Y) == max(Y)),
            max(X) + w / 2 * (len(q) > 2 or min(X) == max(X)),
            max(Y) + w / 2 * (len(q) > 2 or min(Y) == max(Y)),
        ],
        "TOP",
        points=q,
        line_mm=w,
        color=color,
        **({"note": note} if note else {}),
    )


def shape(pts, color, what):
    X, Y = [p[0] for p in pts], [p[1] for p in pts]
    P.print("printed_icon", [min(X), min(Y), max(X), max(Y)], "TOP", icon=what, outline=pts, color=color)


def dots_(x, y, n, pitch=2.17):
    pts = [[round(x + pitch * i, 2), y] for i in range(n)]
    P.print(
        "printed_dots",
        [round(x - 0.78, 2), round(y - 0.78, 2), round(x + pitch * (n - 1) + 0.78, 2), round(y + 0.78, 2)],
        "TOP",
        points=pts,
        dot_mm=1.55,
        color=WHITE,
    )


# deck left
for a in (
    (1, "KEY LOCK", 105, 98, 365, 134),
    (1, "BPM TAP/MODE", 469, 97, 866, 136),
    (1, "TIME", 1148, 98, 1271, 135),
    (1, "AUTO CUE", 1530, 98, 1790, 135),
    (2, "REPEAT", 206, 98, 411, 135),
    (2, "- WAVE +", 640, 98, 880, 135),
    (2, "BROWSE/SELECT", 1158, 13, 1605, 49),
    (2, "BACK", 1310, 604, 1452, 640),
    (3, "SCRATCH", 120, 1182, 362, 1218),
    (3, "SEARCH", 568, 1182, 776, 1218),
    (3, "REVERSE", 338, 1630, 576, 1667),
    (4, "HOT CUE", 1021, 338, 1252, 373),
    (4, "OFF", 906, 442, 1007, 476),
    (4, "ON", 920, 523, 997, 557),
    (4, "IN", 1138, 731, 1192, 766),
    (4, "OUT", 1545, 731, 1652, 766),
    (4, "RELOOP/EXIT", 1207, 1173, 1556, 1212),
    (3, "0", 153, 261, 192, 305),
    (11, "- REV", 303, 274, 363, 290),
    (11, "+ FWD", 1047, 273, 1114, 289),
    # deck right
    (7, "BROWSE/SELECT", 94, 10, 440, 40),
    (7, "TIME", 697, 76, 793, 104),
    (7, "AUTO CUE", 994, 76, 1196, 104),
    (8, "- WAVE +", 302, 78, 488, 106),
    (8, "BPM TAP/MODE", 666, 78, 974, 108),
    (8, "KEY LOCK", 1054, 78, 1256, 106),
    (7, "BACK", 210, 467, 321, 496),
    (9, "HOT CUE", 433, 64, 612, 92),
    (9, "OFF", 345, 146, 423, 174),
    (9, "ON", 356, 208, 415, 237),
    (9, "IN", 190, 370, 231, 398),
    (9, "OUT", 506, 370, 588, 398),
    (9, "RELOOP/EXIT", 244, 716, 514, 747),
    (10, "SCRATCH", 728, 722, 914, 751),
    (10, "SEARCH", 1075, 722, 1237, 751),
    (10, "REVERSE", 895, 1070, 1080, 1100),
    (10, "0", 1193, 8, 1222, 40),
    (12, "- REV", 648, 272, 707, 288),
    (12, "+ FWD", 1395, 272, 1461, 288),
    (12, "MEDIA CONTROLLER SYSTEM", 1364, 417, 1658, 430),
    # mixer
    (5, "GAIN", 63, 267, 192, 300),
    (5, "HIGH", 66, 717, 192, 751),
    (5, "MID", 93, 1168, 190, 1201),
    (5, "LOW", 70, 1618, 190, 1653),
    (5, "GAIN", 1690, 266, 1820, 299),
    (5, "HIGH", 1690, 716, 1816, 750),
    (5, "MID", 1690, 1166, 1788, 1200),
    (5, "LOW", 1690, 1617, 1810, 1651),
    (5, "MASTER", 600, 983, 811, 1017),
    (5, "BOOTH", 628, 1432, 811, 1466),
    (6, "CUE VOL", 585, 206, 810, 241),
    (6, "CUE MIX", 596, 655, 810, 690),
    (6, "FILTER", 14, 355, 192, 390),
    (6, "FILTER", 1686, 355, 1866, 390),
    (6, "LO", 173, 745, 238, 780),
    (6, "HI", 417, 745, 467, 780),
    (6, "LO", 1400, 745, 1465, 780),
    (6, "HI", 1645, 745, 1696, 780),
    (6, "CUE", 777, 990, 864, 1024),
    (6, "PGM", 1016, 990, 1111, 1024),
    (6, "CUE", 683, 1109, 785, 1145),
    (6, "MSTR", 1077, 1109, 1212, 1145),
    (6, "10", 50, 1397, 103, 1431),
    (6, "10", 1770, 1397, 1824, 1431),
    (11, "MIC/VOLUME", 1313, 490, 1443, 505),
):
    say(*a)
P.text("REPEAT", [407.6, 10.4, 418.7, 12.5], "TOP", color=WHITE)
for t, x0, y0 in (("5", 208.5, 198.8), ("0", 208.5, 221.8), ("5", 304.1, 198.8), ("0", 304.1, 221.8)):
    P.text(t, [x0, y0, x0 + 1.4, y0 + 1.8], "TOP", color=WHITE)
for a in (
    (1, "RANGE", 97, 395, 375, 467),
    (1, "LOCK", 528, 395, 806, 467),
    (1, "TEXT", 1068, 395, 1344, 467),
    (4, "SHIFT", 1460, 628, 1735, 698),
    (4, "/2", 1098, 1022, 1231, 1094),
    (4, "X2", 1532, 1022, 1664, 1094),
    (7, "TEXT", 633, 305, 846, 360),
    (8, "LOCK", 709, 305, 923, 361),
    (8, "RANGE", 1044, 305, 1261, 361),
    (9, "SHIFT", 103, 291, 316, 345),
    (9, "/2", 158, 598, 261, 653),
    (9, "X2", 496, 598, 598, 653),
):
    tag(*a)
frame(4, "AUTO LOOP", (983, 630, 1347, 697), (1020, 645, 1318, 679))
frame(9, "AUTO LOOP", (403, 292, 688, 345), (433, 304, 663, 331))
for x, y0, y1, L in (
    (75.8, 77.2, 80.85, ("1/8", "1/4", "1/2", "1")),
    (76.05, 128.7, 132.4, ("2", "4", "8", "16")),
    (372.15, 77.05, 80.8, ("1/8", "1/4", "1/2", "1")),
    (372.3, 128.55, 132.3, ("2", "4", "8", "16")),
):
    for i, t in enumerate(L):
        a = round(x + 24.97 * i, 2)
        P.print("printed_frame", [a, y0, round(a + 5.9, 2), y1], "TOP", color=LB, line_mm=0.35, corner_r=0.8)
        w = {"1/8": 3.6, "1/4": 3.5, "1/2": 3.7, "16": 2.4, "1": 0.9}.get(t, 1.6)
        m = a + 2.95
        P.text(
            t,
            [round(m - w / 2, 2), round((y0 + y1) / 2 - 0.95, 2), round(m + w / 2, 2), round((y0 + y1) / 2 + 0.95, 2)],
            "TOP",
            color=WHITE,
        )
for x in (61.6, 358.1):
    for i in range(4):
        a = round(x + 24.92 * i, 2)
        dots_(a, 79.7, i + 1)
        dots_(round(a - 0.2, 2), 129.4, 4)
        dots_(round(a - 0.2, 2), 132.0, i + 1)
DOT = lambda x, y, d: P.print(
    "printed_dots",
    [round(x - d / 2, 2), round(y - d / 2, 2), round(x + d / 2, 2), round(y + d / 2, 2)],
    "TOP",
    points=[[x, y]],
    dot_mm=d,
    color=WHITE,
)
DOT(180.35, 79.7, 1.55)
DOT(348.55, 79.6, 1.5)
DOT(250.85, 160.65, 0.85)
DOT(262.85, 160.65, 0.85)
shape(
    [
        [50.1, 104.3],
        [50.6, 103.7],
        [158.2, 103.7],
        [159.0, 104.8],
        [158.2, 105.9],
        [59.9, 105.9],
        [58.9, 106.3],
        [57.9, 107.4],
        [57.1, 107.8],
        [50.6, 107.8],
        [50.1, 107.2],
    ],
    LB,
    "blue bar with the DEL field, left deck",
)
P.text("DEL", [51.5, 104.8, 57.0, 106.75], "TOP", color=INK)
shape(
    [
        [354.8, 104.6],
        [355.6, 103.45],
        [463.0, 103.45],
        [463.6, 104.0],
        [463.6, 107.0],
        [463.0, 107.6],
        [456.9, 107.6],
        [456.0, 107.1],
        [455.2, 106.1],
        [454.4, 105.85],
        [355.6, 105.85],
    ],
    LB,
    "blue bar with the DEL field, right deck",
)
P.text("DEL", [456.5, 104.6, 461.9, 106.6], "TOP", color=INK)
line(1, [(806, 431), (937, 431), (937, 340)], 0.7)
line(8, [(709, 333), (604, 333), (604, 264)], 0.7)
line(2, [(1378, 470), (1378, 586)], 0.9)
line(7, [(263, 364), (263, 452)], 0.9)
line(4, [(1022, 895), (966, 895), (966, 1141), (1158, 1347), (1241, 1347)])
line(4, [(1311, 895), (1456, 895)])
line(9, [(659, 498), (705, 498), (705, 690), (557, 849), (491, 849)])
line(9, [(321, 498), (436, 498)])
line(4, [(915, 497), (1022, 497)], 0.55, WHITE)
line(9, [(350, 189), (433, 189)], 0.55, WHITE)
line(6, [(936, 1172), (936, 1262)], 0.8)
line(6, [(837, 1355), (837, 1262), (1036, 1262), (1036, 1355)], 0.8)
line(11, [(1450, 500), (1488, 500), (1488, 527)], 0.5)
line(12, [(313, 500), (277, 500), (277, 527)], 0.5)
tri = lambda x, y, dy: shape([[x, y + dy], [x + 1.1, y - dy], [x - 1.1, y - dy]], LB, "small triangle")
for x in (17.45, 496.1):
    tri(x, 69.45, -1.45)
    tri(x, 82.4 if x < 99 else 82.15, 1.45)
shape([[221.7, 244.75], [224.4, 243.6], [224.4, 245.9]], LB, "small triangle, left")
shape([[293.4, 244.75], [290.5, 243.6], [290.5, 245.9]], LB, "small triangle, right")
for x0, x1, xp in ((16.05, 19.0, 17.55), (494.7, 497.7, 496.2)):
    P.print("printed_line", [x0, 44.95, x1, 45.85], "TOP", color=WHITE, line_mm=0.9, note="minus sign")
    P.print(
        "printed_lines",
        [xp - 1.2, 104.85, xp + 1.2, 107.25],
        "TOP",
        points=[[xp - 1.2, 106.05, xp + 1.2, 106.05], [xp, 104.85, xp, 107.25]],
        line_mm=0.75,
        color=WHITE,
        note="plus sign",
    )


def rows(xs, y0, step, n, thick, thin, major):
    for w, idx in ((thick, [i for i in range(n) if i in major]), (thin, [i for i in range(n) if i not in major])):
        pts = [[a, round(y0 + step * i, 2), b, round(y0 + step * i, 2)] for i in idx for a, b in xs]
        P.print(
            "printed_lines",
            [min(p[0] for p in pts), min(p[1] for p in pts) - w / 2, max(p[2] for p in pts), max(p[1] for p in pts) + w / 2],
            "TOP",
            points=pts,
            line_mm=w,
            color=WHITE,
        )


rows(((22.85, 31.55), (35.0, 43.65)), 45.4, 3.79, 17, 0.85, 0.6, (0, 16))
rows(((469.9, 478.75), (482.15, 491.0)), 45.4, 3.785, 17, 0.85, 0.6, (0, 16))
rows(((212.4, 221.15), (224.75, 233.35)), 176.6, 4.61, 11, 0.85, 0.6, (0, 2, 5, 8, 10))
rows(((280.55, 289.3), (292.9, 301.6)), 176.6, 4.61, 11, 0.85, 0.6, (0, 2, 5, 8, 10))
for w, idx in ((0.85, (0, 5, 10)), (0.55, (1, 2, 3, 4, 6, 7, 8, 9))):
    pts = [
        [round(234.05 + 4.62 * i, 2), a, round(234.05 + 4.62 * i, 2), b]
        for i in idx
        for a, b in ((234.2, 242.95), (246.55, 255.0))
    ]
    P.print("printed_lines", [pts[0][0] - w / 2, 234.2, pts[-1][0] + w / 2, 255.0], "TOP", points=pts, line_mm=w, color=WHITE)
for x, y in [(MX[c], KY[k]) for c in (1, 2) for k in ("gain", "high", "mid", "low")] + [
    (256.95, y) for y in (68.8, 93.8, 118.8, 143.75)
]:
    P.print(
        "printed_ticks",
        [round(x - 10.4, 2), round(y - 10.4, 2), round(x + 10.4, 2), round(y + 10.4, 2)],
        "TOP",
        centre=[x, y],
        r0=8.6,
        r1=10.4,
        marks=[[a, 0.75 if abs(a) == 150 else 0.5] for a in range(-150, 151, 30)],
        color=WHITE,
    )
    if y != 143.75:
        P.text("MIN", [round(x - 8.75, 2), round(y + 9.4, 2), round(x - 4.2, 2), round(y + 11.1, 2)], "TOP", color=WHITE)
        P.text("MAX", [round(x + 4.25, 2), round(y + 9.4, 2), round(x + 9.7, 2), round(y + 11.1, 2)], "TOP", color=WHITE)
for c in (1, 2):
    P.print(
        "printed_arc",
        [round(MX[c] - 11.2, 2), 117.65, round(MX[c] + 11.2, 2), 138.9],
        "TOP",
        centre=[MX[c], 128.85],
        color="#5cb9f2",
        r_inner=9.85,
        r_outer=11.1,
        arcs=[dict(a0=-148, a1=-5, w0=1.6, w1=0.6), dict(a0=5, a1=148, w0=0.6, w1=1.6)],
        note="two blue horns: 0.6 mm wide at the top, 1.2 at the sides, 1.6 at the ends",
    )
P.print("printed_frame", [250.9, 33.95, 262.2, 38.65], "TOP", color=LB, line_mm=0.4, corner_r=0.3)
P.print("printed_icon", [253.6, 35.0, 259.5, 37.7], "TOP", icon="usb trident", color=LB)
for s, (x, y) in JX.items():
    for q in (-1, 1):
        P.print(
            "printed_arc",
            [
                round(x + (45.0 if q > 0 else -54.4), 2),
                round(y + 27.0, 2),
                round(x + (54.4 if q > 0 else -45.0), 2),
                round(y + 40.8, 2),
            ],
            "TOP",
            centre=[x, y],
            r_outer=60.7,
            w_centre=0.6,
            w_ends=0.6,
            color=LB,
            arcs=[dict(a0=117, a1=132)] if q > 0 else [dict(a0=-132, a1=-117)],
            arrow_head="at the front end, 2.5 mm long, 1.6 mm wide",
            note="thin arrow that follows the jog",
        )
    P.print(
        "printed_arc",
        [round(x - 20.4, 2), round(y - 20.4, 2), round(x + 20.4, 2), round(y + 20.4, 2)],
        "TOP",
        centre=[x, y],
        r_outer=20.4,
        w_centre=1.3,
        w_ends=1.3,
        arcs=[dict(a0=-180, a1=180, w0=1.3, w1=1.3)],
        color=WHITE,
        level=7.05,
        note="white ring on the jog plate",
    )
    P.brand(
        [round(x - 15.5, 2), round(y - 7.5, 2), round(x + 13.5, 2), round(y + 7.5, 2)],
        "TOP",
        "maker sign inside the ring of the jog",
        level=7.05,
    )
for c in (1, 2):
    x = 222.95 if c == 1 else 291.2
    P.print(
        "printed_icon",
        [round(x - 2.7, 2), 149.95, round(x + 2.7, 2), 155.3],
        "TOP",
        icon="headphones",
        color="#a9d8f8",
        on=f"mixer.cue_{c}",
    )
P.print("printed_icon", [300.1, 263.7, 304.7, 268.6], "TOP", icon="headphones", color=WHITE)
P.brand([239.0, 3.6, 274.9, 15.1], "TOP", "maker logo at the rear edge")
P.brand([449.5, 243.4, 495.2, 253.0], "TOP", "model logo")
# walls: z above the desk = top face height minus the reading
RT = lambda words, xc, z0, z1, wide, **k: P.text(
    words,
    [round(xc - wide / 2, 2), round(Hf + z0, 2), round(xc + wide / 2, 2), round(Hf + z1, 2)],
    "REAR",
    face="rear",
    color=WHITE,
    **k,
)
for a in (
    ("POWER", 438.2, -13.9, -11.8, 9.9),
    ("DC IN", 419.0, -15.4, -13.3, 6.9),
    ("12V 2.0A", 418.9, -18.3, -16.2, 10.6),
    ("TO PC", 391.7, -18.2, -16.1, 7.6),
    ("BOOTH", 279.6, -37.8, -35.8, 9.3),
    ("MASTER", 265.8, -37.8, -35.8, 10.7),
    ("L", 239.0, -37.8, -35.8, 1.4),
    ("R", 206.0, -37.7, -35.7, 1.6),
    ("L", 256.3, -14.7, -12.7, 1.4),
    ("R", 256.3, -28.5, -26.5, 1.6),
    ("BALANCED", 222.7, -12.2, -10.6, 11.4),
    ("XLR", 222.7, -14.1, -12.5, 4.0),
    ("MASTER", 177.2, -5.9, -3.8, 10.8),
    ("OUTPUT", 177.2, -8.7, -6.6, 10.3),
):
    RT(*a)
P.print(
    "printed_icon",
    [414.8, round(Hf - 12.6, 2), 423.4, round(Hf - 10.4, 2)],
    "REAR",
    face="rear",
    icon="DC polarity: minus, plug, plus (centre plus)",
    color=WHITE,
)
P.print(
    "printed_icon", [396.4, round(Hf - 18.2, 2), 402.0, round(Hf - 15.9, 2)], "REAR", face="rear", icon="usb trident", color=WHITE
)
P.print(
    "printed_frame",
    [352.8, round(Hf - 21.8, 2), 363.2, round(Hf - 17.6, 2)],
    "REAR",
    face="rear",
    color=WHITE,
    line_mm=0.35,
    corner_r=0.3,
)
P.print(
    "printed_icon", [355.2, round(Hf - 21.0, 2), 360.8, round(Hf - 18.5, 2)], "REAR", face="rear", icon="usb trident", color=WHITE
)
P.print(
    "printed_icon",
    [24.2, round(Hf - 27.4, 2), 27.4, round(Hf - 23.3, 2)],
    "REAR",
    face="rear",
    icon="padlock (draw a plain one)",
    color=WHITE,
)
P.brand([110.0, round(Hf - 28.3, 2), 162.6, round(Hf - 12.4, 2)], "REAR", "maker logo", face="rear")
P.brand([62.2, round(Hf - 24.3, 2), 102.6, round(Hf - 15.9, 2)], "REAR", "model logo", face="rear")
P.brand([18.5, round(Hf - 15.2, 2), 57.5, round(Hf - 6.6, 2)], "B2", "model logo", face="front")
P.brand([452.0, round(Hf - 18.2, 2), 498.2, round(Hf - 4.6, 2)], "B2", "maker logo", face="front")

# ---- proof and words ----------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="maker picture from straight above")
for k in ("HERO", "REAR", "B1", "B2", "B3", "B5", "TOP"):
    if os.path.exists(f"{P.raw}/work/cam-{k.lower()}.json"):
        P.camera_file(k, f"work/cam-{k.lower()}.json")
P.gaps = [
    "Lens: the maker pictures and the review pictures bend straight lines a little; the cameras in references.json are straight ones. Laid over the picture as it is, a model drifts outward near the picture edge (HERO: up to 15 of 3000 px at the corners of the case). For a sharp overlay straighten the picture first: distance from the middle in the picture = true distance x (1 + k x q^2), q = true distance / half the picture width; k = -0.0153 HERO, -0.0266 REAR, -0.0133 B1, -0.0053 B2, -0.0058 B3, -0.0072 B5, -0.0048 TOP (REAR and TOP have no camera in references.json).",
    "Size: the list gave 540 x 320 x 60 mm. The maker says 514 x 281 x 64 mm and 3 kg; that is used. One Australian shop gives 2.5 kg.",
    "Bottom: no picture of the underside was found (maker, 20 shops and magazines, three web searches, used listings). Feet (count, size, place, height), screws, vents and labels are not known. The foot height of 7.2 mm is only what is left of the published 64 mm; +-2 mm. Every z above the desk carries that error, heights above the top face do not.",
    "HERO camera: solved on marks of the top face and the jog rings only. On the front wall below the top edge it drifts by up to 4 mm at the corners of the case; with two corners from B1 and B2 added to the solution the case fits within about 1 mm. Judge the front wall with B1 and B2, not with HERO.",
    "Left and right end: no picture straight onto an end. Their outline comes from the front and rear pictures; no print or socket can be seen on either end at an angle.",
    "Inside: no picture, no service manual, no parts list, no spare parts found. Shaft sizes, wall thickness and depth of the wells are estimates.",
    "Two units differ: on the review unit the knobs sit about 0.4 mm lower than on the maker unit (14.8 against 14.9 to 15.4; the packet has 15.1), and some words on the rear wall (POWER, DC IN, USB sign) are printed 1 to 2.7 mm further left as you look at it. The packet has the maker unit for the words and the mean for the sockets.",
    "The rear picture fits the printed marks behind the middle of the panel to 0.6 px but is up to 5 px (0.8 mm) off at the front edge; heights there were taken from HERO, B1 and B2.",
    "Manual: its drawings show an earlier layout (places differ by up to 10 mm from the unit that was sold) and 5 V instead of 12 V. Only the outline of the case was compared with it.",
    "Depth of the front bay (14.1 mm), of the RCA well (4.6 mm), lean of the front wall: triangulated from two or three pictures, +-1 mm.",
    "The USB socket under the top flap was only seen with a stick in it.",
    "Gemini G4V (sister unit): its knobs (15.3 mm skirt, 20.3 high) and caps (10.4 x 20.1 high) are not the same pieces, so nothing was taken over.",
    "Sites that turned the tool away (links kept where there was one): reverb.com, ebay, guitarcenter.com, zzounds.com, adorama.com, bhphotovideo.com, musicstore.com, juno.co.uk, equipboard.com, idjnow.com.",
]
P.brief = dict(
    summary="A flat dark grey box with one black brushed plate from end to end: two decks with silver-rimmed jogs, 2 x 8 white pads that light blue, two black display windows, and a mixer with 14 slim knobs in the middle.",
    start_from="pioneer-dj-ddj-sb3 for the way it is built up; no piece is shared.",
    new_shapes=[
        "Keys with a top bent like a piece of a cylinder.",
        "Case with undercut ends, a creased front wall and an open bay for the front sockets.",
        "Jog rim with nine scoops that end in a ledge.",
        "Rubber USB flap with a half-round finger tab.",
        "Clear cable clip.",
    ],
)
P.play = [
    "Browse knob: turn to scroll, push to load; BACK goes up one level.",
    "CUE and PLAY/PAUSE per deck; jog top is touch sensitive, SCRATCH and SEARCH choose what it does.",
    "HOT CUE switches the pads between hot cues and auto loops (1/8 to 16 beats).",
    "SHIFT gives the light blue second functions.",
    "MIDI key: controls software on a computer instead of playing USB sticks.",
    "CUE/MSTR switch: what the level meters show.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
