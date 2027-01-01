"""Hercules DJControl Inpulse T7 Premium Edition. Run from the packet folder:  MEASURE_KIT=<kit> <python> tools/packet.py
Top view: x and y from the straight 3,000 px top picture of the standard T7 (4.446 px per mm), whose layout was laid over two straight pictures of the
Premium Edition (rest 0.3 mm). Heights: a common camera solution of six straight front, rear and underside pictures (work/joint2.py), four of them
of the Premium Edition or the maker's renders, two real photos. All heights "above the top" count from the deck top; the unit stands on its legs.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Num, Shape

ID = "hercules-djcontrol-inpulse-t7-premium"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- 1. sources
M = "T7_PREMIUM_USER_MANUAL.pdf"
for k, p, t in (
    ("M_BOX", 10, "Manual p.10: what is in the box of the Premium Edition"),
    ("M_SPEC", 11, "Manual p.11: technical specifications"),
    ("M_POWER", 13, "Manual p.13: power adapter"),
    ("M_OVER", 14, "Manual p.14: overview"),
    ("M_DECK", 15, "Manual p.15: numbered zones of a deck"),
    ("M_BROWSE", 23, "Manual p.23: browser encoder and its light ring"),
    ("M_MIX", 40, "Manual p.40: mixer zones"),
    ("M_REAR", 45, "Manual p.45: rear and front sockets"),
):
    P.source(k, M, page=p, title=t)
for k, f, t, tol in (
    ("S_TOP", "sonovente_93173_2.jpg", "Maker picture, standard T7 straight from above, 3,000 px, 4.45 px per mm", 0.3),
    ("P_TOP", "co_carousel_djci_t7premiumedition-1_5.jpg", "Maker picture, Premium straight from above, 1,000 px", 0.6),
    ("P_TOP2", "bigcommerce_4780981_20_1___07821.1783696236.webp", "Maker picture, Premium straight from above, 856 px", 0.6),
    (
        "P_HERO",
        "sonovente_93189_1.jpg",
        "Maker picture, Premium three-quarter from the front left; bare left platter, disc and thin slipmat above it",
        0.6,
    ),
    ("P_HIGH", "sonovente_93189_2.jpg", "Maker picture, Premium high front view", 0.5),
    ("P_BAG", "sonovente_93189_3.jpg", "Maker picture, Premium in its bag", None),
    ("P_REAR", "sonovente_93189_5.jpg", "Maker picture, Premium straight rear, legs out", 0.5),
    (
        "P_CASE",
        "co_productimage_djci_t7premiumediti.jpg",
        "Maker picture, Premium in the foam of its bag, unlit, from the front left",
        None,
    ),
    ("P_BOX", "sonovente_93189_6.jpg", "Maker picture, Premium retail box", None),
    ("P_FRONT", "sonovente_93189_7.jpg", "Maker picture, Premium straight front and rear, legs out", 0.6),
    (
        "P_CORNER",
        "sonovente_93189_8.jpg",
        "Maker picture, Premium front right corner straight on: heights, leg out and folded",
        0.4,
    ),
    ("P_KEYS", "sonovente_93189_9.jpg", "Maker picture, Premium autoloop knob, keys and channel fader close up", 0.4),
    ("P_GOLD", "sonovente_93189_10.jpg", "Maker picture, Premium gold plate and FX strip from above", 0.4),
    ("P_DECK", "sonovente_93189_11.jpg", "Maker picture, Premium left deck from the front", 0.6),
    ("P_MIX", "sonovente_93189_12.jpg", "Maker picture, Premium mixer straight from above, close up", 0.3),
    ("P_LOW", "sonovente_93189_13.jpg", "Maker picture, Premium mixer and pads, low angle", 0.8),
    ("S_FRONT", "sonovente_93173_3.jpg", "Maker picture, standard T7 straight front, legs folded, 4.56 px per mm", 0.4),
    ("S_MATS", "sonovente_93173_5.jpg", "Maker picture, standard T7 with disc and thick slipmat above the platter", None),
    ("S_LOW", "sonovente_93173_13.jpg", "Maker picture, standard T7 from the left front, bare platter", None),
    ("F_BOARD", "sonovente_127744_2.jpg", "Shop picture, Premium fader module: board from above", 0.4),
    ("F_BOARD3", "sonovente_127744_3.jpg", "Shop picture, Premium fader module: board, angled", None),
    ("F_PLATE", "sonovente_127744_4.jpg", "Shop picture, Premium fader module: gold plate straight on, 21 px per mm", 0.15),
    ("F_KIT", "sonovente_127744_5.jpg", "Shop picture, Premium fader module: plate, board, three caps, torx key, leaflet", 0.5),
    ("F_RAIL", "sonovente_127744_6.jpg", "Shop picture, inside of a dual rail fader", None),
    ("T_FRONT", "thomann_18451937.jpg", "Thomann photo, standard T7: straight front, legs out, 3,000 px", 0.5),
    ("T_REAR", "thomann_18451938.jpg", "Thomann photo, standard T7: straight rear, legs out, 3,000 px", 0.5),
    ("T_BOT", "thomann_18451972.jpg", "Thomann photo, standard T7: underside straight on, 3,000 px", 0.8),
    ("T_SOCK", "thomann_18451973.jpg", "Thomann photo, standard T7: rear sockets close up", None),
    ("T_DECK", "thomann_18451982.jpg", "Thomann photo, standard T7: left deck from above", None),
    ("T_END", "thomann_18451987.jpg", "Thomann photo, standard T7: corner from below, end panel, grip, wells", None),
    ("T_MIX", "thomann_18451997.jpg", "Thomann photo, standard T7: mixer", None),
    ("T_BARE", "thomann_18452002.jpg", "Thomann photo, standard T7: bare platter, motor pulley, slipmat", 0.8),
    ("T_SET", "thomann_18517743.jpg", "Thomann photo, everything in the box of the standard T7", None),
    (
        "R_USED",
        "long-mcquade_lg_1_e4d765890dddfc7544ee49db3265e9c5_PXL_20260105_162201393.MP.webp",
        "Photo of a used Premium in its bag, from above, with cable and adapter",
        None,
    ),
    (
        "R_BAG",
        "long-mcquade_lg_1_e4d765890dddfc7544ee49db3265e9c5_PXL_20260105_162210077.webp",
        "Photo of the closed bag of a used Premium",
        None,
    ),
    ("R_BELT", "nitrocdn_beltdrive.jpg", "Digital DJ Tips photo: motor pulley and belt under the lid", None),
    ("R_REAR", "nitrocdn_rear.jpg", "Digital DJ Tips photo: rear sockets with cables", None),
    ("R_NAMM", "bonedo_Hercules-DJControl-Inpulse-T7-Premium-Edition-1.jpg", "bonedo: Premium in use", None),
):
    P.source(k, f, title=t, tag="photo", tol=tol)
P.source(
    "SONO",
    url="https://www.sonovente.com/en-gb/hercules-dj-control-inpulse-t7-premium-p93189.html",
    title="Sonovente product page of the Premium: 652 x 350 x 90 mm, 5 kg, 100 mm tempo fader, bag",
    kind="page",
)
P.source(
    "MODULE",
    url="https://www.sonovente.com/en-gb/hercules-djc-i-t7-premium-fader-module-p127744.html",
    title="Sonovente page of the Premium fader module: plate 138 x 120 mm, board 123 x 80 mm, cap 22 x 13 x 8.5 mm, travel 45 mm, gold painted steel",
    kind="page",
)
P.source(
    "ANDER",
    url="https://www.andertons.co.uk/hercules-dj-control-inpulse-t7-premium-edition-uk-dj-controller/",
    title="Andertons product page: EVA bag with foam; states 33 x 26 x 8.5 cm",
    kind="page",
)
P.source(
    "GEAR",
    url="https://www.gearnews.com/hercules-djcontrol-inpulse-t7-premium-edition/",
    title="gearnews: launch in January 2024, 5 kg",
    kind="page",
)
P.source(
    "DDJT",
    url="https://www.digitaldjtips.com/reviews/hercules-djcontrol-inpulse-t7/",
    title="Digital DJ Tips review of the T7: motor, belt, 7 inch platter",
    kind="page",
)
T = P.drawing("work/snap.json", "S_TOP")

# ---------------------------------------------------------------- 2. levels and helpers
W = pub(652, "SONO", "overall width; the knob spacing then comes out at 30.0 and 54.0 mm, clean numbers")
D = photo(316.4, "S_TOP", "case, rear edge to front edge at the scale of 652 mm; underside photo 316.6", 0.6)
LEG = photo(
    35.0,
    "T_FRONT",
    "legs out: feet below the underside of the case, common solution of the front, rear and underside photos 35.2",
    0.7,
)
HB = photo(
    61.0,
    "T_REAR",
    "underside of the case to the deck top: six straight pictures together 61.1; single pictures 59.9 to 61.7",
    0.7,
)
H = photo(float(LEG) + float(HB), "T_FRONT", "legs out 35.0 plus case 61.0", 1.0)
BAND = 27.8
DX = (
    389.65  # the right deck is the left one moved by this much: platter openings 389.67, keys (parallax taken off) 389.6 to 389.7
)
DECKS = (("left", 0.0), ("right", DX))
CAMX, CAMY, CAMD = (
    326.0,
    143.0,
    1200.0,
)  # the top picture was seen from here above the deck top: found with the three rows of triangles and the disc


def fl(x, y, h):
    """a point h above the top, read on the top picture, moved back to where it really stands"""
    return CAMX + (x - CAMX) * (1 - h / CAMD), CAMY + (y - CAMY) * (1 - h / CAMD)


def box(x0, y0, x1, y1, src, tag="photo", tol=0.3, name="read"):
    return Shape(dict(x0=x0, y0=y0, x1=x1, y1=y1, x=(x0 + x1) / 2, y=(y0 + y1) / 2, w=x1 - x0, h=y1 - y0), src, tag, tol, name)


def ph(v, src="S_TOP", how=None, tol=0.3):
    return photo(v, src, how, tol)


def ab(z, src="T_REAR", how="read on the flattened photo", tol=0.6):
    """height above the desk of a point z below (minus) or above the deck top"""
    return photo(round(float(H) + z, 2), src, how, tol)


# ---------------------------------------------------------------- 3. body
P.identity = dict(
    brand="Hercules",
    model="DJControl Inpulse T7 Premium Edition",
    maker="Guillemot Corporation",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2024, "GEAR", "shown at NAMM, January 2024"),
    status="current",
    colours=["black with gold mixer plate"],
    list_size_note="652 x 350 x 90 mm is what the shops state. The width is right. The case itself is 316.4 mm deep; nothing on the unit reaches 350 mm. 90 mm is the height with the legs folded, to the tip of the spindle (measured 92).",
)
P.body(
    W,
    D,
    H,
    LEG,
    corner_r=est(0.8, "corners look square on every picture", 0.5),
    published=dict(
        width_mm=W,
        depth_mm=tp(350, "SONO"),
        height_mm=tp(90, "SONO"),
        weight_kg=tp(5, "SONO"),
        wrong_size_elsewhere="330 x 260 x 85 mm at Andertons",
    ),
    measured=dict(
        case_depth_mm=D,
        underside_to_deck_top_mm=HB,
        band_height_mm=ph(BAND, "T_REAR", "upper case, all round; front photo 28.0, render 27.6", 0.4),
        legs_out_mm=LEG,
        spindle_tip_above_deck_mm=ph(31.2, "S_FRONT", "three pictures: 31.1, 31.3, 32.2", 0.6),
        height_legs_folded_mm=ph(92.2, "S_FRONT", "underside to spindle tip", 1.0),
        height_legs_out_mm=ph(127.2, "T_FRONT", "desk to spindle tip", 1.3),
    ),
    feet=dict(
        count=4,
        kind="swing-out legs, shown out as on all pictures of the Premium; they fold flat into wells of the underside",
        centres_mm=[[43.6, 53.0], [43.6, 261.0], [608.4, 53.0], [608.4, 261.0]],
    ),
    engine=dict(
        body_color="#1c1c1e",
        face_color="#1d1d1f",
        top_color="#222224",
        legend_color="#e6e6e6",
        top_roughness=0.4,
        top_metalness=0.35,
        modules=[
            dict(name="left deck", x=[7.1, 256.1], color="#222224"),
            dict(name="mixer", x=[256.1, 396.3], color="#262628"),
            dict(name="right deck", x=[396.3, 644.9], color="#222224"),
        ],
    ),
)
P.materials = [
    dict(
        part="deck plates",
        material="black sheet with brush lines along x (metal or foil: not stated)",
        finish="satin, fine brush lines",
        color="#222224",
        src="P_DECK",
    ),
    dict(
        part="fader plate",
        material="steel, painted gold (Sonovente module page)",
        finish="fine metallic grain, satin, black print",
        color="#c9a052",
        src="P_GOLD",
    ),
    dict(part="FX strip and deck strips", material="plastic, gloss black", finish="mirror gloss", color="#060607", src="P_GOLD"),
    dict(part="case, pad field, mixer top", material="plastic", finish="fine matt grain", color="#1c1c1e", src="P_KEYS"),
    dict(
        part="platter",
        material="cast metal, painted (est)",
        finish="dark grey side with bright triangles, black grained top",
        color="#38383a",
        src="T_BARE",
    ),
    dict(part="knob rings", material="gold coloured metal or plating", finish="satin gold", color="#d3a347", src="P_KEYS"),
]
P.specs = dict(
    power="DC 18.5 V, 2.59 A, centre plus; adapter A481-1852590D, 100 to 240 V",
    audio="24 bit / 44.1 kHz; RCA 7 dBu, XLR 13 dBu, headphones 5 dBu",
    disc="7 inch control disc on a felt slipmat",
    faders="three dual rail 45 mm faders on one board (Premium), tempo faders 100 mm",
    weight_kg=5,
)
P.io = [
    dict(panel="rear", what="MASTER OUT, XLR male", count=2),
    dict(panel="rear", what="MASTER OUT, RCA", count=2),
    dict(panel="rear", what="MIC IN, 6.35 mm balanced", count=1),
    dict(panel="rear", what="USB-B", count=1),
    dict(panel="rear", what="power push button", count=1),
    dict(panel="rear", what="DC IN 18.5 V", count=1),
    dict(panel="rear", what="lock slot", count=1),
    dict(panel="front", what="HEADPHONES OUT, 6.35 mm and 3.5 mm", count=2),
]
P.check("gold plate, width: on the top picture and as published for the module", 138.6, 138, "MODULE", 0.8)
P.check("gold plate, depth", 120.4, 120, "MODULE", 0.8)
P.check("tempo fader slot against the published 100 mm", 100.5, 100, "SONO", 1.0)
P.check("fader board, depth at the scale of its published width of 123 mm", 79.0, 80, "MODULE", 1.5)
P.check("height with the legs folded, underside to spindle tip", 92.2, 90, "SONO", 3.0)
for f in ("pieces", "places", "shapes", "prints", "proof"):
    exec(compile(open(os.path.join(HERE, f + ".py")).read(), f + ".py", "exec"))
if __name__ == "__main__":
    sys.exit(0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)) else 1)
