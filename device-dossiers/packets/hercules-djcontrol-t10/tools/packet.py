"""Hercules DJControl T10 packet. Run from anywhere:  MEASURE_KIT=<kit> <python> tools/packet.py
Heights: the elevations count from the underside of the case (z0). The case stands on eight pips, so z = z0 + GAP; the deck top is z0 61.1.
x and y come from the manual's top view drawing (p.6), scaled to the published 950 mm; its depth comes out at 353.35 (published 353).
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Num, Shape

ID = "hercules-djcontrol-t10"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---------------------------------------------------------------- 1. sources
M = "HERCULES_DJC_T10_-_USER_MANUAL_EN.pdf"
for k, p, t, tag, tol in (
    ("TOP", 6, "Manual p.6: top view line drawing, whole unit", "drw", 0.6),
    ("ZONES", 15, "Manual p.15: numbered zones of a deck", None, None),
    ("ZONES2", 17, "Manual p.17: numbered zones of the mixer", None, None),
    ("PLATE_D", 18, "Manual p.18: platter, slipsheet, slipmat, disc", None, None),
    ("LAYERS", 20, "Manual p.20: layers on the platter", None, None),
    ("BROWSE_D", 28, "Manual p.28: browser encoder and its light ring", None, None),
    ("MIX_D", 45, "Manual p.45: mixer controls", None, None),
    ("XF_D", 52, "Manual p.52: crossfader, cut-lag, reverse, curve, feeling", None, None),
    ("REAR_D", 55, "Manual p.55: rear outputs", None, None),
    ("POWER_D", 58, "Manual p.58: power switch, DC-IN and USB sockets", None, None),
    ("FEET_D", 60, "Manual p.60: the four retractable feet", None, None),
    ("CONN_D", 62, "Manual p.62: connections", None, None),
    ("EL_R", 91, "Manual p.91: rear elevation drawing", "drw", 0.3),
    ("EL_F", 93, "Manual p.93: front elevation drawing, legs out", "drw", 0.3),
    ("SPEC", 106, "Manual p.106: technical specifications", None, None),
):
    P.source(k, M, page=p, title=t, tag=tag, tol=tol)
for k, f, t, tol in (
    ("S_TOP", "sera_top-down-flat-xl.jpg", "Serato: straight-on top picture, 1800 px", 0.3),
    ("S_ANG", "sera_top-right-angle-xl.jpg", "Serato: three-quarter view from the front left", 0.6),
    ("S_FRONT", "sera_front-xl.jpg", "Serato: straight-on front, legs out", 0.3),
    ("S_REAR", "sera_back-xl.jpg", "Serato: straight-on rear, legs out", 0.3),
    ("S_HERO", "sera_hero-xl.jpg", "Serato: straight-on top view on a dark ground", 0.3),
    ("T_ANG", "21610954_800.jpg", "Thomann photo: three-quarter view from the front left", 1.0),
    ("T_ANG2", "21610959_800.jpg", "Thomann photo: three-quarter view from the front right", 1.0),
    ("T_FRONT", "21611015_800.jpg", "Thomann photo: high front view", 1.0),
    ("T_REAR", "21611024_800.jpg", "Thomann photo: high rear view", 1.0),
    ("T_TOP", "21610984_800.jpg", "Thomann photo: straight-on top view", 1.0),
    ("T_MIXT", "21610994_800.jpg", "Thomann photo: upper mixer, FX strip, pads", 0.5),
    ("T_MIX", "21610964_800.jpg", "Thomann photo: whole mixer from above", 0.6),
    ("T_PADS", "21610969_800.jpg", "Thomann photo: pads, meter, faders, crossfader cap", 0.6),
    ("T_DECK", "21610970_800.jpg", "Thomann photo: right side of a deck", 0.6),
    ("T_FPAN", "21610979_800.jpg", "Thomann photo: front recess", 0.4),
    ("T_RPAN", "21610989_800.jpg", "Thomann photo: rear sockets of the mixer", 0.4),
    ("T_BOT", "21610999_800.jpg", "Thomann photo: underside", 1.0),
    ("T_END", "21611009_800.jpg", "Thomann photo: right end panel and underside corner, legs out", 1.0),
    ("T_SET", "21611014_800.jpg", "Thomann photo: everything in the box", None),
    ("T_ADP", "21611004_800.jpg", "Thomann photo: power adapter", None),
    ("V_DECK", "virtualdj_DeckControls.png", "VirtualDJ manual: deck from above", 0.8),
    ("V_MIX", "virtualdj_Mixer.png", "VirtualDJ manual: mixer from above", 0.8),
    ("V_FRONT", "virtualdj_Frontpanel.png", "VirtualDJ manual: front recess", 0.8),
    ("V_REAR", "virtualdj_Rearpanel.png", "VirtualDJ manual: rear sockets", 0.8),
    ("H_ANG", "DJControlT10_Angle_-_Small.png", "Hercules support: three-quarter view", None),
    ("H_LAY", "BasicContent-DJControlT10-Module2-1-500x500-1.jpg", "Hercules: layers over the bare platter", None),
    ("H_XF", "BasicContent-DJControlT10-Module2-2-500x500-1.jpg", "Hercules: InduXfader cap and meter close up", None),
    ("H_KEYS", "BasicContent-DJControlT10-Module3-3-500x500-1.jpg", "Hercules: 33/45, slip release and stems keys", None),
    ("H_LIFE", "hercules_LIFESTYLE-1.jpg", "Hercules: hands on the knobs, seen from the rear, 1920 px", 0.8),
    ("H_SUZ", "hercules_DR-SUZUKI.png", "Hercules: bare platter with slipsheet, slipmat and disc above it, 1920 px", 0.8),
    ("H_CLUB", "BasicContent-DJControlT10-Module3-2-500x500-1.jpg", "Hercules: unit in use, seen from the rear", None),
):
    P.source(k, f, title=t, tag="photo", tol=tol)
P.source(
    "SUPPORT",
    url="https://support.hercules.com/en/product/djcontrolt10-en/",
    title="Hercules support page: manual, drivers, videos on removing the centre plate and the platter",
    kind="page",
)
P.source("HERC", url="https://www.hercules.com/en-us/product/djcontrol-t10/", title="Hercules product page", kind="page")
P.source(
    "THOM",
    url="https://www.thomann.co.uk/hercules_dj_control_t10.htm",
    title="Thomann product page: sizes 950 x 350 x 95 mm",
    kind="page",
)
P.source(
    "SONO",
    url="https://www.sonovente.com/en-gb/hercules-djcontrol-t10-p121632.html",
    title="Sonovente product page: 950 x 353 x 95 mm folded, 130 mm extended",
    kind="page",
)
P.source(
    "HOOK",
    url="https://thedjhookup.com/products/hercules-djcontrol-t10",
    title="The DJ Hookup product page: 37.4 x 13.9 x 3.7 in folded, 5.1 in extended",
    kind="page",
)
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/hercules-djcontrol-t10-dj-controller-test/",
    title="bonedo review: plastic case, metal knob pins, compartment in the underside",
    kind="page",
)
P.source(
    "DDJT",
    url="https://www.digitaldjtips.com/hercules-unveils-djcontrol-t10/",
    title="Digital DJ Tips: metal top plates",
    kind="page",
)
P.source(
    "INNO",
    url="http://www.innofader.com/fitting.php",
    title="Innofader fitting guide: body 77.5 x 13 x 45 mm, screws 65 mm apart",
    kind="page",
)
T = P.drawing("work/top.json", "TOP")

# ---------------------------------------------------------------- 2. levels and helpers
GAP = est(
    0.6,
    "eight small pips hold the case off the desk; 0.6 makes the total height 95.0, which two shops state; not seen from the side",
    0.4,
)
G = float(GAP)
H = drw(61.1 + G, "EL_F", "61.1 from the underside of the case to the deck top on the elevation, plus 0.6 for the pips", 0.5)
W, D = pub(950, "SPEC"), drw(353.35, "TOP", "depth of the drawing at 950 mm width; the maker states 353", 0.4)
DX = 589.03  # right deck = left deck moved by this much on the drawing
DECKS = (("left", 0.0), ("right", DX))
wj = {w["n"]: w["box"] for w in json.load(open(f"{RAW}/work/words.json"))}


def box(x0, y0, x1, y1, src, tag="photo", tol=0.3, name="read"):
    """a rectangle read by hand: x0, y0 (z low on the walls), x1, y1"""
    return Shape(dict(x0=x0, y0=y0, x1=x1, y1=y1, x=(x0 + x1) / 2, y=(y0 + y1) / 2, w=x1 - x0, h=y1 - y0), src, tag, tol, name)


def word(*ns):
    b = [wj[n] for n in ns]
    return box(
        min(q[0] for q in b),
        min(q[1] for q in b),
        max(q[2] for q in b),
        max(q[3] for q in b),
        "TOP",
        "drw",
        0.6,
        "word " + "+".join(map(str, ns)),
    )


def ph(v, src="S_TOP", how=None, tol=0.3):
    return photo(v, src, how, tol)


def el(v, how=None, tol=0.3, src="EL_F"):
    return drw(v, src, how, tol)


def fz(z0, src="S_FRONT", how="read on the straight-on picture", tol=0.4):
    """height above the desk of a point read above the underside of the case"""
    return photo(z0 + G, src, how + ", counted from the underside, plus 0.6", tol)


def both_sides(half):
    """a closed outline from its right half, bottom to top: [[x, z], ...]"""
    return [[-x, z] for x, z in half] + [[x, z] for x, z in reversed(half)]


# ---------------------------------------------------------------- 3. body
P.identity = dict(
    brand="Hercules",
    model="DJControl T10",
    maker="Guillemot Corporation",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=est(2026, "manual, shop pages and reviews are all from 2026", 0),
    status="current",
    colours=["black"],
    list_size_note="our list said 800 x 400 x 100 mm; the maker states 950 x 353 x 92.5 mm with the feet folded",
)
P.body(
    W,
    D,
    H,
    GAP,
    corner_r=est(0.8, "the corners look square on the drawing and on every picture", 0.5),
    published=dict(
        width_mm=W,
        depth_mm=pub(353, "SPEC"),
        height_feet_folded_mm=pub(92.5, "SPEC"),
        height_feet_out_mm=pub(130, "SPEC"),
        weight_kg=pub(7.3, "SPEC"),
        box_mm="1050 x 470 x 190 (hercules.com)",
    ),
    measured=dict(
        flat_top_depth_mm=drw(350.41, "TOP", "between the two top edges, y 1.47 to 351.88", 0.6),
        underside_to_deck_top_mm=el(61.1, "elevation", 0.3),
        band_height_mm=el(28.0, "upper case all round, z0 33.1 to 61.1", 0.3),
        spindle_tip_above_desk_mm=el(94.4 + G, "z0 94.4 plus the pips", 0.5),
        leg_tip_below_case_mm=el(34.8, "legs out", 0.3),
    ),
    feet=dict(
        count=4,
        kind="swing-out legs, shown folded; eight pips 3 mm in diameter carry the case when they are folded",
        centres_mm=None,
    ),
    engine=dict(
        body_color="#1f1f21",
        face_color="#2b2b2d",
        top_color="#262628",
        legend_color="#e4e4e4",
        top_roughness=0.38,
        top_metalness=0.6,
        modules=[
            dict(name="left deck", x=[6.51, 353.86], color="#262628"),
            dict(name="mixer", x=[353.86, 596.15], color="#262628"),
            dict(name="right deck", x=[596.15, 943.5], color="#262628"),
        ],
    ),
)
P.materials = [
    dict(
        part="deck, mixer and centre plates",
        material="metal sheet, brushed across the unit, black (metal: Digital DJ Tips)",
        finish="fine horizontal brush lines, satin",
        color="#262628",
        src="T_MIXT",
    ),
    dict(
        part="FX strip",
        material="clear-coated plastic, high gloss black",
        finish="mirror gloss, it reflects the knobs",
        color="#0b0b0b",
        src="T_MIXT",
    ),
    dict(part="case", material="plastic (bonedo review)", finish="fine matt texture", color="#1f1f21", src="T_END"),
    dict(part="keys", material="plastic, matt", finish="satin, white print", color="#303032", src="S_TOP"),
    dict(
        part="platter",
        material="die-cast aluminium (manual p.106)",
        finish="dark grey paint with bright triangles",
        color="#343436",
        src="S_TOP",
    ),
    dict(
        part="disc",
        material="black vinyl with a dark printed label",
        finish="gloss with fine grooves",
        color="#141415",
        src="S_TOP",
    ),
]
P.specs = dict(
    power="DC 18.5 V, 2.59 A, centre plus; adapter A481-1852590D",
    platter="die-cast aluminium, 290 mm, servo belt drive, three-phase brushless DC motor, 0.16 N.m, 33 1/3 and 45 rpm",
    disc="251.6 mm, 102.5 g",
    crossfader="InduXfader, contactless (induction), Innofader approved, cut-lag 0.1 to 5 mm (bonedo)",
    weight_kg=7.3,
)
P.io = [
    dict(panel="rear", what="DC-IN 18.5 V", count=1),
    dict(panel="rear", what="power rocker switch", count=1),
    dict(panel="rear", what="USB-C", count=2),
    dict(panel="rear", what="AUX IN, RCA, unbalanced", count=2),
    dict(panel="rear", what="MIC IN, XLR / 6.35 mm combo, balanced", count=1),
    dict(panel="rear", what="MASTER OUT, RCA, unbalanced", count=2),
    dict(panel="rear", what="MASTER OUT, XLR male, balanced", count=2),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm, balanced", count=2),
    dict(panel="rear", what="lock slot", count=1),
    dict(panel="front", what="HEADPHONES OUT, 6.35 mm and 3.5 mm", count=2),
]
P.check("depth of the drawing scaled by its width", 353.35, 353, "SPEC", 0.5)
P.check("platter diameter at the deck level (elevation)", 290.4, 290, "SPEC", 0.5)
P.check("disc diameter (drawing)", 251.45, 251.6, "SPEC", 0.5)
P.check("overall height, legs out (elevation: spindle tip to leg tip)", 94.4 + 34.8, 130, "SPEC", 1.0)
P.check("overall height, legs folded, with the 0.6 mm pips (shops)", 94.4 + G, 95, "SONO", 1.0)
P.check("overall height, legs folded, from the underside of the case", 94.4, 92.5, "SPEC", 2.5)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pieces.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "places.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "shapes.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prints.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "proof.py")).read())
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
