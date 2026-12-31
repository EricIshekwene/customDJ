"""DDJ-1000 packet. Run:  python3 tools/packet.py [out folder]   (needs the private raw folder; see sources.json)

Frames: every drawing was read with vec.py --body so that x and y count from the same corner of the case (rear-left, seen from above).
x and y of the deck keys and of all printing come from the maker's straight top picture (it is an illustration without perspective, both
decks agree to 0.05 mm and 236 printed dots of the mixer lie within 0.01 mm of the drawing); sizes come from the drawings; heights from
the front drawing and from solved cameras. DDJ-1000SRT and DDJ-800: change WORDS/plates/tags, sources and the knob numbers."""

import json, math, os, re, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-ddj-1000"
RAW = os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), ID)
P = Packet(ID, raw=RAW, kit=KIT)

# ---- 1. sources ----------------------------------------------------------------------------------------------------------
M, SM = "manual/DDJ-1000_DRI1516A_manual.pdf", "service/DDJ1000.pdf"
P.source("M5", M, page=5, title="Operating instructions p.5: top view drawing of the whole unit", tag="drw", tol=0.15)
P.source("M6", M, page=6, title="Operating instructions p.6: deck drawing", tag="drw", tol=0.15)
P.source("M8", M, page=8, title="Operating instructions p.8: mixer and effect section drawing, jog display", tag="drw", tol=0.15)
P.source("M10", M, page=10, title="Operating instructions p.10: rear panel drawing", tag="drw", tol=0.3)
P.source("M11", M, page=11, title="Operating instructions p.11: front panel drawing", tag="drw", tol=0.2)
P.source(
    "Q15",
    "manual/DDJ-1000_DRH1656B_quickstart_manual.pdf",
    page=15,
    title="Quick start guide p.15: specifications, size and weight",
)
P.source("SM3", SM, page=3, title="Service manual p.3: exploded view of the bottom, knobs and caps")
P.source("SM5", SM, page=5, title="Service manual p.5: exploded view of the chassis and the rear sockets")
P.source("SM6", SM, page=6, title="Service manual p.6: exploded view of the control panel, boards and pads")
P.source("SM8", SM, page=8, title="Service manual p.8: exploded view of the upper case, face plates and every key")
P.source("SM10", SM, page=10, title="Service manual p.10: exploded view of the jog")
P.source("TOP", "pioneerdj_ddj-1000_1.png", title="Maker picture, straight from above, 3129 px", tag="photo", tol=0.15)
P.source("HERO", "pioneerdj_ddj-1000_2.png", title="Maker picture, three-quarter view, 3000 px")
P.source("FRONT", "pioneerdj_ddj-1000_3.png", title="Maker picture, high front view, 3000 px")
P.source("REAR", "pioneerdj_ddj-1000_4.png", title="Maker picture, rear straight on, 3000 px", tag="photo", tol=0.2)
OW = "edition DDJ-1000-OW (same unit in white and orange), real studio photo: "
P.source("OWTOP", "microcms-assets_C6C4026E-DA32-4EB8-80A5-E79BDD223EEE.png", title=OW + "from above, 3455 px")
P.source("OWFRONT", "microcms-assets_A152E2E1-52D3-4A46-B50C-DFCE61547C0B.png", title=OW + "front straight on, 4120 px")
P.source("OWREAR", "microcms-assets_F9DA94D3-1531-4901-BC67-EB18E84901CF.png", title=OW + "rear straight on, 4410 px")
P.source(
    "SRTBOTTOM",
    url="https://i.ebayimg.com/images/g/M88AAeSwwwtpeJvN/s-l1600.jpg",
    title="Real photo of a used DDJ-1000SRT, whole underside: the same bottom case (DNK6747) and feet (DEC3534) as the DDJ-1000",
    tag="photo",
    tol=1.0,
)
P.source("OWRIGHT", "microcms-assets_18D61DC2-0553-4EC6-BBE0-289502DBF3E1.png", title=OW + "right end straight on, 2745 px")
P.source("OWANGLE", "microcms-assets_2386F6A0-B4BC-48F9-964A-CF3F73B58259.png", title=OW + "three-quarter view, 3516 px")
P.source("OWHIGH", "microcms-assets_7680C666-46BC-405E-88CF-5541CC8C372F.png", title=OW + "from the front, high, 3232 px")
P.source("OWOFF", "microcms-assets_2152C68C-21F6-42CC-9C71-2770340CFAA2.jpg", title=OW + "all lights off, front middle close up")
P.source(
    "OWPADS", "microcms-assets_9F609405-9B52-4CB7-A76B-10019504E35A.jpg", title=OW + "all lights off, right deck and front corner"
)
P.source("JOGREAL", "djtechtools_jogwheel-display.jpg", title="Real photo, jog straight from above in coloured light, 1426 px")
P.source("JOGSIDE", "djtechtools_ddj-1000-full-size-jogs.jpg", title="Maker picture, right deck close up at an angle, 1853 px")
P.source("XFADE", "djtechtools_magvel-cross-fader.jpg", title="Maker picture, crossfader and assign switches close up, 1129 px")
P.source(
    "HAND",
    "microcms-assets_AE8BDA57-AFA3-41CD-BBD5-106F5DAFD7D6.jpg",
    title="Real photo in the dark, jog from the side with a hand on it",
)

T, DK, MX = P.drawing("work/whole.json", "M5"), P.drawing("work/deck.json", "M6"), P.drawing("work/mixer.json", "M8")
F, B = P.drawing("work/front.json", "M11"), P.drawing("work/rear.json", "M10")
WORDS = {q["n"]: q for q in json.load(open(f"{RAW}/work/words.json"))}  # printed words: drawn box + shift to the picture
LET = json.load(open(f"{RAW}/work/letters.json"))  # letter boxes inside the key plates and the white tags, read on the picture


def top(v, how, tol=0.15):
    return photo(v, "TOP", how, tol)


def fr(v, how="front drawing, side outline", tol=0.2):
    return drw(v, "M11", how, tol)


def pl(v, how, src="M6", tol=0.15):
    return drw(v, src, how, tol)


def low(v, how, tol=0.4):
    return est(v, how, tol)


def ring(x, y, r):
    return [round(float(x) - r, 2), round(float(y) - r, 2), round(float(x) + r, 2), round(float(y) + r, 2)]


# ---- 2. body -------------------------------------------------------------------------------------------------------------
W, D = pub(708, "Q15", "width stated by the maker; every drawing is scaled to it"), drw(
    353.28, "M5", "depth of the case alone in the top view drawing", 0.2
)
H = drw(52.92, "M11", "desk to the top face", 0.2)
FOOT = drw(1.93, "M11", "desk to the bottom plate", 0.3)
HF = float(H)
DX = 460.93  # right deck = left deck + this much, measured on 20 keys and on the printing
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-1000",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=4,
    year_released=2018,
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black DDJ-1000", "white and orange DDJ-1000-OW (same shapes)"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(1.0, "M5", "drawn corner of the case", 0.5),
    published=dict(
        width_mm=W,
        depth_mm=pub(361.4, "Q15", "with the rear parts: the case is 353.3 deep, the cable hook stands 8.5 out"),
        height_mm=pub(73.4, "Q15", "desk to the pointer of the tall knobs"),
        weight_kg=pub(6.0, "Q15"),
    ),
    measured=dict(
        overall_height_mm=fr(73.4, "top of the pointer of the tall knobs"),
        case_lower_edge_above_desk_mm=fr(2.23, "case; the bottom plate ends 0.3 lower"),
    ),
    feet=dict(count=5, size_mm=[40, 40], centres_mm=None, note="square flat pads; see foot"),
    engine=dict(
        body_color="#1a1a1b",
        face_color="#161617",
        top_color="#222223",
        legend_color="#e6e6e6",
        legend_dim_color="#a9a9a9",
        top_roughness=0.38,
        top_metalness=0.35,
        modules=[dict(id="mixer", x=[246.8, 461.5], color="#0a0a0b")],
    ),
    modules=[
        dict(id="deck_left", x=[3.4, 243.7], finish="black brushed metal, hairlines run left to right"),
        dict(id="mixer", x=[246.8, 461.5], finish="smooth gloss black", color="#0a0a0b"),
        dict(id="deck_right", x=[464.6, 704.6], finish="black brushed metal, hairlines run left to right"),
    ],
    seams=[dict(x=243.7), dict(x=246.8), dict(x=461.5), dict(x=464.6)],
)
P.materials = [
    dict(
        part="deck plates",
        material="aluminium sheet (est)",
        finish="black, brushed left to right, satin",
        color="#222223",
        src="TOP",
    ),
    dict(part="mixer plate", material="sheet with a gloss black print (est)", finish="smooth, gloss", color="#0a0a0b", src="TOP"),
    dict(part="case", material="ABS (est)", finish="fine matt texture", color="#1a1a1b", src="HERO"),
    dict(part="jog rim", material="plastic", finish="matt black", color="#1c1c1d", src="TOP"),
]
P.specs = dict(
    power="AC adapter, DC 12 V",
    weight_kg=6.0,
    jog="full size, touch top, colour display in the middle",
    pads="16, RGB lit",
    software="rekordbox dj",
    crossfader="MAGVEL",
)
P.io = [
    dict(panel="rear", what="MASTER 1 out, XLR male", count=2),
    dict(panel="rear", what="MASTER 2 out, RCA pair", count=1),
    dict(panel="rear", what="BOOTH out, 6.35 mm TRS", count=2),
    dict(panel="rear", what="LINE / PHONO in, RCA pairs", count=4),
    dict(panel="rear", what="USB type B", count=2),
    dict(panel="rear", what="MIC 1, XLR and 6.35 mm combo", count=1),
    dict(panel="rear", what="MIC 2, 6.35 mm TRS", count=1),
    dict(panel="rear", what="DC IN 12 V", count=1),
    dict(panel="front", what="PHONES 6.35 mm and 3.5 mm", count=2),
]
P.check("overall height, front drawing against the published height", 73.6, 73.4, "Q15", 0.5)
P.check("depth with the cable hook, top view drawing against the published depth", 361.8, 361.4, "Q15", 0.5)
P.check("width to depth of the case on the straight top picture against the drawing", 708 / 2.0033, 353.28, "TOP", 0.5)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pieces.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "places.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "printing.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "proof.py")).read())

if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
