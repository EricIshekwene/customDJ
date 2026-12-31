"""DDJ-1000SRT packet. Run:  python3 tools/packet.py [out folder]   (needs the private raw folder; see sources.json)

Frame: x from the left edge of the case, y from the rear edge of the case (seen from above), z from the desk. All drawings of the manual are true to
scale; the top drawing (p.1) was moved onto the maker's straight top picture with 534 printed words (mixer print equal to 0.02 mm, right deck = left
deck + 460.95 mm). Heights come from the front drawing (p.36): there the feet end at 0.13, which is the desk. words.json holds every printed word.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-ddj-1000srt"
RAW = os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), ID)
HERE = os.path.dirname(os.path.abspath(__file__))
P = Packet(ID, raw=RAW, kit=KIT)

# ---- 1. sources ----------------------------------------------------------------------------------------------------------
M, SM = "manual/DDJ-1000SRT_DRI1615B_manual.pdf", "service/DDJ-1000SRT.pdf"
P.source("M1", M, page=1, title="Operating instructions, cover: top view drawing of the whole unit", tag="drw", tol=0.15)
P.source(
    "M15",
    M,
    page=15,
    title="Operating instructions p.15: top view with the parts that stand out of the rear wall",
    tag="drw",
    tol=0.2,
)
P.source("M18", M, page=18, title="Operating instructions p.18: deck, every control named", tag="drw", tol=0.2)
P.source("M26", M, page=26, title="Operating instructions p.26: what the jog display shows", tag="drw", tol=0.3)
P.source("M28", M, page=28, title="Operating instructions p.28: mixer and effects, every control named", tag="drw", tol=0.2)
P.source("M33", M, page=33, title="Operating instructions p.33: rear panel, every socket named", tag="drw", tol=0.3)
P.source("M36", M, page=36, title="Operating instructions p.36: front view drawing", tag="drw", tol=0.2)
P.source("M38", M, page=38, title="Operating instructions p.38: rear view drawing", tag="drw", tol=0.2)
P.source("M42", M, page=42, title="Operating instructions p.42: details of the controls", tag="drw", tol=0.3)
P.source(
    "NEWS",
    "page/pioneerdj_ddj-1000srt-dj-controller-for-serato-dj-pro.html",
    title="Maker's launch news of 8 August 2019: size, weight, sockets",
)
P.source("SV1", SM, page=1, title="Service manual 9.2: exploded view of the bottom, knobs, caps and feet")
P.source("SV3", SM, page=3, title="Service manual 9.3: exploded view of the rear sockets")
P.source("SV4", SM, page=4, title="Service manual 9.4: exploded view of boards, pads and switch caps")
P.source("SV6", SM, page=6, title="Service manual 9.5: exploded view of the upper case, face plates, keys and sheets")
P.source("SV8", SM, page=8, title="Service manual 9.6: exploded view of the jog")
P.source("TOP", "pioneerdj_ddj-1000srt_1.png", title="Maker picture, straight from above, 3300 px", tag="photo", tol=0.12)
P.source("HERO", "pioneerdj_ddj-1000srt_2.png", title="Maker picture, three-quarter view, 3300 px", tag="photo", tol=0.4)
P.source("HIGH", "pioneerdj_ddj-1000srt_3.png", title="Maker picture from the front, high, 3300 px", tag="photo", tol=0.4)
P.source("REAR", "pioneerdj_ddj-1000srt_4.png", title="Maker picture, rear straight on, 3300 px", tag="photo", tol=0.2)
P.source("LAPTOP", "pioneerdj_ddj-1000srt_5.png", title="Maker picture with a laptop behind it, 3000 px", tag="photo", tol=0.5)
WH = "edition DDJ-1000SRT-W (same unit in white): "
P.source("WHERO", "pioneerdj_ddj-1000srt-w_2.png", title=WH + "maker picture, three-quarter view", tag="photo", tol=0.4)
P.source("WREAR", "pioneerdj_ddj-1000srt-w_4.png", title=WH + "maker picture, rear straight on", tag="photo", tol=0.2)
P.source(
    "JOGCU",
    "microcms-assets_12DF1585-D59E-4448-9768-ADA61688D5F0.jpg",
    title="Maker picture, right deck close up: jog, pads, tempo slider",
    tag="photo",
    tol=0.5,
)
P.source(
    "COLCU",
    "microcms-assets_091671E2-2335-4BAC-BDA9-B15D9BD7E5E8.jpg",
    title="Maker picture, SOUND COLOR FX, COLOR knobs and BEAT FX selectors close up",
    tag="photo",
    tol=0.5,
)
P.source(
    "MIXCU",
    "microcms-assets_51F7DB2D-C030-407A-9691-3874370F726D.jpg",
    title="Maker picture, mixer close up: faders, assign switches, selectors",
    tag="photo",
    tol=0.5,
)
P.source(
    "BAG",
    "pioneerdj_djc-b3-bag_1.png",
    title="Real studio photo of the unit in its bag, switched on, 7952 px",
    tag="photo",
    tol=0.6,
)
P.source(
    "SERA", "sera_pioneer-ddj-1000srt-top-down-angle-xl.jpg", title="Picture from high on the front right", tag="photo", tol=0.8
)
P.source("OFFL", "ebayimg_s-l1600_81522a.jpg", title="Real photo, left deck from above, all lights off", tag="photo", tol=1.0)
P.source("OFFR", "ebayimg_s-l1600_d3c607.jpg", title="Real photo, right deck from above, all lights off", tag="photo", tol=1.0)
P.source("OFFM", "ebayimg_s-l1600_bdfd15.jpg", title="Real photo, mixer from above, all lights off", tag="photo", tol=1.0)
P.source(
    "USEDL",
    "yimg_i-img1200x900-17928307554168gzrwpe35.jpg",
    title="Real photo of a used unit, left end straight on",
    tag="photo",
    tol=1.0,
)
P.source(
    "USEDR",
    "yimg_i-img1200x900-17928308730703zoeqw4680.jpg",
    title="Real photo of a used unit, right end straight on",
    tag="photo",
    tol=1.0,
)
P.source(
    "USEDREAR",
    "yimg_i-img1200x900-179283099836192lgtxn34.jpg",
    title="Real photo of a used unit, rear straight on",
    tag="photo",
    tol=1.0,
)
P.source(
    "USEDFRONT",
    "yimg_i-img1200x900-179283095694777yv5ho22137.jpg",
    title="Real photo of a used unit, front straight on",
    tag="photo",
    tol=1.0,
)
P.source(
    "USEDTOP",
    "yimg_i-img1200x900-179283075539650vhxqm35.jpg",
    title="Real photo of a used unit, front and top, lights off",
    tag="photo",
    tol=1.0,
)
P.source(
    "USEDANG",
    "yimg_i-img1200x900-17928307193836sroby737.jpg",
    title="Real photo of a used unit from the front right, lights off",
    tag="photo",
    tol=1.0,
)
P.source("BOTTOM", "ebayimg_s-l1600_d0e2ad.jpg", title="Real photo of a used unit, whole underside", tag="photo", tol=1.0)
P.source("RATING", "yimg_i-img1200x900-17928308378904xhewug18378.jpg", title="Real photo, rating label on the underside")
P.source("FPHONES", "ebayimg_s-l1600_1467a6.jpg", title="Real photo, headphone sockets and front strip close up")
P.source("RCLOSE", "yimg_i-img1200x1200-177665355495363y2j9v182854.jpg", title="Real photo, three close ups of the rear sockets")

T = P.drawing("work/top-fit.json", "M1")
F, B, T15 = P.drawing("work/front.json", "M36"), P.drawing("work/rear38.json", "M38"), P.drawing("work/top15.json", "M15")
WD = json.load(
    open(f"{HERE}/words.json")
)  # printed words: text and box in mm on the maker's straight top picture; deck words for the left deck
Z0 = 0.13  # the desk in the front and rear drawing


def top(v, how, tol=0.15):
    return photo(v, "TOP", how, tol)


def fr(v, how="side outline in the front drawing", tol=0.2):
    return drw(v, "M36", how, tol)


def pl(v, how, tol=0.15):
    return drw(v, "M1", how, tol)


def bk(v, how, tol=0.25):
    return drw(v, "M38", how, tol)


def ring_box(x, y, r):
    return [round(float(x) - r, 2), round(float(y) - r, 2), round(float(x) + r, 2), round(float(y) + r, 2)]


# ---- 2. body -------------------------------------------------------------------------------------------------------------
W, D = pub(708, "NEWS", "width stated by the maker; every drawing is scaled to it"), drw(
    353.3, "M1", "depth of the case alone; the maker's straight top picture gives the same", 0.2
)
H = drw(53.0, "M36", "desk to the top face; 52.9 on the straight rear picture", 0.2)
FOOT = drw(2.0, "M36", "desk to the flat of the bottom case; 1.92 on the straight rear picture", 0.2)
HF, WF, DF = float(H), 708.0, 353.3
DX = 460.95  # right deck = left deck + this much, measured on 31 places
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-1000SRT",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=4,
    year_released=2019,
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black DDJ-1000SRT (this packet)", "white DDJ-1000SRT-W", "gold DDJ-1000SRT-N"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(
        1.25,
        "M1",
        "the four corners in plan are cut at 45 degrees, 1.25 mm; the outline of the maker's top picture shows the same",
        0.25,
    ),
    published=dict(
        width_mm=W,
        depth_mm=pub(361.4, "NEWS", "with the cord hook: the case is 353.3 deep, the hook stands 8.4 out"),
        height_mm=pub(73.4, "NEWS", "desk to the pointer of the tall knobs"),
        weight_kg=pub(6.0, "NEWS"),
    ),
    measured=dict(
        overall_height_mm=fr(73.42, "top of the pointer of the tall knobs"),
        overall_depth_mm=drw(361.7, "M15", "case and cord hook", 0.3),
        wall_lower_edge_above_desk_mm=fr(2.30, "front wall; the bottom case stands 0.3 lower"),
    ),
    feet=dict(
        count=5,
        size_mm=[40, 20],
        centres_mm=[[64.9, 42.9], [644.0, 42.9], [64.9, 309.7], [644.0, 309.7], [354.1, 176.4]],
        note="oblong flat pads, long side left to right; the middle one ends 1 mm above the desk",
    ),
    engine=dict(
        body_color="#19191a",
        face_color="#101011",
        top_color="#1d1d1e",
        legend_color="#e6e6e6",
        legend_dim_color="#c2c2c2",
        top_roughness=0.36,
        top_metalness=0.4,
        modules=[dict(id="mixer", x=[246.4, 461.4], color="#08080a")],
    ),
    modules=[
        dict(id="deck_left", x=[3.5, 243.5], finish="black brushed metal, hairlines from left to right"),
        dict(id="mixer", x=[246.4, 461.4], finish="gloss black", color="#08080a"),
        dict(id="deck_right", x=[464.4, 704.6], finish="black brushed metal, hairlines from left to right"),
    ],
    seams=[dict(x=243.5), dict(x=246.4), dict(x=461.4), dict(x=464.4)],
)
P.materials = [
    dict(
        part="deck plates",
        material="metal sheet",
        finish="black, brushed from left to right, satin; shines grey where light falls flat on it",
        color="#1d1d1e",
        src="OFFL",
    ),
    dict(
        part="mixer plate",
        material="sheet with a gloss black print",
        finish="smooth, mirror-like gloss",
        color="#08080a",
        src="OFFM",
    ),
    dict(part="case", material="ABS (est)", finish="fine matt grain", color="#19191a", src="USEDL"),
    dict(part="jog rim", material="plastic", finish="matt black", color="#1a1a1b", src="BAG"),
    dict(
        part="jog surround, browse dial top, CUE and PLAY keys, tempo cap",
        material="aluminium or silver-coloured plastic",
        finish="satin to spun silver",
        color="#c4c5c8",
        src="OFFL",
    ),
]
P.specs = dict(
    power="AC adapter, DC 12 V",
    weight_kg=6.0,
    jog="full size, touch top, colour display in the middle",
    pads="16, RGB lit",
    software="Serato DJ Pro",
    crossfader="MAGVEL",
    effects="14 BEAT FX, 4 SOUND COLOR FX",
)
P.io = [
    dict(panel="rear", what="MASTER 1 out, XLR male", count=2),
    dict(panel="rear", what="MASTER 2 out, RCA pair", count=1),
    dict(panel="rear", what="BOOTH out, 6.35 mm TRS", count=2),
    dict(panel="rear", what="CH1 and CH2 LINE in, RCA pairs", count=2),
    dict(panel="rear", what="CH3 and CH4 LINE / PHONO in, RCA pairs", count=2),
    dict(panel="rear", what="USB type B", count=2),
    dict(panel="rear", what="MIC 1, XLR and 6.35 mm combo", count=1),
    dict(panel="rear", what="MIC 2, 6.35 mm TRS", count=1),
    dict(panel="rear", what="DC IN 12 V", count=1),
    dict(panel="rear", what="SIGNAL GND terminal", count=1),
    dict(panel="front", what="PHONES 6.35 mm and 3.5 mm", count=2),
]
P.check("overall height, front drawing against the published height", 73.42, 73.4, "NEWS", 0.5)
P.check("depth with the cord hook, drawing with the rear parts against the published depth", 361.7, 361.4, "NEWS", 0.5)
P.check("depth of the case on the maker's straight top picture against the drawing", 353.3, 353.3, "TOP", 0.3)
P.check("desk to top face on the straight rear picture against the front drawing", 52.9, 53.0, "REAR", 0.5)

for part in ("shapes.py", "pieces.py", "places.py", "printing.py", "proof.py"):
    exec(open(f"{HERE}/{part}").read())

if __name__ == "__main__":
    sys.exit(0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)) else 1)
