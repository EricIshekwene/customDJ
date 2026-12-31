"""Novation Twitch packet (DJ controller of 2011 with two touch strips).
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private raw folder; see sources.json)

Where the numbers come from
  TOP, REARD, FRONTD  vector drawings of the English user guide, pages 10, 11 and 12. Circles are round to 0.01 mm, width set to 350 mm; its inside is 0.43 % too small (see S).
  FLAT, HERO, ANGLE   three Serato photos of one real unit; OVER, PRESS34 two maker photos. 370 printed labels of the drawing were found in them by
                      image matching and all five cameras solved together (0.07 mm): the depth of 261.4 mm and every place are proven that way.
  Heights             drawings, then read again on the straight maker photos FRONT and REAR and by laying two solved photos on one level.
  Where the drawing and the real unit differ (crossfader screws, crossfader scale, light bars of the strips) the photos are used, and it is said.
x runs right from the player's left edge, y from the rear edge of the case toward the player, z up from the desk."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "novation-twitch"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ==== sources ================================================================================================================================
UG, GSG = "novationtwitchmanualen.pdf", "twitchtraktorgsg2.pdf"
P.source("TOP", UG, page=10, title="User guide p.10: top view, vector drawing", tag="drw", tol=0.15)
P.source("REARD", UG, page=11, title="User guide p.11: rear view, vector drawing", tag="drw", tol=0.3)
P.source("FRONTD", UG, page=12, title="User guide p.12: front view, vector drawing", tag="drw", tol=0.3)
for pg, ti in (
    (7, "what is in the box: overlay, USB cable, CD, guides"),
    (13, "browse section"),
    (14, "mixer section"),
    (15, "master section"),
    (16, "deck controls"),
    (18, "master FX and mic/aux"),
    (19, "connections"),
    (71, "specifications (audio)"),
):
    P.source(f"G{pg}", UG, page=pg, title=f"User guide p.{pg}: {ti}")
P.source(
    "PROG",
    "twitch-programmers-reference2.pdf",
    title="Programmer's reference: lights and messages of every control, touch strip with 9 bit places",
)
P.source(
    "GSG1",
    GSG,
    page=1,
    title="Traktor overlay guide p.1: large photo of the unit with the overlay on it (accessory)",
    tag="photo",
    tol=1.0,
)
for pg in (3, 4, 5, 6, 7):
    P.source(f"GSG{pg}", GSG, page=pg, title=f"Traktor overlay guide p.{pg}: drawing of a part of the overlay (accessory)")
P.source(
    "CDM",
    url="https://cdm.link/novation-serato-touchstrip-twitch-pics-inside-details-on-the-dj-controllerist-collaboration/",
    kind="page",
    title="CDM article with the maker's own data: 350 mm W x 275 mm D x 65 mm H, 1.8 kg",
)
P.source(
    "DDJT",
    url="https://www.digitaldjtips.com/novation-twitch-review/",
    kind="page",
    title="Digital DJ Tips review: single sheet of 1 mm brushed black metal on top, thick black plastic body",
)
P.source(
    "MAKER", url="https://novationmusic.com/products/twitch", kind="page", title="Maker: product page with three 2,400 px photos"
)
P.source(
    "OVER", "overhead-2400-2400__63640.1702975724.jpg", title="Maker photo straight from above, 2,400 px", tag="photo", tol=0.15
)
P.source("REAR", "rear-2400-2400__83229.1702975724.jpg", title="Maker photo straight from behind, 2,400 px", tag="photo", tol=0.3)
P.source(
    "FRONT", "front-2400-2400__00298.1702975724.jpg", title="Maker photo straight from the front, 2,400 px", tag="photo", tol=0.3
)
P.source(
    "FLAT",
    "sera_novation-twitch-top-down-flat-xl.jpg",
    title="Serato hardware page: real unit straight from above, 1,800 px",
    tag="photo",
    tol=0.15,
)
P.source(
    "HERO",
    "sera_novation-twitch-hero-shot-xl.jpg",
    title="Serato hardware page: real unit high from the front, 1,800 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "ANGLE",
    "sera_novation-twitch-top-down-angle-xl.jpg",
    title="Serato hardware page: real unit, three-quarter view, 1,800 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "SREAR", "sera_novation-twitch-reverse-xl.jpg", title="Serato hardware page: rear wall of a real unit", tag="photo", tol=0.3
)
P.source(
    "PRESS34",
    "pcdn_twitch1.jpg",
    title="Maker press photo, three-quarter view from the front left, 1,600 px",
    tag="photo",
    tol=0.3,
)
P.source("PRESSTOP", "pcdn_twitch2.jpg", title="Maker press photo from above, 1,600 px")
P.source(
    "LOWREAR",
    "futurecdn_8ac67e4b1a2fb0f996929298801948ff.jpg",
    title="MusicRadar: low view from behind; shows the four pods, their chamfers and the right end",
    tag="photo",
    tol=2,
)
P.source("C_PLAY", "pcdn_play.jpg", title="DJ TechTools close-up: PLAY, CUE and white keys, edge of the touch strip")
P.source("C_SWIPE", "pcdn_swipe.jpg", title="DJ TechTools close-up: deck A and its touch strip")
P.source("C_SLICER", "pcdn_slicer.jpg", title="DJ TechTools: unit low from the front left; pads and front edge")
P.source("C_PITCH", "pcdn_pitch.jpg", title="DJ TechTools close-up: pitch knob, white keys, SHIFT plate, corner of the strip")
P.source("C_OUT", "pcdn_outputs.jpg", title="DJ TechTools close-up: jacks, booth sockets with plugs, booth switch")
P.source(
    "C_REAR",
    "digitaldjtips_inputs-novation-twitch-review.jpg",
    title="Digital DJ Tips close-up: aux sockets, aux gain, switch, USB, lock slot, knob profiles",
)
P.source(
    "C_MIX",
    "digitaldjtips_mixer-2-novation-twitch-review.jpg",
    title="Digital DJ Tips close-up: caps, slots, screws, level lights",
)
P.source(
    "C_TRANS", "digitaldjtips_transport-novation-twitch-review.jpg", title="Digital DJ Tips close-up: deck B keys and pitch knob"
)
P.source("C_STRIP", "digitaldjtips_touchstrip-novation-twitch-review.jpg", title="Digital DJ Tips close-up: touch strip")
P.source("C_KNOBS", "digitaldjtips_knobs-novation-twitch-review.jpg", title="Digital DJ Tips close-up: knobs")
P.source("C_FX", "digitaldjtips_fader-fx-novation-twitch-review.jpg", title="Digital DJ Tips close-up: fader FX")
P.source(
    "OV_HAND",
    "digitaldjtips_traktor-overlay-novation-twitch-review.jpg",
    title="Digital DJ Tips: overlay bent up by hand (accessory)",
)
P.source("OV_OFF", "pcdn_overlay-off.jpg", title="DJ TechTools: overlay lifted off the unit (accessory)")
P.source("OV_ON", "futurecdn_f0bae83c72b2493f4edd13965712affd.jpg", title="MusicRadar: unit with the overlay on it (accessory)")
P.source(
    "OV_ON2", "digitaldjtips_traktor-novation-twitch-review.jpg", title="Digital DJ Tips: unit with the overlay on it (accessory)"
)
P.source("OV_USE", "digitaldjtips_twitch_action.jpg", title="Digital DJ Tips: unit with the overlay in use (accessory)")
MKT = "https://www.marktplaats.nl/v/muziek-en-instrumenten/dj-sets-en-draaitafels/m2476006536-novation-twitch-controller-in-nette-staat-met-usb-kabel"
P.source("U_TOP", "marktplaats_4dbc1856-0b1e-4f48-af6c-911882b925a3.jpg", title="Used unit (later run) with its silver USB cable")
P.source("U_FRONT", "marktplaats_48a96b5d-f47e-4fd9-bcc8-9ffc468e63d7.jpg", title="Used unit (later run) from the front")
P.source(
    "U_LEFT",
    "marktplaats_287ab339-f9ee-4056-b37f-c8459f4e9673.jpg",
    title="Used unit from the front left: mic jack, mic gain, front pod",
)
P.source(
    "U_RIGHT",
    "marktplaats_ff934025-e799-4727-83be-cb2aedb84cfa.jpg",
    title="Used unit from the front right: phones jacks, front pod",
)
P.source("U_REAR", "marktplaats_d3fc0bf2-b253-456a-bd7d-ceff26c3366a.jpg", title="Used unit from behind")
P.source(
    "AMAZONA",
    url="https://www.amazona.de/test-novation-twitch-dj-controller/",
    kind="page",
    title="Amazona test: channel faders 60 mm, crossfader 45 mm travel",
)
T = P.drawing("work/top0.json", "TOP")
RD = P.drawing("work/rear0.json", "REARD")
FD = P.drawing("work/front0.json", "FRONTD")

# ---- true size of the printing. In the drawing the outline is 350 mm wide, but its inside is drawn 0.43 % too small: between the printed words the real case is
# 348.6 (REAR), 348.5 (FRONT) and 348.4 mm (FLAT, OVER, with the edge) wide in drawing mm. The case is 350 mm (published), so everything inside counts x 1.0043. The
# knobs then stand 28.95 mm apart and the RCA sockets 13.99 mm. All places below are typed as drawn; S brings them to true size, counted from the middle of the case.
S = 1.0043


def mv(v, c=0.0):
    """a drawn length (c = 0) or a drawn place (c = middle of the case) in true mm, tag and source kept"""
    if v is None:
        return None
    n = round(c + (float(v) - c) * S, 3)
    return Num(n, v.c, v.src, v.tol, v.how) if isinstance(v, Num) else n


CX0, CY0 = 175.0, 130.7
o_ = lambda v, how=None, tol=0.15, src="TOP": drw(v, src, how, tol)  # outline of the case: true as drawn
q_ = o_
qf = lambda v, how=None, tol=0.2, src="FLAT+OVER": photo(v, src, how, tol)  # places, scaled when they are set
d_ = lambda v, how=None, tol=0.15, src="TOP": drw(v, src, how, tol) if tol == 0 else mv(drw(v, src, how, tol))  # lengths
f_ = lambda v, how=None, tol=0.2, src="FLAT+OVER": photo(v, src, how, tol) if tol == 0 else mv(photo(v, src, how, tol))
h_ = lambda v, how=None, tol=0.3, src="FRONTD+FRONT+REAR": drw(v, src, how, tol)
r_ = lambda v, how=None, tol=0.2, src="REARD+REAR": drw(v, src, how, tol)
w_ = lambda v, how=None, tol=0.2, src="FRONTD+FRONT": drw(v, src, how, tol)

# ==== body ===================================================================================================================================
W, D = pub(350, "CDM"), o_(261.4, "depth of the case", 0.5)
OUT = {"lower_case", "upper_case", "corner_left", "corner_right", "metal_plate", "metal_plate_mixer", "overlay", "usb_cable"} | {
    f"foot_{i}" for i in (1, 2, 3, 4)
}
place0, put0, text0, print0, brand0, ctl0 = P.place, P.put, P.text, P.print, P.brand, P.control_of
bx = lambda r, face="top": [
    mv(r[0], CX0),
    mv(r[1], CY0) if face == "top" else r[1],
    mv(r[2], CX0),
    mv(r[3], CY0) if face == "top" else r[3],
]
at_ = lambda a, face="top": (mv(a[0], CX0), mv(a[1], CY0) if face == "top" else a[1])


def place(part, id, x, y, z, *a, **k):
    if id not in OUT:
        x, y = mv(x, CX0), (mv(y, CY0) if k.get("face") not in ("rear", "front") else y)
    return place0(part, id, x, y, z, *a, **k)


def put_(part, id, at, section, name, face="top", **k):
    if k.get("slot"):
        k["slot"] = {
            a: (mv(v, CX0) if a in ("x", "x0", "x1") else mv(v, CY0) if a in ("y", "y0", "y1") else v)
            for a, v in k["slot"].items()
        }
    if k.get("scale"):
        k["scale"] = {
            a: (mv(v, CX0) if a in ("x0", "x1") else mv(v, CY0) if a in ("y0", "y1") else v) for a, v in k["scale"].items()
        }
    return put0(part, id, at_(at, face), section, name, face=face, **k)


def print_(kind, rect, src, face="top", **k):
    m = lambda q: [mv(q[0], CX0), mv(q[1], CY0) if face == "top" else q[1]]
    if k.get("points"):
        k["points"] = [m(q[:2]) + (m(q[2:4]) if len(q) == 4 else []) for q in k["points"]]
    if k.get("outlines"):
        k["outlines"] = [[m(q) for q in o] for o in k["outlines"]]
    if k.get("centre"):
        k["centre"] = m(k["centre"])
    return print0(kind, bx(rect, face), src, face=face, **k)


def ctl_(ids, id, at, *a, **k):
    L = k.get("leds")
    k["leds"] = dict(L, pitch=mv(L["pitch"]), y0=mv(L["y0"], CY0), columns=[mv(c, CX0) for c in L["columns"]]) if L else None
    return ctl0(ids, id, at_(at), *a, **k)


P.place, P.put, P.print, P.control_of = place, put_, print_, ctl_
P.text = lambda text, at=None, src=None, face="top", **k: text0(text, bx(at, face), src, face=face, **k)
P.brand = lambda rect, src, what, face="top", **k: brand0(bx(rect, face), src, what, face=face, **k)
FOOT = est(2.0, "no picture shows the feet; with 2 mm the knobs end at 63.6 mm, published 65 mm", 1.0)
F = float(FOOT)
PLATE = 43.8  # top of the metal plate above the lowest edge of the pods
H = h_(
    PLATE + F, "top of the metal plate: 44.0 in both drawings, 43.6 to 44.0 on the straight photos, plus the feet (estimate)", 1.0
)
SEAM, WALLB, UNDER, CORN = (
    35.4,
    22.8,
    18.2,
    PLATE - 0.2,
)  # above the pods: joint of the two shells, lower end of the walls, flat underside, plastic corner fields
Z = lambda z: round(z + F, 3)  # height above the pods' lowest edge -> above the desk
P.identity = dict(
    brand="Novation",
    model="Twitch",
    maker="Focusrite Audio Engineering Ltd.",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2011, "CDM", "shown and sold in 2011"),
    status="discontinued",
    article="FA0257-01 (user guide)",
    naming='Show as "in the style of a 2-channel DJ controller with touch strips"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=o_(1.4, "upright edges", 0.3),
    published=dict(
        width_mm=pub(350, "CDM"),
        depth_mm=pub(275, "CDM", "with the sockets at the rear and the gain knob in front"),
        height_mm=pub(65, "CDM", "with the knobs"),
        weight_kg=pub(1.8, "CDM"),
    ),
    measured=dict(
        seam_above_pods_mm=h_(SEAM, "joint of upper and lower shell"),
        wall_end_above_pods_mm=h_(WALLB, "chamfer starts", 0.4),
        underside_above_pods_mm=h_(UNDER, "flat underside"),
        chamfer_run_mm=h_(4.55, "all four sides"),
        pods_mm=dict(
            rear_w=h_(110.7, "x 17.4 to 128.1 and mirrored"),
            front_w=h_(52.4, "x 17.4 to 69.8 and mirrored", 0.9),
            rear_depth=photo(39.5, "LOWREAR", "side face ends at 35 mm, then the chamfer", 2.5),
        ),
    ),
    feet=dict(
        count=4, dia_mm=10, centres_mm=[[44, 20], [306, 20], [44, 241.6], [306, 241.6]], note="estimate: one under each pod"
    ),
    engine=dict(
        body_color="#2a2b2d",
        face_color="#2a2b2d",
        top_color="#202123",
        legend_color="#e9ebec",
        legend_dim_color="#8f9294",
        top_roughness=0.38,
        top_metalness=0.6,
        body_roughness=0.7,
        edge_round_mm=0.4,
    ),
    note="The case floats 18 mm above the desk on four chamfered pods, two wide ones at the rear and two narrow ones in front. The top is one T-shaped sheet of black brushed metal; the two rear corners are the plastic of the case.",
)
P.materials = [
    dict(
        part="top plate",
        material="metal sheet, 1 mm (DDJT)",
        finish="brushed black, hairlines run left to right",
        color="#202123",
        src="FLAT+C_SLICER",
        note="#1f2326 straight from above, up to #3d4144 where the lamp shines on it",
    ),
    dict(
        part="case, both shells",
        material="plastic (DDJT)",
        finish="fine leather-like grain, matt black",
        color="#2a2b2d",
        src="FRONT+REAR",
    ),
    dict(
        part="white keys",
        material="translucent plastic or rubber (DDJT: rubber and plastic)",
        finish="matt white",
        color="#eef3f6",
        src="FLAT+HERO",
    ),
    dict(
        part="pads, CUE and PLAY",
        material="translucent rubber (DDJT: rubber and plastic)",
        finish="matt blue-grey when off",
        color="#a9b6be",
        src="OVER+C_PLAY",
    ),
    dict(part="knobs and caps", material="rubber-like plastic", finish="soft matt black", color="#25272a", src="C_KNOBS+FRONT"),
]
P.specs = dict(
    power="USB bus",
    weight_kg=1.8,
    strips="touch strip with 19 x 7 red lights each, two-finger touch (PROG)",
    channel_fader_mm=60,
    crossfader_mm=45,
    software="Serato ITCH; overlay and mapping for Traktor in the box",
    in_the_box="unit, plastic overlay for Traktor, USB cable, CD, guides (G7)",
    versions="launch run: FADER FX printed SELECT and ACTIVATE, built here. Later run (used unit): printed FX PARAM and FX SELECT, five more plate screws",
)
P.io = [
    dict(panel="rear", what="MASTER OUT, 6.35 mm jacks", count=2),
    dict(panel="rear", what="BOOTH OUT, RCA pair with switch MASTER/CUE", count=1),
    dict(panel="rear", what="AUX INPUT, RCA pair with gain", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="front", what="MIC INPUT 6.35 mm with gain", count=1),
    dict(panel="front", what="headphones 3.5 mm and 6.35 mm", count=2),
]


# ==== case =====================================================================================================================================
def octagon(x0, y0, x1, y1, c):
    q = [(x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c)]
    return [[round(x - 175, 3), round(y - 130.7, 3)] for x, y in q]


def pod(x0, x1, y0, y1, h=22.2, c=4.5, b=4.8):
    """chamfered pod: upright faces with 45 degree corners, lower edge cut away as well"""
    w, d = x1 - x0, y1 - y0
    return dict(
        xy=octagon(x0, y0, x1, y1, c),
        h=h,
        within=dict(inset=[[b, 0], [0, 4.9], [0, h]], w=w, d=d, r=0.3, at=[(x0 + x1) / 2 - 175, (y0 + y1) / 2 - 130.7, 0]),
    )


PR, PF = 39.5, 39.5
PODS = [(17.4, 128.07, 0, PR), (221.94, 332.6, 0, PR), (17.4, 69.8, 261.4 - PF, 261.4), (280.2, 332.6, 261.4 - PF, 261.4)]
P.part(
    "lower_case",
    "Lower case shell with four pods",
    "chassis",
    dict(w=W, d=D, h=h_(SEAM, "pods to the joint")),
    dims=dict(
        wall_h=h_(SEAM - WALLB, "upright part"),
        chamfer_run=h_(4.55, "cut-away lower edge, all round"),
        chamfer_rise=h_(4.6, "cut-away lower edge"),
        pod_h=h_(UNDER, "pods below the flat underside"),
        pod_face_top=h_(22.2, "the pods' outer faces lie in the wall and end there"),
        pod_corner_cut=r_(4.5, "upright corners cut at 45 degrees"),
        pod_edge_cut=r_(4.8, "lower edge cut away"),
        rear_pod_x=[r_(17.4, "outer side"), r_(128.07, "inner side")],
        front_pod_x=[w_(17.4, "outer side"), photo(69.8, "HERO+FRONTD", "inner side: drawn 70.6, HERO 69.1", 0.9)],
        rear_pod_depth=photo(39.5, "LOWREAR", "side face ends at 35 mm on both pods, then the corner cut", 2.5),
        front_pod_depth=est(39.5, "taken like the rear pods", 12),
    ),
    profile=dict(
        what="shell and pods; height 0 = lowest edge of the pods",
        c="drw",
        src="REARD+FRONTD",
        tol=0.3,
        solids=[dict(inset=[[4.55, UNDER], [0, WALLB], [0, SEAM]], w=350, d=261.4, r=1.4)]
        + [pod(a, b, c, d) for a, b, c, d in PODS],
    ),
    look=dict(type="chassis"),
    material="plastic",
    colour="#2a2b2d",
    finish="fine grain, matt",
    detail=[
        "The outer face of each pod lies in one plane with the front or rear wall and carries the sockets.",
        "A fine straight line marks the upper end of the pod face at 22.2 mm.",
        "Between the pods the flat underside is 18.1 mm above their lowest edge.",
    ],
    refs=[
        ("REARD", "outline, pods, chamfers"),
        ("FRONTD", "outline and narrow front pods"),
        ("REAR", "grain, joint and pods"),
        ("LOWREAR", "depth of the rear pods, underside, right end"),
        ("U_LEFT", "front left pod"),
        ("U_RIGHT", "front right pod"),
    ],
    build=[
        "Box 350 x 261.4 with the lower edge cut away all round.",
        "Four chamfered pods, flush with the front and rear wall.",
        "Openings for sockets in the pod faces.",
    ],
    unknown=["underside: screws, vents, label", "exact depth of the front pods", "inside"],
)
rr = lambda x0, y0, x1, y1: [[x0 - 175, y0 - 130.7], [x1 - 175, y0 - 130.7], [x1 - 175, y1 - 130.7], [x0 - 175, y1 - 130.7]]
LX, RX = 59.83, 290.19
SW, SD = 103.72, 20.44  # opening of the strip in true mm (drawn 103.28 x 20.35)
UPH = PLATE - 1.0 - SEAM  # top of the ledge that carries the metal plate
SLOTS = (
    [dict(box=[5, 72, 9], at=[(x - 175) * S, 180.9 - 130.7, UPH - 7.5], cut=True) for x in (146.98, 203.04)]
    + [dict(box=[58, 5, 9], at=[-0.45, 240.69 - 130.7, UPH - 7.5], cut=True)]
    + [dict(box=[SW - 0.4, SD - 0.4, 9], at=[(x - 175) * S, 34.6, UPH - 4.2], cut=True) for x in (LX, RX)]
)
P.part(
    "upper_case",
    "Upper case shell",
    "panel",
    dict(w=W, d=D, h=h_(PLATE - 1 - SEAM, "joint to the seat of the plate")),
    dims=dict(
        wall_h=h_(41.95 - SEAM, "visible wall between the joint and the dark gap"),
        gap_under_plate=h_(0.85, "dark gap between wall and metal plate, front and rear middle", 0.3),
        wall_lean=h_(0.3, "the wall leans in toward the top", 0.2),
        seat_inset=est(3, "the plate rests inside the edge", 1.5),
    ),
    profile=dict(
        what="rim with a ledge for the plate; height 0 = the joint",
        c="drw",
        src="FRONTD+REARD",
        tol=0.3,
        solids=[dict(inset=[[0, 0], [0.3, 41.95 - SEAM]], w=350, d=261.4, r=1.4), dict(xy=rr(4, 4, 346, 257.4), h=UPH)] + SLOTS,
    ),
    look=dict(type="chassis"),
    material="plastic",
    colour="#2a2b2d",
    finish="fine grain, matt",
    refs=[("FRONT", "rim, joint and dark gap under the plate"), ("REAR", "rim"), ("LOWREAR", "rear right corner and end")],
    build=[
        "Rim 6.45 mm high above the joint, slightly leaning in.",
        "Ledge for the metal plate, dark gap all round.",
        "Wells for keys, strips and faders.",
    ],
    unknown=["wall thickness", "depth of the wells"],
)
P.part(
    "corner_field",
    "Rear corner field of the case",
    "plate",
    dict(
        w=o_(116.6, "x 0.3 to 116.9; the right one is its mirror image"),
        d=o_(72.6, "y 0.3 to 72.9"),
        h=est(0.8, "visible step", 0.4),
        corner_r=1.2,
    ),
    dims=dict(
        below_metal_plate=photo(0.2, "FLAT+HERO+ANGLE+OVER+PRESS34", "five cameras solved together: 0.20 and 0.25", 0.1),
        shift_of_print=photo(0.2, "FLAT+OVER", "its print stands up to 0.3 mm off the print of the plate", 0.1),
    ),
    look=dict(type="plate"),
    material="plastic, one piece with the upper case",
    colour="#2a2b2d",
    finish="fine grain, matt",
    detail=[
        "This is the top of the upper case itself, not a loose piece; it is listed on its own because it has its own height, grain and print."
    ],
    refs=[("TOP", "edges"), ("OVER", "grain and edge of the metal plate"), ("LOWREAR", "grained corner and step to the plate")],
    build=["Field 0.2 mm lower than the metal plate, fine dark joint between them."],
    unknown=[],
)
PL = dict(
    outline=[
        [0.25, 73.05],
        [117.05, 73.05],
        [117.05, 0.5],
        [232.95, 0.5],
        [232.95, 73.05],
        [349.75, 73.05],
        [349.75, 261.1],
        [0.25, 261.1],
    ]
)
P.part(
    "metal_plate",
    "Metal top plate, field of the decks",
    "plate",
    dict(
        w=qf(349.5, "edges on two straight photos: 348.0 drawing mm", 0.3),
        d=qf(188.05, "y 73.05 to 261.1", 0.3),
        h=tp(1.0, "DDJT", "single sheet of 1 mm", 0.1),
        corner_r=1.2,
    ),
    dims=dict(
        sheet_outline=PL["outline"],
        sheet_w=qf(349.5, "edges on two straight photos", 0.3),
        sheet_d=qf(260.6, "the whole T-shaped sheet; edges on OVER", 0.5),
        crown=est(
            0.5,
            "on HERO, ANGLE and PRESS34 the lines at the rear and front edge lie about 0.5 mm lower than the middle, on two different units: the top seems slightly arched from rear to front; built flat",
            0.4,
        ),
        overhang_ends=photo(0.4, "OVER+LOWREAR", "stands out over the corner fields at both ends", 0.2),
    ),
    look=dict(type="plate"),
    material="metal, black, brushed",
    colour="#202123",
    finish="brushed, hairlines left to right, half gloss",
    detail=[
        "One T-shaped sheet together with metal_plate_mixer: there is NO joint at y 73.05 between x 117.05 and 232.95. dims.sheet_outline is the true outline.",
        "Its edge is visible all round as a 1 mm lip above a dark gap.",
    ],
    refs=[
        ("TOP", "outline and openings"),
        ("FLAT", "print and openings of a real unit"),
        ("C_SLICER", "brushed grain and front edge"),
        ("FRONT", "edge and gap"),
    ],
    build=[
        "Cut the T outline (dims.sheet_outline) out of 1 mm sheet and all openings of assembly.json.",
        "Brushed texture along x.",
        "White print.",
    ],
    unknown=["which metal"],
)
P.part(
    "metal_plate_mixer",
    "Metal top plate, stem of the T behind the mixer",
    "plate",
    dict(
        w=o_(115.9, "x 117.05 to 232.95"), d=o_(72.55, "y 0.5 to 73.05"), h=tp(1.0, "DDJT", "the same sheet", 0.1), corner_r=0.6
    ),
    look=dict(type="plate"),
    material="metal, black, brushed",
    colour="#202123",
    finish="as metal_plate",
    detail=["The same sheet as metal_plate; join both."],
    refs=[("TOP", "outline"), ("OVER", "edges beside the corner fields"), ("REAR", "edge at the rear with dark gaps under it")],
    build=["Join with metal_plate to one sheet."],
    unknown=[],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=est(10, "usual size", 3), h=FOOT),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#121212",
    finish="matt",
    refs=[
        ("LOWREAR", "pods from low behind; the feet themselves are not seen"),
        ("U_LEFT", "front pod stands a little above the desk"),
    ],
    build=["Flat round pad under each pod."],
    unknown=["number, size and place: no picture of the underside was found"],
)

# ==== knobs ======================================================================================================================================
CREST = 17.8
KNOB = [
    [7.65, -0.6],
    [7.65, 0.3],
    [7.3, 1.0],
    [6.2, 2.25],
    [6.0, 2.3],
    [5.15, 16.7],
    [5.0, 17.15],
    [4.4, 17.35],
    [2.5, 17.65],
    [0, CREST],
]
KZ = lambda P_: [[a, round(b - P_[0][1], 3)] for a, b in P_]  # heights from the lowest edge up
SK = [[7.65, 0], [7.65, 0.3], [7.3, 1.0], [6.2, 2.25], [0, 2.3]]
BODY = [[6.0, 0], [5.15, 14.4], [5.0, 14.85], [4.4, 15.05], [2.5, 15.35], [0, CREST - 2.3]]
rib = dict(pts=None)
POINT = [
    dict(
        side=[
            [-5.75, 2.3],
            [-5.0, 17.0],
            [-4.3, 17.5],
            [-2.4, 17.78],
            [0, 17.95],
            [0.6, 17.95],
            [0.6, 16.5],
            [-4.2, 16.5],
            [-5.2, 2.3],
        ],
        w=1.35,
        colour="#f2f4f5",
    )
]
KREFS = [
    ("REARD", "side outline"),
    ("REAR", "white skirt, body and line close up"),
    ("OVER", "plan"),
    ("C_KNOBS", "finish"),
    ("C_REAR", "profiles from behind"),
]
KD = dict(
    opening_dia=d_(15.96, "dark ring round the skirt"),
    skirt_h=h_(2.25, "white skirt", 0.2, "REARD+REAR"),
    body_dia_bottom=h_(12.0, "body above the skirt", 0.2, "REAR"),
    body_dia_top=h_(10.3, "below the top edge", 0.2, "REAR"),
    top_crown=h_(0.5, "slightly domed top", 0.3, "FRONT"),
    side_corner_h=h_(17.3, "edge of the top", 0.4),
)
P.part(
    "pot_knob",
    "Rotary knob with white skirt and white line",
    "knob",
    dict(dia=f_(15.3, "white skirt", 0.15), h=h_(CREST, "crest; drawn 17.25, photo 17.7 to 18.5", 0.5)),
    dims=dict(KD, line_w=f_(1.35, "white line", 0.1), line_len=f_(5.7, "on the top, from the middle to the edge", 0.2)),
    look=dict(type="knob", style="pointer smooth", cap_color="#25272a", body_color="#232528", skirt_color="#eef0f1"),
    profile=dict(
        kind="revolve",
        rz=[[r, z] for r, z in KNOB[1:]] if 0 else [[7.65, 0]] + KNOB[2:],
        base="top face",
        c="drw",
        src="REARD+REAR",
        tol=0.3,
        solids=[dict(rz=SK, colour="#eef0f1"), dict(rz=BODY, at=[0, 0, 2.3], colour="#25272a")] + POINT,
    ),
    material="plastic with a rubber-like coat",
    colour="#25272a",
    finish="soft matt black, white skirt, white line",
    maker_part=None,
    detail=[
        "White conical skirt 15.3 mm wide at the plate; it stands in a round opening of 16.0 mm.",
        "The white line starts at the middle of the top, bends over the edge and runs down to the skirt.",
        "No ribs.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(270, "usual pot; no end marks are printed", 30)),
    mount="push fit on a shaft (est)",
    refs=KREFS,
    build=["Revolve skirt and body.", "White line as a flat strip 1.35 mm wide."],
    unknown=["shaft bore"],
)


def groove(n, r0, r1, h0, h1, w=0.7, deep=0.35):
    """n fine upright grooves in a body that is r0 wide at height h0 and r1 at h1"""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        r = (r0 + r1) / 2
        out.append(
            dict(
                cyl=[w, h1 - h0 + 2],
                at=[round(math.sin(a) * r0, 3), round(-math.cos(a) * r0, 3), h0],
                axis=[-math.sin(a) * (r0 - r1), -math.cos(a) * -(r0 - r1), h1 - h0],
                cut=True,
            )
        )
    return out


P.part(
    "small_encoder",
    "Endless encoder with white skirt",
    "encoder",
    dict(dia=f_(15.3, "white skirt", 0.15), h=h_(CREST, "crest; photo about 0.3 higher than the line knobs", 0.5)),
    dims=dict(
        KD,
        groove_count=d_(7, "drawn notches", 0),
        groove_w=d_(0.7, "drawn notch", 0.2),
        groove_deep=est(0.35, "fine line on the photos", 0.2),
    ),
    look=dict(type="encoder", style="encoder_small", cap_color="#25272a", skirt_color="#eef0f1"),
    profile=dict(
        kind="revolve",
        rz=[[7.65, 0]] + KNOB[2:],
        base="top face",
        c="drw",
        src="REARD+REAR",
        tol=0.3,
        solids=[dict(rz=BODY, at=[0, 0, 2.3], colour="#25272a")] + groove(7, 6.0, 5.1, 3.4, 17) + [dict(rz=SK, colour="#eef0f1")],
    ),
    material="plastic with a rubber-like coat",
    colour="#25272a",
    finish="soft matt black, white skirt, no line",
    detail=[
        "The same outline as the line knob, but 7 fine upright grooves and no line.",
        "The grooves end about 1 mm above the skirt.",
        "All four can be pushed.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual", 0.4)),
    refs=[("TOP", "plan with 7 notches"), ("FRONT", "grooves"), ("C_REAR", "grooves close up"), ("C_FX", "fader FX encoders")],
    build=["Revolve skirt and body.", "Cut 7 grooves every 51.4 degrees."],
    unknown=["detents"],
)
BIG = [[9.1, 0], [9.0, 1.0], [8.6, 10.2], [8.45, 10.7], [7.9, 10.95], [4.5, 11.55], [0, 11.8]]
P.part(
    "large_encoder",
    "Large endless encoder (PITCH, SCROLL)",
    "encoder",
    dict(dia=d_(18.08, "body", 0.2), h=h_(11.8, "crest; drawn 12.0, photo 11.8; edge 10.8", 0.4)),
    dims=dict(
        opening_dia=d_(20.15, "round opening"),
        top_dia=f_(17.2, "upper edge", 0.3),
        side_h=h_(10.8, "to the upper edge", 0.3, "FRONT+REAR"),
        groove_count=d_(9, "drawn notches", 0),
        groove_w=d_(0.8, "drawn notch", 0.2),
    ),
    look=dict(type="encoder", style="large", cap_color="#25272a"),
    profile=dict(
        kind="revolve",
        rz=BIG,
        base="top face",
        c="drw",
        src="FRONTD+FRONT",
        tol=0.3,
        solids=[dict(rz=BIG)] + groove(9, 9.05, 8.55, 0.8, 10.6, 0.8),
    ),
    material="plastic with a rubber-like coat",
    colour="#25272a",
    finish="soft matt black, flat domed top",
    detail=["9 fine grooves every 40 degrees; no line.", "Stands in a dark round opening 1 mm wider all round."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual", 0.4)),
    refs=[("TOP", "plan with 9 notches"), ("FRONT", "side view over the pads"), ("REAR", "side view"), ("C_PITCH", "close up")],
    build=["Revolve.", "Cut 9 grooves."],
    unknown=["detents"],
)
P.part(
    "round_button",
    "Small round button (BACK, FWD)",
    "button",
    dict(dia=f_(5.0, "button", 0.3), h=h_(1.5, "above the field", 0.3, "REAR")),
    dims=dict(opening_dia=d_(5.6, "outer drawn circle")),
    look=dict(type="button", style="rubber", cap_color="#1f2022"),
    profile=dict(rz=[[2.5, 0], [2.5, 1.0], [2.2, 1.4], [0, 1.5]], c="photo", src="REAR+OVER", tol=0.3),
    material="rubber",
    colour="#1f2022",
    finish="matt, no light",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual", 0.3)),
    refs=[("TOP", "plan"), ("REAR", "seen above the corner field"), ("C_TRANS", "both buttons")],
    build=["Low round button, domed."],
    unknown=[],
)


# ==== keys =========================================================================================================================================
def key(
    id,
    name,
    w,
    d,
    top_w,
    top_d,
    h,
    ow,
    od,
    r,
    colour,
    light,
    where,
    style,
    refs,
    kind="button",
    type_="button",
    detail=(),
    ref_h="",
    tol_h=0.3,
    or_=0.5,
    **kw,
):
    a, b = (float(w) - float(top_w)) / 2, (float(d) - float(top_d)) / 2
    e = round((a + b) / 2, 3)
    hh = float(h)
    P.part(
        id,
        name,
        kind,
        dict(w=w, d=d, h=h, corner_r=r),
        dims=dict(
            opening_w=ow,
            opening_d=od,
            opening_corner_r=est(or_, "small radius on the photos", 0.3),
            top_w=top_w,
            top_d=top_d,
            gap=f_(round((float(ow) - float(w)) / 2, 2), "dark gap round the key"),
            draft_mm=e,
            skirt_below_plate=est(1.5, "the leaning sides go on below the plate", 1.0),
        ),
        look=dict(
            dict(type=type_, style=style, light=light, cap_color=colour, photo_color=colour), hole=dict(w=plain(ow), d=plain(od))
        ),
        profile=dict(
            inset=[
                [0, 0],
                [round(e * 0.75, 3), round(hh - 0.3, 3)],
                [round(e, 3), round(hh - 0.08, 3)],
                [round(e + 0.25, 3), hh],
            ],
            w=float(w),
            d=float(d),
            r=float(r),
            base="top face",
            c="photo",
            src="FLAT+OVER+HERO",
            tol=0.3,
        ),
        material="translucent rubber or plastic",
        colour=colour,
        finish="matt",
        detail=list(detail),
        light=dict(colour=light, where=where),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual", 0.3)),
        refs=refs,
        build=["Rounded block with leaning sides and a soft upper edge.", "Opening in the plate, dark gap all round."],
        unknown=["depth below the plate"],
        **kw,
    )


KH = photo(1.0, "FLAT+ANGLE+HERO+OVER", "top laid over in pairs of solved photos: 0.8 to 1.2", 0.35)
WL = "the whole key glows, brightest in the middle; off = white"
KR = [
    ("TOP", "places"),
    ("FLAT", "keys lit and unlit"),
    ("C_PITCH", "leaning sides close up"),
    ("C_PLAY", "lit and unlit keys close up"),
]
key(
    "white_key",
    "White key, 38 places (red light)",
    f_(15.05, "widest visible outline, mean of 38 keys", 0.2),
    f_(8.5, "widest visible outline, mean of 38 keys", 0.2),
    f_(14.5, "flat top", 0.3),
    f_(7.95, "flat top", 0.3),
    KH,
    f_(17.2, "opening, mean of 26 keys", 0.15),
    f_(10.9, "opening", 0.15),
    0.7,
    "#eef3f6",
    "#ff2a4d",
    WL,
    "lit_full",
    KR,
    detail=[
        "Off, the key is plain white.",
        "Print is on the plate below the key, never on the key.",
        "In the plastic corner fields the edge of the opening has a small step, 17.8 mm wide outside.",
    ],
)
P.part(
    "mode_key",
    "White key, performance mode (red, amber or green light)",
    "button",
    P.parts["white_key"]["size"],
    dims=P.parts["white_key"]["dims"],
    look=dict(P.parts["white_key"]["look"], light="#ff9d2e"),
    profile=P.parts["white_key"]["profile"],
    material="translucent rubber or plastic",
    colour="#eef3f6",
    finish="matt",
    light=dict(
        colour="#ff9d2e",
        where=WL + "; HOT CUES amber on FLAT and OVER, AUTO LOOP green and SLICER red on the DJ TechTools photos",
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual", 0.3)),
    refs=[("FLAT", "HOT CUES lit amber"), ("C_SWIPE", "AUTO LOOP lit green"), ("C_SLICER", "SLICER lit red")],
    build=["The same piece as white_key."],
    same_as="white_key",
)
PH = photo(
    1.6,
    "FLAT+ANGLE+HERO+FRONT+FRONTD",
    "figures and rear edges on solved photos of the Serato unit 1.2 to 1.8; straight front photo 1.8 to 2.2; drawn 2.0",
    0.4,
)
PW, PD_, PTW, PTD, POW, POD = (
    f_(19.0, "widest visible outline, mean of 16 pads", 0.2),
    f_(17.5, "widest visible outline", 0.2),
    f_(18.4, "flat top", 0.3),
    f_(16.9, "flat top", 0.3),
    f_(20.5, "opening, mean of 16 pads", 0.15),
    f_(19.15, "opening", 0.15),
)
key(
    "pad",
    "Performance pad",
    PW,
    PD_,
    PTW,
    PTD,
    PH,
    POW,
    POD,
    0.9,
    "#a9b6be",
    "#ffb52e",
    "the whole pad glows; amber, green or red by mode; off = blue-grey",
    "pad_rgb",
    [
        ("TOP", "places and figures"),
        ("C_SLICER", "all pads of deck A, one lit"),
        ("FLAT", "lit amber"),
        ("HERO", "pads green"),
        ("FRONT", "height"),
    ],
    kind="pad",
    type_="performance_pad",
    detail=[
        "Black figure 1 to 8 in the rear left corner, 2.3 mm high.",
        "Colour off: #a9b6be on the launch unit, greyer (#a3adad) on the used one.",
    ],
)
CH = photo(1.3, "FLAT+ANGLE+HERO", "word CUE, play sign and rear edges on solved photos: 1.0 to 1.8", 0.4)
key(
    "cue_key",
    "CUE key",
    f_(19.2, "widest visible outline", 0.2),
    f_(17.8, "widest visible outline", 0.2),
    f_(18.6, "flat top", 0.3),
    f_(17.2, "flat top", 0.3),
    CH,
    POW,
    POD,
    0.9,
    "#a9b6be",
    "#ff9a4a",
    "the whole key glows amber; off = blue-grey",
    "lit_full",
    [("TOP", "place and word"), ("C_PLAY", "unlit, close up"), ("C_SWIPE", "lit amber")],
    detail=["Black word CUE, letters 5 mm high."],
)
key(
    "play_key",
    "PLAY/PAUSE key",
    f_(19.2, "widest visible outline", 0.2),
    f_(17.8, "widest visible outline", 0.2),
    f_(18.6, "flat top", 0.3),
    f_(17.2, "flat top", 0.3),
    CH,
    POW,
    POD,
    0.9,
    "#a9b6be",
    "#6ee23a",
    "the whole key glows green; off = blue-grey",
    "lit_full",
    [("TOP", "place and sign"), ("C_PLAY", "lit green, close up"), ("C_PITCH", "lit green")],
    detail=["Black sign: two bars and a triangle, 4.6 mm high."],
)

# ==== touch strip and level lights ===================================================================================================================
FL = -1.2
TRAY = [
    dict(box=[SW - 0.3, SD - 0.3, 2.9], r=0.6),
    dict(inset=[[0, 1.4], [2.05, 1.4], [0, 3.6]], w=SW - 0.3 - 2.4, d=SD - 0.3 - 2.2, r=0.4, cut=True),
]


def tray():
    """clear tray: rim, four leaning walls, flat floor. Heights from its lowest point, 2.9 mm below the plate"""
    x0, y0, w = (SW - 0.3) / 2, (SD - 0.3) / 2, 1.25
    rim = [[-x0, -y0], [x0, -y0], [x0, y0], [-x0, y0]]
    a, b, c, e = x0 - w, y0 - w, x0 - 3.4, y0 - 2.9
    return [
        dict(inset=[[0, 0], [0, 2.9]], w=2 * x0, d=2 * y0, r=0.6),
        dict(inset=[[2.0, 1.7], [0, 2.9], [0, 4]], w=2 * a, d=2 * b, r=0.4, cut=True),
    ]


P.part(
    "strip_lens",
    "Touch strip: clear sunk tray",
    "lens",
    dict(
        w=o_(SW - 0.3, "let into the opening", 0.2),
        d=o_(SD - 0.3, "let into the opening", 0.2),
        h=est(2.9, "floor plate of the tray 1.7 mm thick", 1.0),
    ),
    dims=dict(
        opening_w=o_(SW, "drawn opening"),
        opening_d=o_(SD, "drawn opening"),
        rim_w=f_(1.25, "flat rim, level with the plate", 0.2),
        floor_below_plate=photo(1.2, "HERO+ANGLE+FLAT", "rear edge of the floor on solved photos", 0.4),
        floor_w=f_(96.7, "flat floor x 11.5 to 108.2", 0.4),
        floor_d=f_(14.4, "flat floor y 157.9 to 172.3", 0.4),
        wall_run_ends=f_(2.0, "leaning end walls", 0.3),
        wall_run_long=f_(1.7, "leaning long walls", 0.3),
    ),
    look=dict(type="touch_strip", style="gloss window", light="#ff2438"),
    profile=dict(
        what="clear tray with a rim, leaning walls and a flat floor; height 0 = its underside",
        c="photo",
        src="FLAT+OVER+HERO",
        tol=0.4,
        solids=[dict(q, alpha=0.35) if not q.get("cut") else q for q in tray()],
    ),
    material="clear plastic",
    colour="#8d9197",
    finish="gloss; the bevelled walls mirror the light bars",
    light=dict(colour="#ff2438", where="19 x 7 red bars behind the floor"),
    detail=[
        "The finger moves on the flat floor, 1.2 mm below the plate.",
        "The leaning long wall shows a zebra pattern: it mirrors the gaps between the light bars.",
    ],
    refs=[
        ("TOP", "opening"),
        ("C_PITCH", "corner with bevelled walls"),
        ("C_STRIP", "close up"),
        ("C_PLAY", "edge close up"),
        ("FLAT", "whole strip straight on"),
    ],
    build=[
        "Rounded block in the opening, level with the plate.",
        "Sink a flat floor with leaning walls.",
        "Clear material; dark board with light bars below.",
    ],
    unknown=["thickness of the floor"],
)
LEDP, LEDQ = 4.66, 1.868  # true mm
bars = [dict(box=[SW - 2, SD - 2, 0.5], colour="#33363a")] + [
    dict(box=[2.57, 1.04, 0.12], at=[round((i - 9) * LEDP, 3), round((j - 3) * LEDQ, 3), 0.5], colour="#b9bdc4")
    for i in range(19)
    for j in range(7)
]
P.part(
    "strip_lights",
    "Light board of the touch strip",
    "led",
    dict(w=est(SW - 2, "fills the tray", 2), d=est(SD - 2, "fills the tray", 2), h=est(0.62, "board and bars", 0.4)),
    dims=dict(
        columns=f_(19, "counted", 0),
        rows=f_(7, "counted", 0),
        pitch_x=qf(LEDP, "first bar x 17.0, last 100.9; the drawing has 5.14", 0.03),
        pitch_y=qf(LEDQ, "seven rows", 0.03),
        bar_w=d_(2.57, "drawn bar"),
        bar_d=d_(1.04, "drawn bar"),
        below_plate=photo(1.9, "HERO+ANGLE+PRESS34", "looks 0.7 to 2.2 mm deep through the clear floor", 0.8),
    ),
    look=dict(type="led"),
    profile=dict(what="dark board with 133 light bars", c="photo", src="FLAT+OVER", tol=0.3, solids=bars),
    material="board with diffusers (est)",
    colour="#33363a",
    finish="matt; bars light grey when off",
    light=dict(colour="#ff2438", where="each bar on its own"),
    refs=[("FLAT", "bars lit and unlit"), ("OVER", "bars lit and unlit"), ("C_SWIPE", "two columns lit")],
    build=["Dark plate with 19 x 7 bars."],
    unknown=["what the lights look like without the lens"],
)
P.part(
    "level_window",
    "Level light",
    "led",
    dict(w=d_(2.95, "window", 0.2), d=d_(1.4, "window", 0.2), h=est(0.6, "light bar behind the plate", 0.4)),
    dims=dict(
        opening_w=d_(2.95, "window", 0.2),
        opening_d=d_(1.4, "window", 0.2),
        opening_corner_r=est(0.15, "sharp corners", 0.1),
        below_plate=photo(0.2, "FLAT+ANGLE", "solved photos", 0.2),
    ),
    look=dict(type="led"),
    profile=dict(inset=[[0, 0], [0, 0.6]], w=2.9, d=1.35, r=0.1, c="drw", src="TOP", tol=0.2),
    material="clear or red plastic (est)",
    colour="#7a2a2c",
    finish="dark red-brown when off",
    light=dict(colour="#ff2438", where="whole window"),
    refs=[("TOP", "two columns of 15"), ("C_MIX", "lit, close up"), ("FLAT", "lit")],
    build=["Small window in the plate, light bar just below the surface."],
    unknown=[],
)

# ==== faders =============================================================================================================================================
CAPH, CAPB = 15.4, 0.6
cw, cd, tw, td = 18.9, 8.5, 17.2, 6.9


def capsolid():
    h = CAPH - CAPB
    oc = lambda w, d, c: [
        [-w / 2 + c, -d / 2],
        [w / 2 - c, -d / 2],
        [w / 2, -d / 2 + c],
        [w / 2, d / 2 - c],
        [w / 2 - c, d / 2],
        [-w / 2 + c, d / 2],
        [-w / 2, d / 2 - c],
        [-w / 2, -d / 2 + c],
    ]
    return [
        dict(xy=oc(cw, cd, 1.3), at=[0, 0, CAPB], h=h, within=dict(inset=[[0, 0], [0.8, h - 0.25], [1.0, h]], w=cw, d=cd, r=0.3)),
        dict(
            pts=[
                [-cw / 2 - 0.06, 0.3],
                [cw / 2 + 0.06, 0.3],
                [tw / 2 + 0.06, h - 0.3],
                [tw / 2 - 0.3, h + 0.05],
                [-tw / 2 + 0.3, h + 0.05],
                [-tw / 2 - 0.06, h - 0.3],
            ],
            d=1.9,
            at=[0, 0, CAPB],
            colour="#f0f2f3",
        ),
    ]


CAP = dict(
    w=f_(cw, "foot", 0.2),
    d=f_(cd, "foot", 0.2),
    h=photo(CAPH, "ANGLE+HERO+FRONT", "white line on solved photos 15.6 to 16.2, straight front photo 15.0 to 15.4", 0.5),
    color="#1d1f22",
    finish="satin",
    shape="flat",
    line=True,
    line_color="#f0f2f3",
)


def cap(id, name, type_, travel, src, **kw):
    P.part(
        id,
        name,
        "fader_cap",
        dict(cap=CAP),
        look=dict(type=type_),
        dims=dict(
            foot_above_plate=photo(CAPB, "FRONT", "gap under the cap", 0.2),
            top_w=f_(tw, "upper edge", 0.3),
            top_d=photo(td, "FRONT", "upper edge", 0.2),
            corner_cut=f_(1.3, "cut corners, drawn and seen from above", 0.3),
            line_w=photo(1.9, "FRONT", "white line", 0.2),
        ),
        profile=dict(
            what="wedge with cut corners and a white line over the top and both ends; heights from the panel; the foot of the cap hangs 0.6 mm above it",
            c="photo",
            src="FRONT+OVER",
            tol=0.3,
            solids=capsolid(),
        ),
        material="plastic with a rubber-like coat",
        colour="#1d1f22",
        finish="satin black, white line",
        motion=dict(kind="slide", travel_mm=tp(travel, "AMAZONA", "published in the test; the printed scale is as long", 0.5)),
        refs=src,
        build=["Wedge 18.9 x 8.5 mm at the foot, 17.2 x 6.9 mm at the top, corners cut.", "White line 1.9 mm wide."],
        unknown=["fader make"],
        **kw,
    )


CR = [("TOP", "plan"), ("FRONT", "both side views"), ("C_MIX", "close up"), ("PRESS34", "at an angle")]
cap("channel_cap", "Channel fader cap", "channel_fader", 60, CR)
cap("cross_cap", "Crossfader cap", "crossfader", 45, CR, same_as="channel_cap", detail=["The same cap, turned by 90 degrees."])
P.part(
    "fader_lever",
    "Fader lever",
    "other",
    dict(w=est(1.2, "thin lever", 0.5), d=est(4.0, "seen under the caps", 1.5), h=est(7.0, "from the slot up into the cap", 2)),
    look=dict(type="lever"),
    profile=dict(what="flat pin", c="est", src="C_MIX", tol=1, solids=[dict(box=[1.2, 4.0, 7.0])]),
    material="steel (est)",
    colour="#b7b9bb",
    finish="bare metal",
    refs=[("LOWREAR", "light pin under the right cap"), ("C_MIX", "pin in the slot")],
    build=["Flat pin in the slot."],
    unknown=["true size"],
)
P.part(
    "plate_screw",
    "Countersunk screw of the faders and the plate",
    "screw",
    dict(dia=d_(6.58, "head", 0.1), h=est(1.0, "level with the plate", 0.3)),
    dims=dict(opening_dia=d_(6.7, "countersink"), cross_w=d_(3.2, "cross recess", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        what="flat head with a cross recess",
        c="drw",
        src="TOP",
        tol=0.2,
        solids=[
            dict(rz=[[3.0, 0], [3.29, 0.5], [3.29, 0.85], [3.1, 1.0], [0, 1.0]]),
            dict(box=[3.2, 0.8, 1], at=[0, 0, 0.3], turn=20, cut=True),
            dict(box=[0.8, 3.2, 1], at=[0, 0, 0.3], turn=20, cut=True),
        ],
    ),
    material="steel, black",
    colour="#26272a",
    finish="black, half gloss",
    refs=[("TOP", "six heads"), ("C_MIX", "close up"), ("OVER", "cross recess")],
    build=["Flat head level with the plate, cross recess."],
    unknown=["thread"],
)

# ==== sockets =================================================================================================================================================
P.part(
    "jack_635",
    "6.35 mm jack",
    "socket",
    dict(dia=r_(11.0, "outer ring", 0.2), protrude=d_(1.5, "stands out of the wall", 0.2)),
    dims=dict(ring_dia=photo(9.5, "C_OUT+C_REAR", "bright ring", 0.4), hole_dia=est(6.5, "standard 6.35 mm plug", 0.2)),
    look=dict(type="socket", style="jack_6_35"),
    profile=dict(
        what="black collar and bright ring",
        c="drw",
        src="REARD+C_OUT",
        tol=0.3,
        solids=[
            dict(rz=[[3.25, 0], [5.5, 0], [5.5, 0.5], [4.75, 0.7], [3.25, 0.7], [3.25, 0]], colour="#141416"),
            dict(rz=[[3.25, 0.7], [4.75, 0.7], [4.6, 1.3], [4.2, 1.5], [3.25, 1.5], [3.25, 0.7]], colour="#c9cbcd", metal=True),
            dict(cyl=[6.5, 0.1], colour="#050505"),
        ],
    ),
    material="metal ring in a black plastic body",
    colour="#c9cbcd",
    finish="bright nickel",
    standard="jack-6.35-panel",
    refs=[("REARD", "two circles"), ("C_OUT", "close up"), ("U_REAR", "used unit"), ("U_LEFT", "mic jack in front")],
    build=["Black collar 11 mm, bright ring 9.5 mm, dark hole."],
    unknown=[],
)
P.part(
    "jack_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=w_(6.3, "outer ring; drawn 6.6, FRONT 6.2", 0.3), protrude=est(0.8, "small ring", 0.4)),
    dims=dict(hole_dia=est(3.6, "standard 3.5 mm plug", 0.1)),
    look=dict(type="socket", style="jack_3_5"),
    profile=dict(
        what="bright ring",
        c="drw",
        src="FRONTD",
        tol=0.3,
        solids=[
            dict(rz=[[1.8, 0], [3.15, 0], [3.1, 0.6], [2.9, 0.8], [1.8, 0.8], [1.8, 0]], colour="#c9cbcd", metal=True),
            dict(cyl=[3.6, 0.1], colour="#050505"),
        ],
    ),
    material="metal ring",
    colour="#c9cbcd",
    finish="bright nickel",
    standard="jack-3.5-panel",
    refs=[("FRONTD", "circles"), ("U_RIGHT", "close view on a used unit")],
    build=["Bright ring, dark hole."],
    unknown=[],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=r_(10.5, "black collar", 0.2), protrude=d_(6.4, "stands out of the rear wall", 0.2)),
    dims=dict(
        barrel_dia=photo(8.4, "C_REAR", "metal barrel", 0.3),
        insert_dia=photo(6.6, "C_REAR", "coloured ring", 0.4),
        pin_hole_dia=photo(3.0, "C_REAR", "hole in the middle", 0.4),
        pitch=r_(13.93, "the two sockets of a pair"),
    ),
    look=dict(type="socket", style="rca_white"),
    profile=dict(
        what="collar, barrel and coloured insert",
        c="drw",
        src="TOP+REARD+C_REAR",
        tol=0.3,
        solids=[
            dict(rz=[[0, 0], [5.25, 0], [5.25, 1.4], [4.3, 1.6], [0, 1.6]], colour="#141416"),
            dict(rz=[[3.3, 1.5], [4.2, 1.5], [4.2, 6.1], [4.0, 6.4], [3.3, 6.4], [3.3, 1.5]], colour="#d3d5d6", metal=True),
            dict(rz=[[1.5, 1.5], [3.3, 1.5], [3.3, 5.7], [1.5, 5.7], [1.5, 1.5]]),
        ],
    ),
    material="nickel barrel, plastic insert",
    colour="#eceded",
    finish="bright nickel",
    standard="rca-panel-jack",
    refs=[
        ("REARD", "circles"),
        ("C_REAR", "red and white, close up"),
        ("SREAR", "straight on"),
        ("TOP", "stands out behind the case"),
    ],
    detail=["Red insert = right, white insert = left."],
    build=["Black collar, metal barrel, coloured insert with a dark hole."],
    unknown=[],
)
P.part(
    "rca_screw",
    "Screw between the RCA sockets",
    "screw",
    dict(dia=photo(5.1, "C_REAR+REARD", "head", 0.3), h=est(1.8, "pan head", 0.5)),
    look=dict(type="screw"),
    profile=dict(
        what="pan head with a cross recess",
        c="photo",
        src="C_REAR",
        tol=0.4,
        solids=[
            dict(rz=[[2.55, 0], [2.55, 0.8], [2.0, 1.5], [0, 1.8]]),
            dict(box=[2.6, 0.7, 1.5], at=[0, 0, 0.9], cut=True),
            dict(box=[0.7, 2.6, 1.5], at=[0, 0, 0.9], cut=True),
        ],
    ),
    material="steel, black",
    colour="#17181a",
    finish="black, half gloss",
    refs=[("REARD", "both screws"), ("C_REAR", "close up"), ("LOWREAR", "at an angle")],
    build=["Pan head, cross recess."],
    unknown=["thread"],
)
P.part(
    "slide_switch",
    "Small slide switch",
    "switch",
    dict(
        w=r_(9.6, "opening", 0.15),
        hgt=r_(5.0, "opening; photo 4.4 to 5.0", 0.4),
        protrude=photo(1.2, "LOWREAR+C_REAR", "slider stands out a little", 0.6),
    ),
    dims=dict(
        slider_w=photo(5.2, "C_REAR", "ribbed slider", 0.4),
        slider_h=photo(4.4, "C_REAR", "ribbed slider", 0.4),
        travel=est(4.0, "opening less slider", 0.6),
    ),
    look=dict(type="switch", style="slide", shape="slide", position=0),
    profile=dict(
        what="sunk black window with a ribbed slider",
        c="photo",
        src="C_REAR",
        tol=0.4,
        solids=[dict(box=[9.6, 4.8, 0.1], colour="#060606"), dict(box=[5.2, 4.4, 1.2], at=[2.1, 0, 0], colour="#1b1c1e")]
        + [dict(box=[0.35, 5, 1], at=[round(0.1 + i * 0.95, 2), 0, 0.8], cut=True) for i in range(5)],
    ),
    material="plastic",
    colour="#1b1c1e",
    finish="black, ribbed",
    motion=dict(kind="slide", travel_mm=est(4.0, "two places", 0.6)),
    refs=[("REARD", "both switches"), ("C_REAR", "monitoring switch"), ("C_OUT", "booth switch")],
    build=["Dark window, ribbed slider at one end."],
    unknown=[],
)
P.part(
    "gain_knob",
    "Small push-on gain knob",
    "knob",
    dict(dia=r_(7.0, "knob", 0.3), protrude=d_(8.6, "aux gain 8.9 to 9.4, mic gain 8.1 to 8.2", 0.6)),
    look=dict(type="knob", style="smooth no_pointer", cap_color="#17181a", body_color="#17181a"),
    dims=dict(flat_deep=est(0.4, "small flat or step on the front", 0.3)),
    profile=dict(rz=[[3.5, 0], [3.4, 8.1], [3.1, 8.5], [0, 8.6]], c="drw", src="TOP+REARD+C_REAR", tol=0.4),
    material="plastic",
    colour="#17181a",
    finish="matt black",
    motion=dict(kind="rotate", axis="y", range_deg=est(270, "usual pot", 30)),
    refs=[("TOP", "stands out in front and behind"), ("C_REAR", "aux gain close up"), ("U_LEFT", "mic gain")],
    build=["Plain short cylinder."],
    unknown=["mark on the knob"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=r_(12.1, "metal frame", 0.2), hgt=r_(10.9, "metal frame", 0.2)),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    profile=dict(
        what="metal frame with a white tongue",
        c="drw",
        src="REARD+C_REAR",
        tol=0.3,
        solids=[
            dict(box=[12.1, 10.9, 0.3], colour="#c9c5bd", metal=True),
            dict(
                xy=[[-4.2, 4.0], [4.2, 4.0], [4.2, -2.2], [2.6, -3.9], [-2.6, -3.9], [-4.2, -2.2]], h=1, at=[0, 0, -0.6], cut=True
            ),
            dict(box=[8.6, 8.2, 0.1], at=[0, 0, -0.7], colour="#4a4a48"),
            dict(box=[5.6, 3.2, 0.6], at=[0, 0, -0.6], colour="#e8e6e0"),
        ],
    ),
    material="steel shell, white tongue",
    colour="#c9c5bd",
    finish="plated",
    refs=[("REARD", "frame"), ("C_REAR", "close up"), ("LOWREAR", "at an angle")],
    build=["Frame level with the wall, white tongue inside."],
    unknown=[],
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(w=r_(3.85, "slot", 0.2), hgt=r_(7.5, "drawn 7.8, photo 7.3", 0.3), recess=est(4, "usual depth", 1.5)),
    look=dict(type="socket", style="kensington"),
    profile=dict(what="dark opening", c="drw", src="REARD", tol=0.3, solids=[dict(box=[3.85, 7.5, 0.1], r=0.3)]),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("REARD", "slot"), ("C_REAR", "close up"), ("LOWREAR", "at an angle")],
    build=["Upright slot cut into the pod face."],
    unknown=[],
)


# ==== accessories =================================================================================================================================================
def holes_for_overlay():
    out = []
    return out


OV = [0, 0]
P.part(
    "overlay",
    "ACCESSORY: plastic overlay for Traktor",
    "plate",
    dict(
        w=est(350, "covers the whole top, edge to edge on the photos", 1.5),
        d=est(261, "covers the whole top", 1.5),
        h=est(0.5, "thin sheet that bends in the hand", 0.3),
    ),
    dims=dict(
        window_x=[
            photo(131.7, "GSG1", "left edge; the photo laid flat with 16 known places", 1.5),
            photo(218.3, "GSG1", "right edge, mirrored", 2),
        ],
        window_y=[photo(136, "GSG1", "rear edge", 1.5), photo(252.5, "GSG1", "front edge", 1.5)],
        strip_in_front_of_window=photo(9, "GSG1", "closed strip to the front edge", 1.5),
    ),
    profile=dict(
        what="thin sheet with one large window over faders and level lights; round and square holes for every knob, key and strip as in the openings of the unit",
        c="photo",
        src="GSG1",
        tol=1.5,
        solids=[dict(xy=rr(0, 0, 350, 261), holes=[rr(131.7, 136, 218.3, 252.5)], h=0.5)],
    ),
    look=dict(type="plate"),
    material="plastic sheet",
    colour="#1c1d20",
    finish="matt, fine speckle, white print",
    detail=[
        "Loose piece from the box, laid over the unit for use with Traktor. Pictures WITH overlay: GSG1, OV_ON, OV_ON2, OV_USE, OV_HAND, OV_OFF. All other pictures show the bare unit.",
        "Its print differs from the unit: FX 1 to 4 PARAMS and ON, FILTER, FILTER ON, BROWSER, 4 DECK, CLOSE, OPEN, TREE/LIST, LOAD A/C, LOAD B/D, DECK A/DECK C, DECK B/DECK D, SYNC, BACK, FWD, TEMPO, SWIPE, DROP, FX 1 SELECT/FX 3 SELECT, FX 2 SELECT/FX 4 SELECT, HOT CUES, FX, LOOP, BEAT GRID, TOUCHSTRIP.",
        "The label of every hole is drawn on pages 3 to 7 of the overlay guide.",
    ],
    refs=[
        ("GSG1", "overlay fitted, large photo"),
        ("OV_HAND", "bent up by hand"),
        ("OV_OFF", "lifted off"),
        ("GSG3", "drawing of a part"),
        ("G7", "listed in the box"),
    ],
    build=[
        "Sheet with the outline of the top.",
        "Window for the faders, holes at every control 0.5 to 1 mm wider than the openings of the unit.",
    ],
    unknown=["exact thickness", "holes one by one", "how it clips on"],
)
P.part(
    "usb_cable",
    "ACCESSORY: USB cable A to B",
    "cable",
    dict(dia=est(5, "usual cable", 1), l=est(1500, "usual length", 500)),
    look=dict(type="cable"),
    profile=dict(path=[[-60, 0, 3], [0, 25, 3], [60, 0, 3]], dia=5, c="est", src="U_TOP", tol=2),
    material="clear jacket over silver braid",
    colour="#b9b8b0",
    finish="clear, silver shimmer",
    refs=[("U_TOP", "silver cable beside the unit"), ("G7", "listed in the box")],
    build=["Loose cable; leave it off in the normal view."],
    unknown=["length"],
)

# ==== places: case ====================================================================================================================================================
P.place("lower_case", "lower_case", 175, 130.7, F)
P.place("upper_case", "upper_case", 175, 130.7, Z(SEAM), parent="lower_case")
P.place("corner_field", "corner_left", 58.6, 36.6, Z(CORN - 0.8), parent="upper_case")
P.place("corner_field", "corner_right", 291.4, 36.6, Z(CORN - 0.8), parent="upper_case")
P.place("metal_plate", "metal_plate", 175, 167.075, Z(PLATE - 1), parent="upper_case")
P.place(
    "metal_plate_mixer", "metal_plate_mixer", 175, 36.775, Z(PLATE - 1), parent="upper_case", note="the same sheet as metal_plate"
)
for i, (x, y) in enumerate(((44, 20), (306, 20), (44, 241.6), (306, 241.6))):
    P.place("foot", f"foot_{i + 1}", est(x, "middle of the pod", 15), est(y, "middle of the pod", 12), 0, parent="lower_case")
SCREWS = [
    (q_(146.98), q_(140.55)),
    (q_(203.04), q_(140.55)),
    (q_(146.98), q_(220.34)),
    (q_(203.04), q_(220.34)),
    (qf(142.1, "both straight photos; the drawing has 135.1", 0.25), q_(240.69)),
    (qf(206.8, "both straight photos; the drawing has 214.9", 0.25), q_(240.69)),
]
for i, (x, y) in enumerate(SCREWS):
    P.place("plate_screw", f"screw_{i + 1}", x, y, Z(PLATE - 1.0), parent="metal_plate", face="top")
for i, (x, y) in enumerate(((146.98, 179.2), (203.04, 179.2))):
    P.place("fader_lever", f"lever_{i + 1}", x, y, Z(PLATE - 4), parent="metal_plate")
P.place("fader_lever", "lever_x", 174.95, 240.69, Z(PLATE - 4), rot=90, parent="metal_plate")
P.place("overlay", "overlay", 175, 130.7, Z(PLATE + 0.1), shown=False, note="accessory, off in the normal view")
P.place("usb_cable", "usb_cable", 175, -120, 0, shown=False, note="accessory")

# ==== places: top ======================================================================================================================================================
LAB = json.load(open(f"{RAW}/work/lab_top.json"))
LR = json.load(open(f"{RAW}/work/lab_rear.json"))
LF = json.load(open(f"{RAW}/work/lab_front.json"))
WHITE, GREY, CB = "#e9ebec", "#8f9294", dict(z_base=None)
xy = lambda x, y: (q_(x), q_(y))


def put(part, id, x, y, sec, name, corner=False, **k):
    return P.put(part, id, xy(x, y), sec, name, **k)


A, B = "deck_left", "deck_right"
put("pot_knob", "fx.depth", 16.72, 15.37, "fx", "Master FX depth", label="DEPTH", manual_ref="p.18")
put("small_encoder", "fx.mod", 45.30, 15.37, "fx", "Master FX mod / X", label="MOD", manual_ref="p.18")
put("small_encoder", "fx.beats", 74.12, 15.37, "fx", "Master FX beats", label="BEATS", manual_ref="p.18")
put("pot_knob", "mic.level", 102.95, 15.37, "mic", "Mic / aux level", label="LEVEL", manual_ref="p.18")
put("pot_knob", "mixer.trim_1", 131.77, 15.37, "mixer", "Trim, deck A", label="TRIM", manual_ref="p.14")
put("pot_knob", "mixer.hi_1", 160.60, 15.37, "mixer", "High, deck A", label="HIGH", manual_ref="p.14")
put("pot_knob", "mixer.hi_2", 189.42, 15.37, "mixer", "High, deck B", label="HIGH", manual_ref="p.14")
put("pot_knob", "mixer.trim_2", 218.25, 15.37, "mixer", "Trim, deck B", label="TRIM", manual_ref="p.14")
put("pot_knob", "mixer.mid_1", 160.60, 50.58, "mixer", "Mid, deck A", label="MID", manual_ref="p.14")
put("pot_knob", "mixer.mid_2", 189.42, 50.58, "mixer", "Mid, deck B", label="MID", manual_ref="p.14")
put("pot_knob", "mixer.low_1", 160.60, 85.79, "mixer", "Low, deck A", label="LOW", manual_ref="p.14")
put("pot_knob", "mixer.low_2", 189.42, 85.79, "mixer", "Low, deck B", label="LOW", manual_ref="p.14")
put(
    "small_encoder",
    "mixer.fader_fx_1",
    131.77,
    85.79,
    "mixer",
    "Fader FX select / activate, deck A",
    label="SELECT",
    manual_ref="p.14",
)
put(
    "small_encoder",
    "mixer.fader_fx_2",
    218.25,
    85.79,
    "mixer",
    "Fader FX select / activate, deck B",
    label="SELECT",
    manual_ref="p.14",
)
put("pot_knob", "master.phones", 247.07, 15.37, "master", "Headphone level", manual_ref="p.15")
put("pot_knob", "master.mix", 275.90, 15.37, "master", "Headphone mix, master to cue", label="MIX", manual_ref="p.15")
put("pot_knob", "master.booth", 304.72, 15.37, "master", "Booth level", label="BOOTH", manual_ref="p.15")
put("pot_knob", "master.level", 333.40, 15.37, "master", "Master level", label="MASTER", manual_ref="p.15")
put("large_encoder", "browse.scroll", 290.31, 50.98, "browse", "Scroll encoder", label="SCROLL", manual_ref="p.13")
put("round_button", "browse.back", 268.5, 51.9, "browse", "Back", label="BACK", manual_ref="p.13")
put("round_button", "browse.fwd", 311.45, 51.9, "browse", "Forward", label="FWD", manual_ref="p.13")
KEYS = [
    ("fx.aux", 16.57, 37.97, "fx", "Master FX to aux", "AUX"),
    ("fx.deck_a", 45.38, 37.97, "fx", "Master FX to deck A", "DECK A"),
    ("fx.deck_b", 74.21, 37.97, "fx", "Master FX to deck B", "DECK B"),
    ("mic.phones", 103.07, 37.97, "mic", "Mic / aux to headphones", None),
    ("fx.prev", 16.57, 58.97, "fx", "FX select back", None),
    ("fx.next", 45.38, 58.97, "fx", "FX select forward", None),
    ("fx.on", 74.21, 58.97, "fx", "Master FX on / off", "ON / OFF"),
    ("mic.on", 103.07, 58.97, "mic", "Mic / aux on / off", "ON / OFF"),
    ("mixer.cue_1", 131.86, 49.05, "mixer", "Headphone cue, deck A", None),
    ("mixer.cue_2", 218.14, 49.05, "mixer", "Headphone cue, deck B", None),
    ("mixer.fader_fx_on_1", 131.90, 112.78, "mixer", "Fader FX on / off, deck A", "ON / OFF"),
    ("mixer.fader_fx_on_2", 218.13, 112.78, "mixer", "Fader FX on / off, deck B", "ON / OFF"),
    ("browse.area", 247.0, 37.97, "browse", "Area", "AREA"),
    ("browse.view", 333.46, 37.97, "browse", "View", "VIEW"),
    ("browse.load_a", 247.0, 58.97, "browse", "Load deck A", "LOAD A"),
    ("browse.load_b", 333.46, 58.97, "browse", "Load deck B", "LOAD B"),
]


def deck(s, off, L):
    KEYS.extend(
        [
            (f"{s}.grid_set", L["set"], 87.67, s, "Beat grid set / clear", "SET/CLR"),
            (f"{s}.grid_adjust", L["adj"], 87.67, s, "Beat grid adjust / slip", "ADJUST/SLIP"),
            (f"{s}.shift", L["shift"], 87.67, s, "Shift", "SHIFT"),
            (f"{s}.keylock", L["set"], 111.88, s, "Key lock", "KEYLOCK"),
            (f"{s}.sync", L["adj"], 111.88, s, "Sync / auto", "SYNC/AUTO"),
            (f"{s}.swipe", L["swipe"], 143.18, s, "Swipe mode", "SWIPE"),
            (f"{s}.drop", L["drop"], 143.18, s, "Drop mode", "DROP"),
        ]
    )
    put("large_encoder", f"{s}.pitch", L["pitch"], 113.52, s, "Pitch encoder", label="PITCH", manual_ref="p.16")
    put("cue_key", f"{s}.cue", L["cue"], 134.57, s, "Cue", manual_ref="p.16")
    put("play_key", f"{s}.play", L["play"], 134.57, s, "Play / pause", manual_ref="p.16")
    for x, n in zip(L["mode"], ("HOT CUES", "SLICER", "AUTO LOOP", "LOOP ROLL")):
        put(
            "mode_key",
            f'{s}.mode_{n.lower().replace(" ", "_")}',
            x,
            188.58,
            s,
            f"Performance mode: {n.lower()}",
            label=n,
            manual_ref="p.16",
        )
    for r, y in enumerate((215.81, 243.11)):
        for c, x in enumerate(L["pads"]):
            put("pad", f"{s}.pad_{r * 4 + c + 1}", x, y, s, f"Pad {r * 4 + c + 1}", manual_ref="p.16")
    put(
        "strip_lens",
        f"{s}.touchstrip",
        L["strip"],
        165.14,
        s,
        "Touch strip",
        z_base=Z(PLATE - 2.9),
        leds=dict(count=19),
        label="TOUCHSTRIP",
        manual_ref="p.16",
    )
    P.place(
        "strip_lights",
        f"{s}.strip_lights",
        qf(L["strip"] if s == A else 290.0, "middle of the 19 columns", 0.15),
        qf(165.0, "middle of the 7 rows", 0.2),
        Z(PLATE - 3.55),
        parent=f"{s}.touchstrip",
    )


deck(
    A,
    0,
    dict(
        set=16.58,
        adj=45.39,
        shift=74.19,
        swipe=79.16,
        drop=103.01,
        pitch=91.43,
        cue=18.41,
        play=43.87,
        mode=(16.58, 45.39, 74.19, 102.98),
        pads=(18.41, 46.09, 73.65, 101.21),
        strip=LX,
    ),
)
deck(
    B,
    1,
    dict(
        set=304.66,
        adj=333.46,
        shift=275.82,
        swipe=247.01,
        drop=270.87,
        pitch=258.59,
        cue=306.15,
        play=331.61,
        mode=(247.06, 275.86, 304.66, 333.46),
        pads=(248.72, 276.40, 303.97, 331.52),
        strip=RX,
    ),
)
for id, x, y, sec, name, lab in KEYS:
    put(
        "white_key",
        id,
        x,
        y,
        sec,
        name,
        **({"label": lab} if lab else {}),
        manual_ref={"fx": "p.18", "mic": "p.18", "mixer": "p.14", "browse": "p.13"}.get(sec, "p.16"),
    )
SLOT = dict(y0=qf(147.5, "rear end", 0.3), y1=qf(214.2, "front end", 0.3), w=d_(2.99, "slot"))
for n, x, s in ((1, 146.98, "A"), (2, 203.04, "B")):
    a = (135.0, 142.13) if n == 1 else (207.66, 214.79)
    put(
        "channel_cap",
        f"mixer.fader_{n}",
        x,
        179.2,
        "mixer",
        f"Channel fader, deck {s}",
        slot=plain(dict(x=x, **SLOT)),
        scale=dict(x0=a[0], x1=a[1], y0=150.5, y1=210.35, ticks=13, major_every=1),
        manual_ref="p.14",
    )
P.put(
    "cross_cap",
    "mixer.crossfader",
    (qf(174.95, "middle of the slot", 0.3), q_(240.69)),
    "mixer",
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=240.69, x0=147.9, x1=201.2, w=2.99),
    manual_ref="p.14",
)
MY0, MP = q_(153.0, "first window"), d_(4.02, "pitch of the windows", 0.02)
for n, x in ((1, 169.87), (2, 180.14)):
    ids = []
    for i in range(15):
        ids.append(f"mixer.level_{n}_{i + 1}")
        P.place("level_window", ids[-1], q_(x), q_(round(153.0 + 4.02 * i, 2)), Z(PLATE - 0.8), parent="metal_plate")
    P.control_of(
        ids,
        f"mixer.level_{n}",
        (q_(x), q_(181.14)),
        "mixer",
        f'Level lights, deck {"AB"[n - 1]}',
        "led_meter",
        w=2.96,
        d=57.9,
        h=0.05,
        leds=dict(count=15, pitch=4.02, y0=153.0, columns=[x], w=2.9, d=1.35, colors=["#ff2438"] * 15, shape="rect"),
        src="TOP",
    )

# ==== places: rear and front ==============================================================================================================================================
rz = lambda x, z, how=None: (r_(x, how), r_(round(z + F, 2), "plus the feet", 1.0))
fz = lambda x, z: (w_(x), w_(round(z + F, 2), "plus the feet", 1.0))
P.put("jack_635", "rear.master_r", rz(316.18, 14.81), "rear", "Master out, right", face="rear", label="RIGHT", manual_ref="p.19")
P.put("jack_635", "rear.master_l", rz(299.53, 14.81), "rear", "Master out, left", face="rear", label="LEFT", manual_ref="p.19")
P.put(
    "rca",
    "rear.booth_r",
    rz(282.54, 14.81),
    "rear",
    "Booth out, right",
    face="rear",
    label="RIGHT",
    style="rca_red",
    manual_ref="p.19",
)
P.put(
    "rca",
    "rear.booth_l",
    rz(268.61, 14.81),
    "rear",
    "Booth out, left",
    face="rear",
    label="LEFT",
    style="rca_white",
    manual_ref="p.19",
)
P.put(
    "slide_switch",
    "rear.booth_switch",
    rz(250.85, 15.8),
    "rear",
    "Booth output switch, master or cue",
    face="rear",
    manual_ref="p.19",
)
P.put(
    "rca",
    "rear.aux_r",
    rz(113.47, 14.81),
    "rear",
    "Aux input, right",
    face="rear",
    label="RIGHT",
    style="rca_red",
    manual_ref="p.19",
)
P.put(
    "rca",
    "rear.aux_l",
    rz(99.54, 14.81),
    "rear",
    "Aux input, left",
    face="rear",
    label="LEFT",
    style="rca_white",
    manual_ref="p.19",
)
P.put("gain_knob", "rear.aux_gain", rz(80.87, 14.7), "rear", "Aux gain", face="rear", label="AUX GAIN", manual_ref="p.19")
P.put("slide_switch", "rear.monitoring", rz(64.12, 15.8), "rear", "Direct monitoring, on or off", face="rear", manual_ref="p.19")
P.put("usb_b", "rear.usb", rz(45.65, 16.0), "rear", "USB", face="rear", label="USB", manual_ref="p.19")
P.put("lock_slot", "rear.lock", rz(29.2, 16.4), "rear", "Security slot", face="rear", manual_ref="p.19")
for i, x in enumerate((275.60, 106.41)):
    P.place("rca_screw", f"rear.rca_screw_{i + 1}", r_(x), 0, r_(round(7.82 + F, 2), "plus the feet", 1.0), face="rear")
P.put("jack_635", "front.mic", fz(35.3, 15.1), "front", "Mic input", face="front", label="MIC INPUT", manual_ref="p.19")
P.put("gain_knob", "front.mic_gain", fz(54.9, 15.1), "front", "Mic gain", face="front", label="MIC GAIN", manual_ref="p.19")
P.put("jack_35", "front.phones_35", fz(295.7, 14.8), "front", "Headphones, 3.5 mm", face="front", manual_ref="p.19")
P.put("jack_635", "front.phones_635", fz(314.5, 15.3), "front", "Headphones, 6.35 mm", face="front", manual_ref="p.19")


# ==== printing: top ==========================================================================================================================================================
def say(text, i, color=WHITE, src="TOP", **k):
    P.text(text, LAB[i][:4] if isinstance(i, int) else i, src, color=color, **k)


cor = lambda i, dx, dy: [round(LAB[i][0] + dx, 2), round(LAB[i][1] + dy, 2), round(LAB[i][2] + dx, 2), round(LAB[i][3] + dy, 2)]
CL, CRR = (-0.17, 0.11), (-0.27, 0)
for t_, i in (
    ("MASTER FX", 3),
    ("MIC / AUX", 4),
    ("MOD", 9),
    ("DEPTH", 11),
    ("X", 13),
    ("BEATS", 14),
    ("LEVEL", 15),
    ("AUX", 24),
    ("MASTER", 33),
    ("FX SELECT", [23.95, 66.1, 37.35, 68.6]),
    ("ON / OFF", 44),
    ("ON / OFF", 45),
):
    say(t_, cor(i, *CL) if isinstance(i, int) else i)
say("DECK A", [40.68, 45.29, 50.62, 47.77])
say("DECK B", [69.4, 45.3, 79.36, 47.8])
for t_, i in (
    ("MASTER", 5),
    ("MASTER", 6),
    ("CUE", 7),
    ("MIX", 20),
    ("BOOTH", 21),
    ("MASTER", 22),
    ("BROWSE", 23),
    ("AREA", 31),
    ("VIEW", 32),
    ("BACK", 36),
    ("FWD", 37),
    ("SCROLL", 40),
    ("LOAD A", 46),
    ("LOAD B", 47),
):
    say(t_, cor(i, *CRR))
for t_, i in (
    ("TRIM", 16),
    ("HIGH", 17),
    ("HIGH", 18),
    ("TRIM", 19),
    ("MID", 38),
    ("MID", 39),
    ("FADER FX", 48),
    ("FADER FX", 49),
    ("BEAT GRID", 52),
    ("BEAT GRID", 57),
    ("LOW", 63),
    ("LOW", 64),
    ("SELECT", 62),
    ("SELECT", 66),
    ("KEYLOCK", 74),
    ("KEYLOCK", 78),
    ("ON / OFF", 76),
    ("ON / OFF", 77),
    ("PITCH", 81),
    ("PITCH", 84),
    ("TOUCHSTRIP", 99),
    ("SWIPE", 93),
    ("SWIPE", 97),
    ("DROP", 94),
    ("DROP", 98),
    ("PERFORMANCE MODES", 368),
    ("PERFORMANCE MODES", 369),
    ("HOT CUES", 376),
    ("SLICER", 377),
    ("LOOP ROLL", 379),
    ("HOT CUES", 380),
    ("SLICER", 381),
    ("LOOP ROLL", 383),
):
    say(t_, i)
say("ACTIVATE", [127.6, 100.22, 139.15, 102.76])
say("ACTIVATE", [214.06, 100.22, 225.61, 102.76])
say("DECK A", [91.28, 78.9, 112.47, 84.41])
say("DECK B", [237.69, 78.79, 258.58, 84.3])
for t_, b in (
    ("TRANSPORT", [76.15, 132.8, 94.7, 135.7]),
    ("MODES", [95.9, 132.8, 107.05, 135.7]),
    ("TRANSPORT", [243.1, 132.75, 261.65, 135.65]),
    ("MODES", [262.85, 132.75, 273.95, 135.65]),
    ("TOUCHSTRIP", [8.1, 150.1, 27.4, 153.0]),
    ("AUTO LOOP", [66.9, 195.9, 81.54, 198.45]),
    ("AUTO LOOP", [297.2, 195.95, 311.85, 198.5]),
    ("DECK A", [126.9, 72.35, 136.95, 74.88]),
    ("DECK B", [213.4, 72.35, 223.45, 74.88]),
):
    say(t_, b, src="FLAT+OVER")  # these stand differently on the real units than in the drawing
for a, b, i, g in (
    ("SET", "/CLR", 58, [16.1, 94.68, 21.9, 97.19]),
    ("SET", "/CLR", 68, [303.85, 94.78, 309.75, 97.3]),
    ("SYNC", "/AUTO", 75, [45.02, 119.09, 52.78, 121.6]),
    ("SYNC", "/AUTO", 79, [333.05, 119.09, 340.75, 121.6]),
):
    say(a, i)
    say(b, g, GREY)
say("ADJUST", [37.15, 94.8, 47.2, 97.35])
say("/SLIP", [47.3, 94.68, 53.9, 97.19], GREY)
say("ADJUST", [325.48, 94.8, 335.5, 97.35])
say("/SLIP", [335.45, 94.79, 342.01, 97.3], GREY)
for x0, dx in ((67.62, 0), (269.25, 0)):
    P.print("printed_fill", [x0, 94.62, round(x0 + 13.13, 2), 98.33], "TOP", color="#d5dade")
say("SHIFT", [70.61, 95.2, 77.73, 97.7], "#232527")
say("SHIFT", [272.21, 95.2, 279.38, 97.75], "#232527")
for x in (82.34, 249.47):
    P.print(
        "printed_line",
        [x, 127.5 if x < 100 else 128.4, round(x + 0.87, 2), 127.83 if x < 100 else 128.73],
        "TOP",
        color=WHITE,
        note="minus sign",
    )
for x, y in ((99.84, 127.73), (266.97, 128.66)):
    P.print(
        "printed_lines",
        [x - 0.87, y - 0.88, x + 0.87, y + 0.88],
        "TOP",
        points=[[x - 0.87, y, x + 0.87, y], [x, y - 0.88, x, y + 0.88]],
        line_mm=0.33,
        color=WHITE,
        note="plus sign",
    )


def frame(x0, y0, x1, y1, title=None, gap=None, dx=0, dy=0, **k):
    x0, x1, y0, y1 = round(x0 + dx, 2), round(x1 + dx, 2), round(y0 + dy, 2), round(y1 + dy, 2)
    if not gap:
        P.print("printed_frame", [x0, y0, x1, y1], "TOP", line_mm=0.53, corner_r=0, color=WHITE, **k)
        return
    P.print(
        "printed_path",
        [x0, y0, x1, y1],
        "TOP",
        points=[[gap[0], y0], [x0, y0], [x0, y1], [x1, y1], [x1, y0], [gap[1], y0]],
        line_mm=0.53,
        color=WHITE,
        title=title,
        **k,
    )


frame(4.04, 3.79, 86.90, 71.06, "MASTER FX", (36.0, 55.6), *CL)
frame(90.37, 3.79, 115.48, 71.06, "MIC / AUX", (94.6, 111.9), *CL)
frame(234.57, 3.82, 346.22, 30.41, "MASTER", (283.0, 297.9), *CRR)
P.print(
    "printed_path",
    [234.3, 32.13, 345.95, 71.08],
    "TOP",
    points=[[234.3, 32.13], [234.3, 71.08], [345.95, 71.08], [345.95, 32.13]],
    line_mm=0.53,
    color=WHITE,
    note="BROWSE field, open at the rear",
)
for x0, x1, a, b in ((3.96, 115.61, 6.10, 55.78), (234.57, 346.22, 294.07, 344.08)):
    frame(x0, 75.76, x1, 256.78)
    frame(a, 80.67, b, 99.56)
    frame(a, 104.46, b, 146.27)
frame(6.02, 179.76, 113.77, 200.91, "PERFORMANCE MODES", (41.3, 78.4))
frame(236.30, 179.76, 344.05, 200.91, "PERFORMANCE MODES", (271.5, 308.6))
P.print(
    "printed_ticks" if 0 else "printed_lines",
    [135.0, 150.5, 214.79, 210.35],
    "TOP",
    points=[
        [a, round(150.5 + 4.9874 * i, 2), b, round(150.5 + 4.9874 * i, 2)]
        for a, b in ((135.0, 142.13), (207.66, 214.79))
        for i in range(13)
    ],
    line_mm=0.35,
    color=WHITE,
    note="scales of both channel faders, 13 lines each",
)
CX = []
for i in range(9):
    x = round(152.57 + 5.61 * i, 2)
    lo = 226.75 if i == 4 else 228.55 if i % 2 == 0 else 231.05
    hi = 254.4 if i == 4 else 252.4 if i % 2 == 0 else 250.2
    CX += [[x, lo, x, 235.3], [x, 244.9 if i == 4 else 245.75, x, hi]]
P.print(
    "printed_lines",
    [152.4, 226.75, 197.6, 254.4],
    "FLAT",
    points=CX,
    line_mm=0.35,
    color=WHITE,
    note="scale of the crossfader as on every real unit; drawing and maker photo OVER show shorter lines (234.2 to 238.2 and 243.0 to 247.0)",
)
for x in (160.6, 189.48):
    for y0, y1 in ((4.29, 6.06), (39.53, 41.3), (74.5, 76.2)):
        P.print("printed_line", [x - 0.13, y0, x + 0.13, y1], "TOP", color=WHITE, note="mark at the middle of the tone knobs")
for x, back in ((146.74, 1), (203.31, -1)):
    pts = [[x, round(73.55 + 1.778 * i, 2)] for i in range(35)] + [[round(x - back * 1.877 * i, 2), 73.55] for i in (1, 2, 3)]
    P.print(
        "printed_dots",
        [min(p[0] for p in pts), 73.4, max(p[0] for p in pts), 134.2],
        "TOP",
        points=pts,
        dot_mm=0.42,
        color=WHITE,
        note="dotted line from FADER FX to its fader",
    )
P.print(
    "printed_dots",
    [52.5, 46.2, 67.0, 46.8],
    "TOP",
    points=[[round(52.6 + 1.561 * i, 2), 46.63] for i in range(10)],
    dot_mm=0.42,
    color=WHITE,
)
P.print(
    "printed_dots",
    [80.0, 46.8, 80.5, 47.3],
    "FLAT+OVER",
    points=[[80.24, 47.06]],
    dot_mm=0.42,
    color=WHITE,
    note="single dot behind DECK B, on both straight photos of real units; the drawing leaves it out",
)
P.print(
    "printed_dots",
    [252.4, 26.8, 270.8, 27.3],
    "TOP",
    points=[[round(252.57 + 1.761 * i, 2), 27.05] for i in range(11)],
    dot_mm=0.42,
    color=WHITE,
)


def disc(x, y, d0, d1):
    return [
        [round(x + d0 / 2 * math.cos(a), 3), round(y + d0 / 2 * math.sin(a), 3)]
        for a in [2 * math.pi * k / 20 for k in range(20)]
    ]


for x, y, ring in ((41.14, 25.56, True), (41.19, 29.0, False), (125.37, 97.47, True), (211.83, 97.47, True)):
    if ring:
        P.print(
            "printed_arc",
            [x - 0.71, y - 0.71, x + 0.71, y + 0.71],
            "TOP",
            centre=[x, y],
            r_outer=0.71,
            arcs=[dict(a0=0, a1=360, w0=0.27, w1=0.27)],
            color=WHITE,
            icon="open ring: turn",
        )
    else:
        P.print(
            "printed_dots",
            [x - 0.71, y - 0.71, x + 0.71, y + 0.71],
            "TOP",
            points=[[x, y]],
            dot_mm=1.42,
            color=WHITE,
            icon="full dot: push and turn",
        )
for x in (125.37, 211.83):
    P.print(
        "printed_arc",
        [x - 0.95, 100.64, x + 0.95, 102.54],
        "TOP",
        centre=[x, 101.59],
        r_outer=0.95,
        arcs=[dict(a0=0, a1=360, w0=0.18, w1=0.18)],
        color=WHITE,
        icon="ring round the full dot",
    )
    P.print("printed_dots", [x - 0.47, 101.1, x + 0.47, 102.06], "TOP", points=[[x, 101.59]], dot_mm=0.95, color=WHITE)
shape = lambda D_, i, dx=0, dy=0: [
    [round(float(p[0]) + dx, 2), round(float(p[1]) + dy, 2)] for p in simplify([list(map(float, q)) for q in D_[i].pts], 0.03)
]


def icon(ids, what, D_=T, face="top", src="TOP", dx=0, dy=0, **k):
    O = [shape(D_, i, dx, dy) for i in ids]
    x = [p[0] for o in O for p in o]
    y = [p[1] for o in O for p in o]
    P.print("printed_icon", [min(x), min(y), max(x), max(y)], src, face=face, icon=what, outlines=O, color=WHITE, **k)


icon(["F5799"], "headphones", dx=CL[0], dy=CL[1])
icon(["F5798"], "headphones", dx=CRR[0])
icon(["F7686"], "arrow_left", dx=-0.17)
icon(["F7685"], "arrow_right", dx=-0.17)
for i0, let, x in ((34, "A", 131.86), (35, "B", 218.09)):
    O = shape(T, "F5796", x - 131.86, 0)
    P.print("printed_icon", LAB[i0][:4], "TOP", icon=f"headphones with the letter {let}", outlines=[O], color=WHITE)
    say(let, [x - 0.87, 59.54, x + 0.87, 61.94])
# on the keys
for s, xs in ((A, (18.41, 46.09, 73.65, 101.21)), (B, (248.72, 276.40, 303.97, 331.52))):
    for r, y in enumerate((209.51, 236.86)):
        for c, x in enumerate(xs):
            P.text(
                str(r * 4 + c + 1),
                [round(x - 6.9, 2), y, round(x - (5.97 if r * 4 + c == 0 else 5.45), 2), round(y + 2.27, 2)],
                "TOP",
                color="#2b2320",
                on=f"{s}.pad_{r * 4 + c + 1}",
            )
for s, dx in ((A, 0), (B, 287.74)):
    P.text("CUE", [round(13.03 + dx, 2), 132.35, round(23.09 + dx, 2), 137.37], "TOP", color="#1c1512", on=f"{s}.cue")
    q = [
        [[40.46, 132.65], [41.41, 132.65], [41.41, 137.19], [40.46, 137.19]],
        [[42.23, 132.65], [43.18, 132.65], [43.18, 137.19], [42.23, 137.19]],
        [[44.48, 132.63], [44.48, 137.29], [47.66, 134.96]],
    ]
    P.print(
        "printed_icon",
        [round(40.46 + dx, 2), 132.63, round(47.66 + dx, 2), 137.29],
        "TOP",
        icon="play_pause",
        outlines=[[[round(a + dx, 2), b] for a, b in o] for o in q],
        color="#1c1512",
        on=f"{s}.play",
    )
P.brand([157.3, 110.8, 193.6, 115.6], "TOP", "maker logo")
P.brand([162.0, 116.6, 188.5, 124.8], "TOP", "product logo")
P.brand([153.5, 217.6, 197.0, 223.2], "TOP", "software partner logos")


# ==== printing: rear and front =================================================================================================================================================
def wall(text, box, face, src, D_=LR, color=WHITE):
    b = D_[box][:4] if isinstance(box, int) else box
    P.text(text, [b[0], round(b[1] + F, 2), b[2], round(b[3] + F, 2)], src, face=face, color=color)


for t_, i in (
    ("MASTER OUT", 33),
    ("RIGHT", 23),
    ("LEFT", 22),
    ("BOOTH OUT", 32),
    ("RIGHT", 21),
    ("LEFT", 20),
    ("BOOTH", 31),
    ("OUTPUT SWITCH", 19),
    ("AUX INPUT", 29),
    ("RIGHT", 18),
    ("LEFT", 17),
    ("AUX GAIN", 28),
    ("DIRECT", 27),
    ("MONITORING", 16),
    ("USB", 26),
):
    wall(t_, i, "rear", "REARD")
wall("MASTER", [249.9, 7.63, 259.98, 10.13], "rear", "REARD+SREAR")
wall("CUE", [241.54, 7.63, 247.21, 10.13], "rear", "REARD+SREAR")
wall("OFF", 4, "rear", "REARD")
wall("ON", 5, "rear", "REARD")
P.print(
    "printed_icon",
    [41.4, 25.0 + F, 49.6, 28.7 + F],
    "C_REAR",
    face="rear",
    icon="USB trident",
    color=WHITE,
    outlines=[
        [[u, round(z + F, 2)] for u, z in o]
        for o in (
            [[42.5, 26.7], [48.6, 26.7], [48.6, 27.05], [42.5, 27.05]],
            [[42.7, 26.2], [42.7, 27.55], [41.4, 26.87]],
            [[p[0], p[1]] for p in disc(48.9, 26.87, 1.4, 0)],
            [[47.0, 26.9], [47.3, 26.9], [46.1, 28.35], [44.9, 28.35], [44.9, 28.05], [45.9, 28.05]],
            [[p[0], p[1]] for p in disc(44.8, 28.2, 0.95, 0)],
            [[46.0, 26.8], [46.3, 26.8], [45.2, 25.7], [44.4, 25.7], [44.4, 26.0], [45.1, 26.0]],
            [[43.6, 25.35], [44.5, 25.35], [44.5, 26.3], [43.6, 26.3]],
        )
    ],
    note="shape and place from the close-up; the drawing leaves it out",
)
P.print(
    "printed_icon",
    [27.44, 26.25 + F, 30.95, 31.27 + F],
    "REARD",
    face="rear",
    icon="plain padlock: the letter on it is a maker's sign, leave it out",
    color=WHITE,
    outlines=[
        [[27.44, 26.25 + F], [30.95, 26.25 + F], [30.95, 29.44 + F], [27.44, 29.44 + F]],
        [
            [27.94, 29.44 + F],
            [27.94, 30.02 + F],
            [28.2, 30.78 + F],
            [28.7, 31.17 + F],
            [29.19, 31.27 + F],
            [29.68, 31.17 + F],
            [30.18, 30.78 + F],
            [30.45, 30.02 + F],
            [30.45, 29.44 + F],
            [29.9, 29.44 + F],
            [29.9, 30.02 + F],
            [29.69, 30.52 + F],
            [29.19, 30.72 + F],
            [28.69, 30.52 + F],
            [28.49, 30.02 + F],
            [28.49, 29.44 + F],
        ],
    ],
)
wall("MIC INPUT", 8, "front", "FRONTD", LF)
wall("MIC GAIN", 9, "front", "FRONTD", LF)
icon(["F395"], "headphones", FD, "front", "FRONTD", 0, F)
P.brand([149.0, 25.6 + F, 201.5, 32.4 + F], "REARD", "maker logo", face="rear")
P.brand([146.5, 25.9 + F, 202.5, 32.8 + F], "FRONT", "software partner logos", face="front")

# ==== proof ===================================================================================================================================================================
P.check("depth with the RCA sockets behind and the gain knob in front", 261.4 + 6.4 + 8.2, 275, "CDM", 1.0)
P.check("height: feet (estimate), plate and knob", F + PLATE + CREST, 65, "CDM", 4.0)
P.check(
    "depth of the metal plate on the maker photo (259.8 drawing mm) with its 0.3 mm edges, against the case",
    259.8 * S + 0.5,
    261.4,
    "TOP",
    0.4,
)
P.check("inside of the drawing against its outline: width between the words of the rear photo", 348.6 * S, 350, "CDM", 0.3)
P.check("scale of the channel faders against their travel", 59.85 * S, 60, "AMAZONA", 1.0)
P.check("scale of the crossfader against its travel", 44.9 * S, 45, "AMAZONA", 1.0)
for key_, f in (("FLAT", "flat"),):
    if os.path.exists(f"{RAW}/work/{f}.json"):
        P.flat_file(key_, f"work/{f}.json", note="Serato photo straight from above")
for k, f in (
    ("ANGLE", "angle"),
    ("HERO", "hero"),
    ("PRESS34", "press"),
    ("OVER", "overcam"),
    ("FLAT", "flatcam"),
    ("FRONT", "front"),
    ("REAR", "rear"),
):
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
P.gaps = [
    "Scale: the user guide draws the inside of the unit 0.43 % smaller than its outline (seen on four straight photos). The outline is set to the published 350 mm and everything inside is enlarged by 1.0043; if the true width were 349.5 or 350.5 mm, places at the ends would move by 0.25 mm.",
    "Underside: no picture found (maker, shops, reviews, used units, web search, 17 shop searches). Feet, screws, vents and label are unknown; the four feet of 2 mm are an estimate, so every height above the desk carries +-1 mm. Heights against the pods' lowest edge are measured.",
    "Bottom: only the glimpse of MusicRadar's low rear picture shows the rear pods' depth (39.5 +-2.5 mm). The depth of the front pods is taken from them.",
    "Inside: no picture, no service manual, no exploded view, no spare parts found.",
    "Left and right end: no straight picture. Both were laid flat from angled photos (right end from ANGLE, left end from PRESS34): plain grained walls with the joint and the edge of the metal plate, nothing printed or built in.",
    "The top seems to be arched by about 0.5 mm from rear to front (three angled photos, two units). The packet is flat.",
    "Published size: the task list says 350 x 350 x 55 mm; the maker's data in the CDM article say 350 x 275 x 65 mm, 1.8 kg. The measured case is 261.4 mm deep, 276 mm with sockets and gain knob.",
    "Depth of the keys, wells and strips below the plate cannot be seen; the clear floor of the strip (1.2 mm deep) is measured, its thickness is an estimate.",
    "Two runs: the later one prints FX PARAM and FX SELECT instead of SELECT and ACTIVATE and has five more countersunk screws in the plate (between the pads of each deck, between KEYLOCK/SYNC and CUE/PLAY of each deck, one between the HIGH and MID knobs). Built is the launch run, which most pictures show.",
    "Drawing against real units: crossfader screws at x 142.1 and 206.8 (drawn 135.1 and 214.9), longer crossfader scale, light bars of the strips closer together. The photos are used.",
    "The maker's product photo of the rear prints MAIN/CUE at the booth switch; drawing and real units print MASTER/CUE, which is used.",
    "Print and openings are registered differently from unit to unit: on the maker's photo OVER all openings lie 0.4 to 0.6 mm nearer the rear than on the Serato unit and in the drawing.",
    "Overlay for Traktor: outline and window are measured on one photo (+-1.5 mm); its single holes were not measured, they follow the openings of the unit.",
    "Closed to our tool, links kept: Serato quick start guides, zZounds, B&H, Juno, Thomann, Guitar Center, eBay.",
]
P.brief = dict(
    summary="A flat black two-deck controller without jog wheels: two clear touch strips with red light bars, sixteen square pads, white keys and tall knobs with white skirts on a black brushed metal plate; the case floats on four chamfered pods.",
    start_from="pioneer-dj-ddj-sb3 for faders and sockets; the keys, pads, strips and case are new.",
    new_shapes=[
        "Clear sunk tray of the touch strip with 19 x 7 light bars.",
        "Case on four chamfered pods with sockets in the pod faces.",
        "T-shaped metal plate with plastic corner fields.",
        "Tall knob with a white conical skirt.",
        "Wedge cap with cut corners.",
    ],
)
P.play = [
    "PLAY/PAUSE and CUE: transport.",
    "Touch strip: SWIPE = scratch and nudge, DROP = jump in the track; the red bars show the place.",
    "Performance modes: HOT CUES, SLICER, AUTO LOOP, LOOP ROLL give the eight pads their job.",
    "FADER FX: turn to select, push and turn to activate; the channel fader then drives the effect.",
    "SHIFT: second function, printed grey after the slash.",
    "Strip lights also show the beat grid while ADJUST is held (user guide).",
][:5]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
