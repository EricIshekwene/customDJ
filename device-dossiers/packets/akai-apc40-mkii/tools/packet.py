"""Akai Professional APC40 mkII packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py            (needs the private raw folder; see sources.json)
x, y and plan sizes come from the vector drawing on page 4 of the maker's guide (scale set by the published width of 424 mm), heights from
solved cameras and from the straight front and rear pictures. The helper scripts that read them are in tools/helpers/."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "akai-apc40-mkii"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
sin, cos = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))
r2 = lambda L: [[round(float(v), 2) for v in q] for q in L]

# ---- 1. sources ----------------------------------------------------------------------------------------------------------
G = "manual/525143-01U.pdf"
P.source("G2", G, page=2, title="User guide p.2: what is in the box")
P.source(
    "G4", G, page=4, title="User guide p.4: top view drawing with numbers, and what the controls 1 to 10 do", tag="drw", tol=0.1
)
P.source("G5", G, page=5, title="User guide p.5: what the controls 11 to 24 do")
P.source("G6", G, page=6, title="User guide p.6: what the controls 25 to 34 do")
P.source("G27", G, page=27, title="User guide p.27: technical specifications")
P.source(
    "GM",
    url="https://cdn.inmusicbrands.com/akai/attachments/apc40II/APC40%20mkII%20-%20User%20Guide%20-%20v1.0.pdf",
    title="The same user guide on the maker's own server",
    kind="manual",
)
P.source(
    "FIRE5",
    url="https://cdn.inmusicbrands.com/akai/fire/Fire-UserGuide-v1.0.pdf",
    page=5,
    title="User guide of the Akai Fire, p.5, rear view drawing: the same knob cap and the same small and large key from the side",
    kind="manual",
    tag="drw",
    tol=0.1,
)
P.source(
    "FORCE13",
    url="https://cdn.inmusicbrands.com/akai/Force/Force%20-%20User%20Guide%20-%20v3.0.5.pdf",
    page=13,
    title="User guide of the Akai Force, p.13, rear view drawing: the same knob cap from the side, 15.65 mm high",
    kind="manual",
    tag="drw",
    tol=0.15,
)
P.source(
    "FORCE14",
    url="https://cdn.inmusicbrands.com/akai/Force/Force%20-%20User%20Guide%20-%20v3.0.5.pdf",
    page=14,
    title="User guide of the Akai Force, p.14, front view drawing: the same crossfader cap from the side",
    kind="manual",
    tag="drw",
    tol=0.15,
)
BO = "bonedo_Akai_APC40mk2_APCkey25_APCmin_"
P.source(
    "TOP",
    "djworx_APC40mkII_ortho_10x8_media.jpg",
    title="Maker press picture, straight-on top view, 3000 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "TOP2",
    "bopdj_1_3_4.png",
    title="Maker press picture, straight-on top view, faders at other places, 1200 px",
    tag="photo",
    tol=0.5,
)
P.source(
    "TOP3",
    "supabase_Akai_Professional_APC40_mkII_Ableton_Live_Performance_Controller.jpg",
    title="Shop copy of a straight-on top view, 1024 px",
)
P.source(
    "HERO",
    "bonedo_AKAI_APC40_MKII.jpg",
    title="Maker press picture, view from the front right and above, 4000 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "HERO2", "futurecdn_42a17b51048ff87b3c48c2d2f5a89784.jpg", title="Magazine copy of a maker picture, at an angle, 1600 px"
)
P.source(
    "BTOP", BO + "02_mk2top.jpg", title="Magazine photo of the test unit, switched off, from above, 5853 px", tag="photo", tol=0.4
)
P.source(
    "BDET",
    BO + "05_mk2detail.jpg",
    title="Magazine photo of the test unit, lower right corner very close, 7360 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "BBACK",
    BO + "06_back.jpg",
    title="Magazine photo of the test unit from the rear, an APC mini lies on it, 4314 px",
    tag="photo",
    tol=0.4,
)
P.source("BALL", BO + "01_Aufmacher.jpg", title="Magazine photo: this unit with two smaller sisters, 6028 px")
P.source(
    "CL_CAP",
    "djworx_2014-09-14-15.29.01.jpg",
    title="Magazine photo, fader caps, troughs and track keys very close, 2048 px",
    tag="photo",
    tol=0.4,
)
P.source("CL_KEY", "djworx_2014-09-14-15.28.08.jpg", title="Magazine photo, lit keys very close, 2048 px")
P.source("CL_KEY2", "djworx_2014-09-14-15.27.28.jpg", title="Magazine photo, lit keys very close, second one, 2048 px")
S8 = "thedjhookup_Screenshot_2026-12-02_at_8.59."
P.source("REAR", S8 + "19_AM.jpg", title="Shop picture of the maker, straight rear view, 1870 px", tag="photo", tol=0.3)
P.source("FRONT", S8 + "28_AM.jpg", title="Shop picture of the maker, straight front view, 1878 px", tag="photo", tol=0.3)
P.source("ANG", S8 + "08_AM.jpg", title="Shop picture of the maker, at an angle, 1790 px", tag="photo", tol=0.4)
P.source("KNOBS", S8 + "40_AM.jpg", title="Shop picture of the maker, knobs with their lamp bars close up, 2240 px")
MK = "marktplaats_"
P.source(
    "UNDER", MK + "94e82c8b-8528-4d4c-8132-a76bb4ff7695.jpg", title="Used unit, whole underside, 1024 px", tag="photo", tol=0.8
)
P.source("UNDER2", MK + "140e0314-339d-41cb-ab5f-d57f5d4ac317.jpg", title="Another used unit, whole underside, 726 px")
P.source(
    "CORNER_A", MK + "71617525-cf6c-4279-a4fb-6be869c77ee2.jpg", title="Used unit switched off, low view over a corner, 1024 px"
)
P.source(
    "CORNER_B",
    MK + "d00982da-1ecd-4299-801b-e0fab926f265.jpg",
    title="Used unit switched off, low view over another corner, 1024 px",
)
P.source("USED_T", MK + "7d4aeb2b-9979-4abf-b669-84363a7bd9a4.jpg", title="Used unit switched off, from above, 1024 px")
P.source(
    "USED_F", MK + "34bcb341-9217-4ff6-8ce0-2d0f1f42564b.jpg", title="Used unit switched off, from the front and above, 1024 px"
)
P.source("USED_R", MK + "f3d79cfd-2894-4d21-998d-482b2ad25f29.jpg", title="Used unit, rear wall, 1024 px")
P.source("LIT", MK + "e68adbf5-7cb9-4e5d-858e-c07eb127f35c.jpg", title="Used unit switched on, 1600 px")
P.source("LIT2", MK + "85ea69a6-26ad-47e0-9b38-3d6dafe4bd56.jpg", title="Used unit, 1600 px")
BC = "bigcommerce_"
P.source("SP_CAP", BC + "MPCBSKN__20989.1776223069.jpg", title="Spare part shop: fader cap MPCBSKN", tag="photo")
P.source("SP_POT", BC + "1AVRS10304533__59976.1565952617.jpg", title="Spare part shop: slide pot 1AVRS10304533", tag="photo")
P.source("SP_KNOB", BC + "1APT15106150__99635.1504212962.webp", title="Spare part shop: knob 1APT15106150", tag="photo")
P.source(
    "SP_MAIN",
    BC + "1ATWPC13A00101__04009.1463157692.webp",
    title="Spare part shop: main board 1ATWPC13A00101 with USB, footswitch jack and power switch",
    tag="photo",
)
P.source(
    "SP_TOP",
    BC + "1ATWPC13A00201__29297.1452537951.webp",
    title="Spare part shop: top board 1ATWPC13A00201 with every key, encoder and slide pot",
    tag="photo",
)
P.source(
    "SP_KEY", BC + "1APT1110685__94190.1426535804.webp", title="Spare part shop: function key, clear, 1APT1110685", tag="photo"
)
P.source("SP_ENC", BC + "1A0-09-0044__13284.1797347964.webp", title="Spare part shop: encoder 1A0-09-0044", tag="photo")
P.source(
    "SP_CUR", BC + "1APT151063901_2__43364.1797342156.webp", title="Spare part shop: cursor key unit 1APT151063901", tag="photo"
)
P.source(
    "SP_RING",
    BC + "yhst-10250485400913_2270_5774107__91983.1392394496.webp",
    title="Spare part shop: ring of 15 light guides round a knob",
    tag="photo",
)

T4 = lambda v, how, tol=0.1: drw(v, "G4", how, tol)  # read off the top drawing
F5 = lambda v, how, tol=0.1: drw(v, "FIRE5", how, tol)  # the same moulding drawn from the side in the guide of the Fire
R = lambda v, how, tol=0.4: photo(v, "REAR", how, tol)
RF = lambda v, how, tol=0.3: photo(v, "REAR+FRONT", how, tol)
CAMS = "HERO+BDET"
C = lambda v, how, tol=0.4: photo(v, CAMS, how, tol)  # heights from solved cameras

# ---- 2. body -------------------------------------------------------------------------------------------------------------
W = pub(424, "G27", "16.7 in; the scale of the drawing is set by it")
D = T4(253.0, "outline of the drawing at 424 mm width; 9.96 in, the guide prints 10.0 in = 25.4 cm", 0.5)
FOOT = RF(3.2, "sole to flat underside: 3.2 to 3.3 on both straight pictures", 0.3)
SHELL = RF(26.5, "flat underside to top face: 26.2 to 26.7 on both straight pictures", 0.4)
H = FOOT + SHELL  # desk to top face, 29.7
JOINT = RF(12.0, "lower edge of the black wall, 17.7 below the top face (17.5 to 17.9)", 0.3)
KNOB_H = photo(
    15.65,
    "BDET+HERO+REAR",
    "top face to the flat top of a knob: free fits give 15.6 (BDET), 15.2 to 15.6 (HERO), about 15.4 (REAR) and 15.7 to 16.2 (BBACK); the same cap is 15.65 high in the guide of the Force",
    0.4,
)
CLIP_H = C(
    2.6,
    "key top: the far edge of the key against its place on the drawing gives 2.55 (HERO, 24 keys) and 2.7 (BDET, 16 keys)",
    0.3,
)
TRACK_H = C(1.8, "key top: 32 printed signs read 1.75 +-0.2 on HERO, three read 1.9 to 2.45 on BDET", 0.25)
STOP_H = C(0.1, "key top, nearly level with the top face: 0.0 (HERO, 9 keys), 0.3 (BDET, 5 keys)", 0.3)
SEL_H = C(2.0, "key top: 2.0 on both cameras", 0.3)
CAP_TOP = photo(
    10.5,
    "HERO+FRONT",
    "top of the fader cap over the top face: 10.6 and 10.1 (HERO, both ends of the white line), 10.3 (FRONT)",
    0.4,
)
TR = photo(
    3.6, "HERO+BDET", "floor of the fader troughs below the top face: 3.1 to 3.7 (HERO, floor edge and slit), 3.9 (BDET)", 0.5
)
FEET = [
    (n, x, y)
    for n, x, y in (
        ("rear_left", 25, 25.5),
        ("rear_middle", 211.7, 25.5),
        ("rear_right", 398, 25.5),
        ("front_left", 25, 227.7),
        ("front_middle", 211.7, 227.7),
        ("front_right", 398, 227.7),
    )
]
SCREWS = [
    (263.7, 13.4),
    (408.8, 13.6),
    (38.2, 36.6),
    (133.6, 36.3),
    (409.2, 79.4),
    (38.0, 85.3),
    (198.1, 134.3),
    (21.6, 165.8),
    (384.1, 174.9),
    (12.2, 236.8),
    (101.9, 236.6),
    (197.9, 236.8),
    (302.9, 236.9),
    (410.6, 236.2),
]
BAND_H = photo(2.5, "BBACK+FRONT", "upright red band under the joint: 2.4 on the front picture, about 3 from the rear", 0.6)
TAB_Z = R(7.9, "lower edge of the black wall behind the sockets, 4.1 lower than elsewhere", 0.4)
STOP_D = est(2.0, "the walls of the recess are seen as a dark ring; its floor could not be read", 1.0)
CUR_H = C(1.6, "flat outer part of the cursor keys: signs and rear edges read 1.3 to 1.4 (HERO) and 1.3 to 2.0 (BDET)", 0.5)
CUR_DROP = C(2.0, "the middle lies this much below the outer part", 0.7)
CAP_GAP = 0.5
XF_TOP = C(16.3, "top of the crossfader cap over the top face: 16.0 (HERO), 15.5 to 17.2 (BDET)", 0.6)
RB = lambda v, how, tol=0.4: photo(v, "REAR+BBACK", how, tol)
USB, JACK = (RB(300.7, "middle of the shell: 300.5 and 300.8", 0.4), RB(17.3, "middle of the shell: 17.4 and 17.2", 0.4)), (
    T4(278.1, "middle of the ring that stands out at the rear, x 273.5 to 282.7; both rear photos read 278.3"),
    RB(18.4, "middle of the ring: 18.4 and 18.5", 0.4),
)
PWR, LOCK = (RB(324.2, "middle of the cap: 324.3 and 324.05", 0.4), RB(17.4, "middle of the cap, the same on both", 0.4)), (
    RB(343.4, "middle of the slot: 343.6 and 343.2", 0.5),
    RB(17.5, "middle of the slot, the same on both", 0.4),
)
LOCK_W, LOCK_H, DISH, PWR_OUT = (
    RB(2.6, "dark slot: 2.8 and 2.5", 0.3),
    RB(7.4, "dark slot: 7.4 and 7.5", 0.4),
    RB(12.4, "round hole: 12.0 to 12.3 and 12.5", 0.4),
    photo(0.5, "BBACK", "the cap looks about level with the wall", 0.8),
)
USB_TXT, FS_TXT = [297.9, 24.6, 303.1, 26.7], [276.8, 24.6, 279.9, 26.7]
GAPS = [
    "Left and right end: looked for a straight picture of both ends at the maker, in shops, magazines and listings; none was found. Angled photos (CORNER_A, CORNER_B, HERO) show plain walls without openings.",
    "Inside: no teardown, service manual or picture of the opened unit was found. The parts shop shows both boards, the slide pot and the encoder by themselves (see the spare parts); their places, the ribs, posts and wall thickness are not known, so they are no pieces here.",
    "Depth: the guide prints 25.4 cm (10.0 in); its own drawing measures 253.0 mm (9.96 in) at the published width, and so do three straight pictures (253.6 to 254.1). The drawing is used.",
    "The production unit differs from the drawing and the press pictures in small things: the ends of the fader troughs slope over about 4 mm in place of 3. The real unit is used. The arrows on the left and right cursor key are taller and narrower on the press picture HERO; the real unit agrees with the drawing, which is used.",
    "Bevel round the top face: the drawing gives 2.25 mm from the outline to its inner line, the close photo 2.6 to 2.7; its height of 2.3 mm is read on the outline of the corners in the straight front and rear pictures (about 4 px per mm).",
    "Height of the knobs: three cameras and the rear picture read 15.2 to 16.2 mm; the 15.65 of the same cap in the guide of the Force is used. The whole height is then 45.35 mm against 46 published (1.8 in = 45.7). The crossfader cap reaches a little higher, 46.0 mm, but its height is known to 0.6 mm only.",
    "Depth of the stop key recesses, of the knob recesses, the engraved marks, the screw wells and foot seats is estimated: black on black or hidden.",
    "The small and large function keys are taken from the side drawing of the Fire; on this unit their height is only checked roughly (0.8 to 1.4 mm at the rear edge).",
    "The year 2014 comes from the folder name of the review photos.",
    "Colours were judged by eye on the pictures named with each piece; they are not read from patches.",
]
P.identity = dict(
    brand="Akai Professional",
    model="APC40 mkII",
    maker="inMusic Brands",
    category="pad-controller",
    decks=0,
    mixer_channels=0,
    made_for="the music program Ableton Live",
    colours=["black over red"],
    status="still sold by shops in December 2026",
    year_released=tp(2014, "BTOP", "year of the review folder that carries the photos"),
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=T4(8.0, "plan corner: the straight edges end 8.04 before the corner", 0.2),
    published=dict(
        width_mm=W,
        depth_mm=pub(254, "G27", "10.0 in; the drawing measures 253.0 = 9.96 in, both round to the same figure"),
        height_mm=pub(46, "G27", "1.8 in; desk to the top of the knobs, feet included"),
        weight_kg=pub(1.8, "G27", "3.97 lb"),
    ),
    measured=dict(
        flat_underside_above_desk_mm=FOOT,
        black_wall_lower_edge_above_desk_mm=JOINT,
        knob_top_above_desk_mm=H + KNOB_H,
        fader_trough_floor_below_top_mm=TR,
        top_edge_bevel_w_mm=T4(2.25, "from the outline to the inner line of the top face", 0.4),
        top_edge_bevel_h_mm=photo(2.3, "FRONT+REAR", "outline of the corner", 0.4),
    ),
    feet=dict(
        count=6,
        dia_mm=11.3,
        centres_mm=[[x, y] for _, x, y in FEET],
        note="read on the photo of the underside, laid flat, +-0.8 mm",
    ),
    engine=dict(
        body_color="#161617",
        face_color="#19191b",
        top_color="#19191b",
        legend_color="#e6e8ec",
        legend_dim_color="#17181a",
        top_roughness=0.55,
        top_metalness=0.0,
        lower_case_color="#c5161d",
        edge_round_mm=2.25,
    ),
)
P.materials = [
    dict(
        part="upper half",
        material="ABS (est)",
        finish="satin black, very fine even grain; front, sides and top share it",
        color="#19191b",
        src="BDET",
        note="colour judged by eye",
    ),
    dict(
        part="lower half",
        material="ABS (est)",
        finish="satin red, coloured through; fine grain on the underside",
        color="#c5161d",
        src="BBACK",
    ),
    dict(
        part="clip, scene, select, stop and record keys",
        material="translucent plastic or silicone (est)",
        finish="matt milky white",
        color="#c9ced2",
        src="BTOP",
    ),
    dict(
        part="small function keys",
        material="clear smoky plastic (est)",
        finish="satin, blue-grey when off",
        color="#8f9da3",
        src="BDET",
    ),
]
P.specs = dict(
    power="over USB, no other supply",
    knobs="16 endless knobs with 15 lamps each, cue level and tempo knob without lamps",
    keys="40 clip keys and 5 scene keys in any colour, 9 stop keys, 9 track select keys, 32 track keys, 19 function keys, 4 cursor keys",
    faders="9 upright faders and 1 crossfader, 45 mm travel",
    weight_kg=1.8,
    in_the_box="APC40 mkII, USB cable, software card, user guide, safety booklet",
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="6.35 mm jack for a foot switch", count=1),
    dict(panel="rear", what="power push button", count=1),
    dict(panel="rear", what="security lock slot", count=1),
]
P.check("depth of the drawn outline, with the scale set by the width of 424 mm", T4(253.01, "outer line"), 254, "G27", 0.6)
P.check("height, desk to knob top", H + KNOB_H, 46, "G27", 1.5)
P.check("travel of a fader: distance of the first and last engraved mark", T4(45.18, "y 192.52 to 237.70"), 45, "G27", 1.0)
P.check("travel of the crossfader: distance of both printed end lines", T4(45.12, "x 347.24 to 392.36"), 45, "G27", 1.0)
P.check(
    "height of the crossfader cap over the top face against the drawing in the guide of the Force", XF_TOP, 17.05, "FORCE14", 5
)
P.check(
    "knob cap: height read with cameras against the drawing in the guide of the Force",
    photo(15.5, "BDET+HERO+REAR+BBACK", "mean of 15.6, 15.4, 15.4 and 15.9; the piece uses the drawn 15.65"),
    15.65,
    "FORCE13",
    2.5,
)

# ---- 3. pieces -----------------------------------------------------------------------------------------------------------
WHITE, BLACK, RED, FACE, HOLE = "#e6e8ec", "#0c0c0d", "#c5161d", "#19191b", "#050506"


def bodies(id, solids, assumed=(), **k):
    """the piece as bodies in the words of SHAPES.md; assumed: numbers in them that nobody measured, they only give the model a depth"""
    f = P.parts[id]["profile"] = P.parts[id]["profile"] or dict(kind="solids", c="drw", src="G4", tol=0.15)
    f.update(solids=solids, **k)
    if assumed:
        f["assumed"] = list(assumed)


flip = lambda L: [[-a, b] for a, b in L[::-1]]
w2, d2 = 212.0, float(D) / 2
cx, cy = lambda x: round(float(x) - w2, 3), lambda y: round(float(y) - d2, 3)
h, jt, ft = float(H), float(JOINT), float(FOOT)
BAND = float(BAND_H)
lt = jt - 0.3  # upper edge of the red half
ZT = float(TAB_Z)  # lower edge of the black wall round the sockets

P.part(
    "lower_case",
    "Lower half of the case, red",
    "chassis",
    dict(w=RF(423.4, "red band, about 0.3 mm inside the black wall", 0.5), d=RF(252.4, "as the width", 0.7), h=JOINT - FOOT),
    dims=dict(
        band_h=BAND_H,
        slope_run=photo(7.3, "UNDER", "the flat underside starts this far inside the outline on all four sides", 0.8),
        slope_rise=JOINT - FOOT - BAND_H,
        corner_r=T4(8.0, "plan corner", 0.3),
        tab_x0=T4(268.1, "lower end of the left slope of the tab", 0.4),
        tab_x1=T4(350.8, "lower end of the right slope of the tab", 0.4),
        tab_front_edge=photo(2.2, "UNDER", "the underside runs on to 2.2 mm behind the rear wall between x 264.7 and 349.9", 0.8),
        foot_recess_dia=photo(13.4, "UNDER", "round seat of a foot", 0.7),
        foot_recess_rim_dia=photo(14.8, "UNDER", "light rim round the seat", 0.7),
        foot_recess_depth=est(0.8, "the rim throws a thin shadow only", 0.5),
        screw_well_dia=photo(7.2, "UNDER", "14 round wells", 0.7),
        screw_well_depth=est(6, "dark wells; the screw heads are seen deep inside", 3),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=RED,
    finish="satin, coloured through",
    detail=[
        "Seen from the side a red line shows under the black half: a short upright band, then the case turns in at about 45 degrees to the flat underside.",
        "At the rear, behind the sockets, the red half runs straight down instead: a tab 82.7 mm wide with sloped shoulders; there the black wall reaches 4.1 mm further down.",
        "The flat underside carries six feet in round seats, 14 screw wells and three labels. It has no vents and no handle.",
    ],
    refs=[
        ("UNDER", "the whole underside"),
        ("UNDER2", "the underside of another unit: same screws, feet and labels"),
        ("BBACK", "red band, slope and tab at the rear"),
        ("REAR", "straight on: band and tab"),
        ("FRONT", "straight on: band and slope"),
        ("CORNER_A", "slope at a corner"),
    ],
    build=[
        "Rounded rectangle 423.4 x 252.4 mm, corner radius 8, upright for the band.",
        "Turn the sides in at about 45 degrees down to the flat underside at z 3.2.",
        "Add the tab under the sockets.",
        "Six round seats for the feet, 14 screw wells, three label beds.",
    ],
    unknown=["wall thickness", "ribs and posts inside", "depth of the screw wells"],
)
WELL = lambda x, y: dict(cyl=[7.2, 7.0], at=[cx(x), cy(y), round(ft - 1, 2)], cut=True)
SEAT = lambda x, y: dict(
    rz=r2([[0, ft - 0.5], [7.4, ft - 0.5], [7.4, ft], [6.7, ft + 0.4], [6.7, ft + 0.8], [0, ft + 0.8]]),
    at=[cx(x), cy(y), 0],
    cut=True,
)
TABX = [[262.19, lt], [268.1, ZT - 0.3], [350.75, ZT - 0.3], [356.66, lt]]
bodies(
    "lower_case",
    [
        dict(
            inset=r2([[7.3, ft], [7.0, ft + 0.15], [0.35, lt - BAND], [0.3, lt - BAND + 0.3], [0.3, lt]]), w=424, d=2 * d2, r=8.0
        ),
        dict(
            side=r2(
                [
                    [-d2 + 2.2, ft],
                    [-d2 + 0.5, ft + 0.9],
                    [-d2 + 0.1, ft + 2.2],
                    [-d2 + 0.1, ZT - 0.3],
                    [-d2 + 9, ZT - 0.3],
                    [-d2 + 9, ft + 0.02],
                    [-d2 + 7.1, ft + 0.02],
                    [-d2 + 7.0, ft],
                ]
            ),
            w=90.2,
            at=[cx(307.3), 0, 0],
        ),
        dict(
            pts=r2(
                [[cx(TABX[0][0]), jt + 1], [cx(TABX[0][0]), jt - 0.3]]
                + [[cx(x), z] for x, z in TABX[1:3]]
                + [[cx(TABX[3][0]), jt - 0.3], [cx(TABX[3][0]), jt + 1]]
            ),
            d=14,
            at=[0, -d2, 0],
            cut=True,
        ),
    ]
    + [SEAT(x, y) for _, x, y in FEET]
    + [WELL(x, y) for x, y in SCREWS],
    ["depth of the seats 0.8", "depth of the screw wells 6", "the joint is drawn as a 0.3 mm line"],
    what="heights from the desk, x and y from the middle of the unit: the case, the tab at the rear, the room for the black apron, six seats and 14 wells cut from below",
    section_xz=r2([[7.3, ft], [7.0, ft + 0.15], [0.35, lt - BAND], [0.3, lt - BAND + 0.3], [0.3, lt]]),
)

USBX, USBZ, JX, JZ, PWX, PWZ, LKX, LKZ = (float(v) for v in (USB[0], USB[1], JACK[0], JACK[1], PWR[0], PWR[1], LOCK[0], LOCK[1]))
P.part(
    "upper_walls",
    "Upper half of the case, black: the four walls and the bevelled top edge",
    "chassis",
    dict(w=W, d=D, h=H - JOINT),
    dims=dict(
        corner_r=T4(8.0, "plan corner", 0.2),
        bevel_w=T4(
            2.25,
            "widest outline to the edge of the flat top face, in plan; 2.6 to 2.7 on BDET, the wall lean of 0.35 is part of it",
            0.4,
        ),
        bevel_h=photo(
            2.3,
            "FRONT+REAR",
            "flat bevel of about 45 degrees: its lower edge lies this far under the top face, read on the outline of the corner",
            0.4,
        ),
        wall_lean=photo(
            0.35,
            "FRONT+REAR",
            "the wall stands this much further out at the joint than at the bevel: 0.37, 0.42, 0.37 and 0.16 at the four outlines",
            0.2,
        ),
        wall_thickness=est(2.0, "usual wall of a moulded case", 0.7),
        apron_z=TAB_Z,
        apron_x0=T4(268.1, "lower corner of the apron", 0.4),
        apron_x1=T4(350.8, "lower corner of the apron", 0.4),
        apron_top_x0=T4(262.2, "upper corner of the apron", 0.4),
        apron_top_x1=T4(356.7, "upper corner of the apron", 0.4),
        usb_cutout_w=R(12.8, "opening", 0.5),
        usb_cutout_h=R(11.2, "opening", 0.5),
        lock_slot_w=LOCK_W,
        lock_slot_h=LOCK_H,
        power_dish_dia=DISH,
        jack_hole_dia=R(9.4, "round the nut", 0.6),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#161617",
    finish="satin black, very fine even grain",
    detail=[
        "In the real unit one moulding with top_cover: the line where both bodies meet, just inside the bevel, must not show.",
        "The upper edge is a flat bevel, about 2 mm wide and 2.3 mm high, with two crisp lines; it runs round all four corners and catches the light as a grey band.",
        "No screw, vent or seam is visible on the top, front or ends.",
        "The front wall carries two groups of silver-white lettering: maker name at the left, partner name at the right (leave both blank).",
        "The rear wall carries, seen from the rear, from left to right: partner name, lock slot, power button, USB, foot switch jack, maker and model name.",
        "Behind the sockets the wall reaches further down as an apron with sloped ends.",
    ],
    refs=[
        ("G4", "plan"),
        ("REAR", "rear wall, straight on"),
        ("BBACK", "rear wall of a real unit"),
        ("FRONT", "front wall, straight on"),
        ("HERO", "front right corner and bevel"),
        ("CORNER_A", "corner of a real unit"),
        ("CORNER_B", "another corner"),
    ],
    build=[
        "Rounded rectangle 424 x 253 mm, corner radius 8, from the joint up.",
        "Lean the walls in by 0.35 mm up to 2.3 mm under the top, then a flat bevel to 2.25 mm inside the outline. Keep both lines crisp (radius 0.2 at most, est).",
        "Open below; hollow with 2 mm walls.",
        "Add the apron at the rear.",
        "Cut the USB opening, the jack hole, the round dish of the power button and the lock slot.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside"],
)
EDGE = [[0.35, h - 2.3], [2.25, h - 0.02]]
APR = [[262.19, jt + 0.01], [268.1, ZT], [350.75, ZT], [356.66, jt + 0.01], [356.66, jt + 1], [262.19, jt + 1]]
bodies(
    "upper_walls",
    [
        dict(inset=r2([[0, jt]] + EDGE), w=424, d=2 * d2, r=8.0),
        dict(pts=r2([cx(x), z] for x, z in APR), d=2.0, at=[0, round(-d2 + 1.0, 3), 0]),
        dict(box=[420, 2 * d2 - 4, round(h - 4 - jt + 1, 2)], r=6.0, at=[0, 0, round(jt - 1, 2)], cut=True),
        dict(box=[416, 2 * d2 - 8, 40], r=4.0, at=[0, 0, round(jt - 1, 2)], cut=True),
        dict(box=[12.8, 11.2, 8], r=0.4, at=[cx(USBX), round(-d2 + 4, 3), USBZ], axis=[0, -1, 0], cut=True),
        dict(cyl=[9.4, 8], at=[cx(JX), round(-d2 + 4, 3), JZ], axis=[0, -1, 0], cut=True),
        dict(cyl=[float(DISH), 8], at=[cx(PWX), round(-d2 + 4, 3), PWZ], axis=[0, -1, 0], cut=True),
        dict(box=[float(LOCK_W), float(LOCK_H), 8], r=0.5, at=[cx(LKX), round(-d2 + 4, 3), LKZ], axis=[0, -1, 0], cut=True),
    ],
    ["wall thickness 2.0"],
    what="heights from the desk, x and y from the middle of the unit: the walls with their bevel and the apron, hollowed; then the openings of the rear wall",
)

P.part(
    "top_cover",
    "Top face of the upper case (flat part, one moulding with upper_walls)",
    "plate",
    dict(
        w=T4(419.5, "flat part between the bevels"),
        d=T4(248.5, "flat part between the bevels"),
        h=est(2.0, "usual wall of a moulded case", 0.7),
    ),
    dims=dict(
        corner_r=T4(5.75, "inner line of the bevel", 0.3),
        mark_groove_w=T4(0.5, "three engraved marks beside every fader"),
        mark_groove_depth=est(0.3, "a fine step seen on the close photo", 0.2),
        logo_relief=est(0.3, "raised black letters, seen as thin shadows only", 0.2),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=FACE,
    finish="satin black, very fine even grain; white silk-screen print",
    detail=[
        "One opening for each key, lamp and knob, nine troughs for the faders and a slot for the crossfader.",
        "Three marks are engraved beside every fader, at the top, near the top and at the bottom of its travel: black on black, seen only by their shadow.",
        "Right of the master fader the maker name is moulded in low relief, black on black: leave it blank.",
        "In the real unit it runs over the bevel into the walls without a line.",
    ],
    refs=[
        ("G4", "outline, openings, marks and print"),
        ("BDET", "natural finish and print very close"),
        ("TOP", "straight on"),
        ("CL_CAP", "engraved marks and troughs very close"),
        ("BTOP", "real unit from above"),
    ],
    build=[
        "Flat plate, flush in upper_walls and joined with them.",
        "Cut one opening per control from assembly.json.",
        "Engrave the marks (recess entries of the printed layer).",
        "Print the white lettering.",
    ],
    unknown=["thickness", "depth of the marks"],
)
bodies("top_cover", [dict(box=[419.5, round(2 * d2 - 4.5, 2), 2.0], r=5.75)], ["thickness 2.0"])

P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=photo(11.3, "UNDER", "as the foot of the Fire, 11.35 mm; reads 11 to 12 here", 0.7), h=FOOT),
    dims=dict(sole_dia=photo(10.0, "UNDER", "flat sole", 0.8), edge_r=est(0.6, "round lower edge, as on the Fire", 0.4)),
    profile=dict(
        kind="turned",
        what="heights from the desk; the root sits in the seat of the lower half",
        solids=[dict(rz=[[0, 0], [4.7, 0], [5.0, 0.15], [5.2, 0.65], [5.65, 3.2], [5.65, 3.9], [0, 3.9]])],
        assumed=["the root reaches 0.7 into its seat"],
        c="photo",
        src="UNDER",
        tol=0.6,
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#121213",
    finish="matt black",
    detail=[
        "A short cone with a round lower edge in a round seat; no screw is visible in it.",
        "Six of them: three along the rear, three along the front.",
    ],
    refs=[
        ("UNDER", "all six feet from below"),
        ("UNDER2", "another unit"),
        ("FRONT", "three feet from the front"),
        ("REAR", "three feet from the rear"),
    ],
    build=["Revolve the profile.", "Place it in the seats of the lower half."],
    unknown=["depth of the seat", "how it is fixed"],
)
P.part(
    "case_screw",
    "Case screw in its well",
    "screw",
    dict(dia=photo(4.8, "UNDER", "dark cross head seen in the well", 1.0), h=est(2.0, "usual pan head", 0.6)),
    dims=dict(well_dia=photo(7.2, "UNDER", "round wells in the underside", 0.7)),
    look=dict(type="screw"),
    material="black steel (est)",
    colour="#17171a",
    finish="black",
    detail=["14 of them hold both halves together. Their heads lie deep in the wells."],
    refs=[("UNDER", "all 14 wells"), ("UNDER2", "the same 14 on another unit")],
    build=["Pan head with a cross recess, deep in its well."],
    unknown=["length", "kind of cross recess"],
)
bodies(
    "case_screw",
    [
        dict(rz=[[0, 0], [2.4, 0], [2.4, 1.2], [1.8, 1.8], [0, 2.0]]),
        dict(box=[0.9, 2.8, 2], r=0.3, at=[0, 0, 1.0], cut=True),
        dict(box=[2.8, 0.9, 2], r=0.3, at=[0, 0, 1.0], cut=True),
    ],
    ["height of the head", "size of the cross"],
    c="photo",
    src="UNDER",
    tol=1,
)


def label(id, name, w, d, colour, finish, detail, tol=0.9):
    P.part(
        id,
        name,
        "label",
        dict(
            w=photo(w, "UNDER", "label laid flat", tol),
            d=photo(d, "UNDER", "label laid flat", tol),
            h=est(0.1, "thin foil or paper", 0.05),
        ),
        dims=dict(corner_r=est(0.8, "small round corners, too soft on the photo to read", 0.6)),
        look=dict(type="label"),
        material="printed foil or paper (est)",
        colour=colour,
        finish=finish,
        detail=detail,
        refs=[("UNDER", "all three labels"), ("UNDER2", "the same labels on another unit")],
        build=[
            "Flat label with small round corners. Print only neutral text blocks: no maker mark, no approval marks, no serial number."
        ],
    )


label(
    "label_barcode",
    "Bar code and serial number label",
    69.5,
    15.1,
    "#e9e9e6",
    "white, black print",
    ["White label, 70 x 15 mm, with a bar code and small black print. Use a made-up bar pattern."],
)
label(
    "label_rating",
    "Maker and caution label",
    74.7,
    49.6,
    "#aab4bf",
    "silver-grey foil, dark print",
    ["Silver-grey foil, 75 x 50 mm, with fine print and approval marks. Leave maker mark and approval marks blank."],
)
label(
    "label_small",
    "Small black label",
    24.9,
    14.5,
    "#1a1a1c",
    "black, white print",
    ["Small black label, 25 x 14.5 mm, with fine white print."],
)


# ---- lit keys: flat tiles with a soft edge
def tile(
    id,
    name,
    opening,
    foot,
    top_h,
    edge,
    colour,
    finish,
    light,
    refs,
    detail,
    extra=(),
    dims=None,
    look=None,
    kind="button",
    deep=3.0,
    low=0.0,
):
    """opening and foot: w, d, corner radius from the drawing; edge: how far the soft edge reaches inward and down"""
    (ow, od, orr), (fw, fd, fr) = opening, foot
    th = float(top_h)
    P.part(
        id,
        name,
        kind,
        dict(w=T4(fw, "outline of the key"), d=T4(fd, "outline of the key"), h=top_h, corner_r=T4(fr, "outline of the key", 0.2)),
        dims=dict(
            opening_w=T4(ow, "opening in the top"),
            opening_d=T4(od, "opening in the top"),
            opening_corner_r=T4(orr, "opening in the top"),
            soft_edge=photo(edge, "BDET+CL_KEY", "bright line along the upper edge", 0.3),
            **(dims or {}),
        ),
        look=dict(dict(type="button", style="rect", photo_color=colour, cap_color=colour, hole=dict(w=ow, d=od)), **(look or {})),
        material="translucent plastic or silicone (est)",
        colour=f"{colour} off",
        finish=finish,
        light=light,
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "short soft click, not measured", 0.4)),
        detail=detail,
        refs=refs,
        build=[
            "Rounded box with the outline of the key, upright walls.",
            "Soften the upper edge.",
            "Opening in the cover 0.5 mm larger on every side.",
        ],
        unknown=["switch under it", "shape below the cover"],
    )
    e = edge
    bodies(
        id,
        [dict(inset=r2([[0, -deep], [0, th - e], [0.3 * e, th - 0.3 * e], [e, th]]), w=fw, d=fd, r=fr)] + list(extra),
        [f"reaches {deep:g} below the top face"],
    )


MILK, SMOKE = "#c9ced2", "#8f9da3"
RGB = dict(
    colour="RGB",
    where="the whole key glows evenly, a little stronger in the middle; the side walls carry the pure colour",
    source="HERO",
)
tile(
    "key_clip",
    "Clip launch key",
    (28.57, 11.48, 1.73),
    (27.53, 10.44, 1.2),
    CLIP_H,
    0.7,
    MILK,
    "matt milky white, soft edges",
    RGB,
    [
        ("G4", "plan"),
        ("BTOP", "real unit, off"),
        ("CL_KEY", "lit, very close"),
        ("CL_KEY2", "lit, very close"),
        ("TOP", "lit, straight on"),
        ("HERO", "lit, at an angle"),
        ("CORNER_A", "off, low view"),
    ],
    [
        "Off, it is milky white. Lit, the top is pale and the walls and the rim of the opening take the full colour.",
        "The top is flat and level, all 40 are alike.",
    ],
    dims=dict(pitch_x=T4(32.15, "centre to centre"), pitch_y=T4(15.39, "centre to centre")),
)
tile(
    "key_scene",
    "Scene launch key",
    (18.02, 11.48, 1.73),
    (16.98, 10.44, 1.2),
    CLIP_H,
    0.7,
    MILK,
    "matt milky white, soft edges",
    RGB,
    [("G4", "plan"), ("BTOP", "real unit, off"), ("TOP", "lit, straight on"), ("HERO", "lit, at an angle")],
    ["The same key as a clip key, only narrower."],
)
ORA = dict(colour="#ff5a3c", where="the whole key", states=["orange-red", "off"], source="HERO")
tile(
    "key_select",
    "Track select key",
    (28.57, 10.48, 1.73),
    (27.53, 9.44, 1.2),
    SEL_H,
    0.7,
    MILK,
    "matt milky white, soft edges",
    ORA,
    [("G4", "plan"), ("BTOP", "real unit, off"), ("TOP", "lit, straight on"), ("HERO", "lit, at an angle")],
    ["Like a clip key, 1 mm less deep.", "A thin white line joins the keys of the row, see the print."],
)
tile(
    "key_select_master",
    "Master select key",
    (18.02, 10.48, 1.73),
    (16.98, 9.44, 1.2),
    SEL_H,
    0.7,
    MILK,
    "matt milky white, soft edges",
    ORA,
    [("G4", "plan"), ("BTOP", "real unit, off"), ("HERO", "lit, at an angle")],
    ["Narrow select key at the end of the row."],
)
tile(
    "key_stop",
    "Clip stop key",
    (17.93, 11.40, 1.7),
    (16.98, 10.44, 1.2),
    STOP_H,
    0.6,
    MILK,
    "matt milky white, soft edges",
    dict(colour="#ff8a2a", where="the whole key", states=["orange (est, the guide names no colour)", "off"], source="HERO"),
    [("G4", "plan"), ("BTOP", "real unit, off"), ("TOP", "off, straight on"), ("HERO", "at an angle, in its recess")],
    [
        "Stands in a sunk rounded recess, so it cannot be hit by mistake: its top is about level with the cover, 2.5 mm lower than the clip keys."
    ],
)
P.parts["key_stop"]["dims"].pop("opening_w"), P.parts["key_stop"]["dims"].pop("opening_d"), P.parts["key_stop"]["dims"].pop(
    "opening_corner_r"
)
P.parts["key_stop"]["dims"].update(
    hole_w=T4(17.93, "hole in the floor of the recess"), hole_d=T4(11.40, "hole in the floor of the recess")
)
P.part(
    "stop_recess",
    "Sunk recess round a clip stop key (part of the top moulding)",
    "ring",
    dict(w=T4(21.16, "upper edge"), d=T4(14.62, "upper edge"), h=STOP_D, corner_r=T4(3.3, "upper edge", 0.2)),
    dims=dict(
        opening_w=T4(21.16, "upper edge"),
        opening_d=T4(14.62, "upper edge"),
        opening_corner_r=T4(3.3, "upper edge", 0.2),
        hole_w=T4(17.93, "hole for the key"),
        hole_d=T4(11.40, "hole for the key"),
        hole_r=T4(1.7, "hole for the key", 0.2),
    ),
    look=dict(type="ring"),
    material="part of the upper case",
    colour="#101011",
    finish="as the cover, looks nearly black",
    detail=[
        "A level floor below the top face, all round the key, with upright walls and round corners.",
        "Listed by itself only so that it is not forgotten: there is no joint.",
    ],
    refs=[("G4", "plan"), ("HERO", "at an angle: wall and floor"), ("TOP", "straight on"), ("BTOP", "real unit")],
    build=["Sink the outline into the cover, cut the hole for the key in its floor."],
    unknown=["how the key is guided"],
)
RO, RI = [[a, b] for a, b in ((0, 0),)], None


def rr(w, d, r, n=6):
    """outline of a rounded rectangle round 0, 0"""
    return r2(
        [sx * (w / 2 - r) + r * cos(a0 + 90 * k / n), sy * (d / 2 - r) + r * sin(a0 + 90 * k / n)]
        for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for k in range(n + 1)
    )


sd = float(STOP_D)
bodies(
    "stop_recess",
    [
        dict(xy=rr(21.16, 14.62, 3.3), holes=[rr(17.93, 11.40, 1.7)], h=0.3),
        dict(xy=rr(21.9, 15.36, 3.6), holes=[rr(21.16, 14.62, 3.3)], h=sd - 0.02),
    ],
    ["the walls are upright"],
)


# ---- track keys: printed dark field on a clear key
def track(id, name, field, colour, light, detail, refs, look=None):
    th = float(TRACK_H)
    tile(
        id,
        name,
        (12.49, 10.48, 1.73),
        (11.45, 9.43, 1.2),
        TRACK_H,
        0.5,
        colour,
        "matt, clear walls, dark printed face",
        light,
        refs,
        detail,
        extra=field,
        look=look,
        dims=dict(
            **(
                {}
                if id == "key_arm"
                else dict(
                    field_w=T4(9.74, "dark printed field"),
                    field_d=T4(7.91, "dark printed field"),
                    field_r=T4(0.71, "dark printed field"),
                )
            )
        ),
    )


FIELD = [dict(box=[9.74, 7.91, 0.04], r=0.71, at=[0, 0.05, float(TRACK_H) - 0.01], colour="#1b1c1e")]
REFT = [
    ("G4", "plan with field and sign"),
    ("CL_CAP", "very close, at an angle: clear walls, printed face"),
    ("BTOP", "real unit, off"),
    ("TOP", "lit, straight on"),
]
track(
    "key_number",
    "Track on key with its number",
    FIELD,
    "#a9b1b6",
    dict(colour="#ff5a3c", where="the clear frame, the walls and the number", states=["orange-red", "off"], source="TOP"),
    ["A dark field covers the top; a frame 0.8 mm wide round it and the number stay clear and glow."],
    REFT,
)
track(
    "key_ab",
    "Crossfade key A|B",
    FIELD,
    "#a9b1b6",
    dict(colour="#ff6a2c", where="the clear frame, the walls and the letters", states=["orange", "amber", "off"], source="TOP"),
    ["The same key with the letters A | B and an upright line between them."],
    REFT,
)
track(
    "key_solo",
    "Solo key",
    FIELD,
    "#a9b1b6",
    dict(colour="#2f5cff", where="the clear frame, the walls and the letter", states=["blue", "off"], source="TOP"),
    ["The same key with an S; it glows blue."],
    REFT,
)
track(
    "key_arm",
    "Record arm key",
    [dict(cyl=[4.82, 0.04], at=[0.02, 0.03, float(TRACK_H) - 0.01], colour="#1b1c1e")],
    MILK,
    dict(colour="#ff3040", where="the whole key round the dark dot", states=["red", "off"], source="TOP"),
    ["Milky white with a dark printed dot, 4.8 mm wide."],
    REFT,
)


# ---- function keys: the same mouldings as on the Fire
def key(id, name, opening, foot, tw, td, face_size, wall, edge, crest, end_r, colour, finish, light, refs, detail, same=None):
    """a tile with a barrel-shaped top (bent from rear to front, straight from left to right); heights over the top face from the side drawing of the same key"""
    (ow, od, orr), (fw, fd, fr), (w, d) = opening, foot, face_size
    deep = 3.3
    P.part(
        id,
        name,
        "button",
        dict(
            w=T4(fw, "foot of the key, below the cover"),
            d=T4(fd, "foot of the key, below the cover"),
            h=F5(crest, "crown, the highest line; solved cameras agree within 0.4", 0.3),
            corner_r=T4(fr, "foot", 0.2),
        ),
        dims=dict(
            opening_w=T4(ow, "opening in the top"),
            opening_d=T4(od, "opening in the top"),
            opening_corner_r=T4(orr, "opening in the top"),
            face_w=F5(w, "width where it leaves the cover"),
            top_w=T4(tw, "inner line"),
            top_d=T4(td, "inner line"),
            wall_h=F5(wall, "end of the upright wall at the front and rear"),
            edge_h=F5(edge, "front and rear edge of the top"),
            end_edge_r=F5(end_r, "round edge at both ends"),
        ),
        look=dict(type="button", style="rect", cap_color=colour, photo_color=colour, hole=dict(w=ow, d=od)),
        material="plastic (est)",
        colour=f"{colour} off",
        finish=finish,
        light=light,
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "short click of a tact switch", 0.3)),
        detail=["Tile with a barrel-shaped top: bent from rear to front, straight from left to right."] + detail,
        refs=refs + [("FIRE5", "the same key from the side")],
        build=[
            "Rounded box with the foot size, sides leaning in slightly (draft).",
            "Bend the top: highest in its middle line.",
            "Round the upper edges.",
            "Opening in the cover 0.25 mm larger on every side.",
        ],
        unknown=["switch under it", "shape below the cover"],
        same_as=same,
    )
    a = [
        [-fw / 2, -deep],
        [-w / 2, 0],
        [-tw / 2 - end_r, round(crest - end_r, 2)],
        [-tw / 2 - 0.3 * end_r, round(crest - 0.3 * end_r, 2)],
        [-tw / 2, crest],
    ]
    q = ((td / 2) ** 2 + (crest - edge) ** 2) / (2 * (crest - edge))
    crown = [
        [u * td / 2, crest - q + math.sqrt(q * q - (u * td / 2) ** 2)] for u in (-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1)
    ]
    b = [
        [-fd / 2, -deep],
        [-d / 2, 0],
        [-(d / 2 - (d - td) / 2 * 0.12), wall],
        [-(td / 2 + (d - td) / 2 * 0.35), round((wall + 2 * edge) / 3, 2)],
    ]
    bodies(
        id,
        [
            dict(
                box=[fw, fd, deep + 3],
                r=fr,
                at=[0, 0, -deep],
                within=[dict(pts=r2(a + flip(a)), d=fd + 6), dict(side=r2(b + crown + flip(b)), w=fw + 6)],
            )
        ],
        crown_r=round(q, 1),
    )


small = ((13.60, 6.56, 0.82), (13.13, 6.09, 0.6), 11.88, 5.0, (12.85, 5.76), 0.94, 1.26, 1.47, 0.4)
large = ((14.10, 11.08, 1.03), (13.56, 10.54, 0.8), 12.34, 9.42, (13.38, 10.36), 0.91, 1.39, 1.59, 0.5)
ON = dict(
    colour="#ff4a3a",
    where="the whole key; the lamp shows as an orange spot left of the middle",
    states=["red-orange", "off"],
    source="TOP",
)
key(
    "key_small",
    "Function key, clear, lit from below",
    *small,
    SMOKE,
    "satin, smoky blue-grey when off, a brighter line along the edges",
    ON,
    [
        ("G4", "plan with four outlines"),
        ("BDET", "nine of them off, very close"),
        ("SP_KEY", "the key by itself"),
        ("TOP", "lit, straight on"),
        ("HERO", "lit, at an angle"),
    ],
    ["Off, it is a clear blue-grey."],
)
key(
    "key_small_grey",
    "Function key, light grey, without light",
    *small,
    "#b9b7b4",
    "satin, opaque light warm grey",
    None,
    [("G4", "plan"), ("BDET", "SHIFT very close"), ("TOP", "straight on"), ("BTOP", "real unit")],
    ["Opaque light grey: TAP TEMPO, both NUDGE keys and SHIFT."],
    "key_small",
)
key(
    "key_play",
    "Play key, light grey",
    *large,
    "#b9b7b4",
    "satin, opaque light warm grey",
    None,
    [("G4", "plan"), ("BTOP", "real unit"), ("TOP", "straight on"), ("HERO", "at an angle"), ("BBACK", "from the rear")],
    ["Opaque; its lamp sits above the word PLAY."],
)
key(
    "key_record",
    "Record key, red",
    *large,
    "#b3202a",
    "satin, opaque red",
    None,
    [("G4", "plan"), ("BTOP", "real unit"), ("TOP", "straight on"), ("HERO", "at an angle"), ("BBACK", "from the rear")],
    ["Opaque red: RECORD and SESSION. Their lamps sit above the words."],
    "key_play",
)
P.part(
    "led",
    "Round lamp",
    "led",
    dict(dia=T4(2.01, "lens"), h=est(0.05, "looks flush with the top face on every picture", 0.15)),
    dims=dict(opening_dia=T4(2.10, "hole in the cover")),
    look=dict(type="led", light="#ff3040"),
    material="clear plastic (est)",
    colour="#4b4f50 off",
    finish="smooth, flush",
    light=dict(
        colour="#ff3040", where="the whole lens", states=["green over PLAY", "red over RECORD and SESSION", "off"], source="TOP"
    ),
    detail=["Off, a small dull grey dot."],
    refs=[("G4", "plan"), ("TOP", "lit green and red"), ("BTOP", "real unit")],
    build=["Round lens 2.0 mm, flush in a hole 2.1 mm."],
    unknown=["thickness"],
)
bodies("led", [dict(cyl=[2.01, 1.5], at=[0, 0, -1.45])], ["thickness 1.5"])
# ---- knobs: outline from the side drawing of the same cap (guide of the Force), 18 grooves from the plan
KRZ = [
    [0, 0],
    [8.99, 0],
    [8.94, 1.48],
    [8.82, 1.78],
    [8.47, 2.36],
    [8.08, 3.06],
    [7.76, 3.76],
    [7.52, 4.46],
    [7.32, 5.16],
    [7.15, 5.86],
    [6.99, 6.56],
    [6.85, 7.26],
    [6.72, 7.96],
    [6.60, 8.66],
    [6.50, 9.36],
    [6.40, 10.06],
    [6.32, 10.76],
    [6.26, 11.46],
    [6.20, 12.16],
    [6.15, 12.86],
    [6.10, 13.56],
    [6.05, 14.26],
    [5.95, 14.56],
    [5.07, 15.65],
    [0, 15.65],
]
F13 = lambda v, how, tol=0.15: drw(v, "FORCE13", how, tol)


def rad(z):
    return next(
        a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(KRZ[1:], KRZ[2:]) if a[1] <= z <= b[1] and b[1] > a[1]
    )


GR = (
    [[8.02 + 0.33, 3.2], [rad(3.65) + 0.12, 3.65]]
    + [[rad(z), z] for z in (4.2, 5.4, 7.4, 9.4, 11.4, 13.4)]
    + [[6.05, 14.5], [5.95, 16.0]]
)  # middle line of a groove: radius, height
P.part(
    "knob",
    "Knob",
    "encoder",
    dict(dia=T4(18.0, "skirt; two lines, 18.08 and 17.95"), h=KNOB_H, top_dia=T4(10.22, "flat top")),
    dims=dict(
        skirt_h=F13(1.48, "upright skirt"),
        grip_dia_low=F13(13.7, "at h 7.26"),
        grip_dia_high=F13(12.1, "at h 14.26"),
        top_chamfer_h=F13(1.09, "chamfer round the flat top"),
        groove_count=T4(18, "counted, every 20 degrees", 0),
        groove_w=F13(0.72, "width at the top edge"),
        groove_depth=est(0.33, "half the drawn width, as for a round cutter", 0.15),
        spin_groove_pitch=F5(0.14, "fine rings on the flat top", 0.02),
    ),
    profile=dict(kind="revolve", what="height over the top face", rz=KRZ, c="drw", src="FORCE13+G4", tol=0.2),
    look=dict(type="encoder", style="fluted no_pointer spun_top", cap_color="#3d3f42", body_color="#141416", ribs=18),
    material="plastic (est)",
    colour="#141416 body, #3d3f42 top",
    finish="satin black; the flat top has a fine spun sheen, dark grey",
    motion=dict(kind="rotate", axis="z", range_deg=pub(360, "G27", "turns without end")),
    mount="push fit on the metal shaft of an encoder",
    detail=[
        "A wide skirt narrows in a soft curve to a slender grip with 18 upright grooves that fade out above the skirt.",
        "The top is flat with a chamfer; the grooves notch the chamfer. It is covered by a grey face with fine rings that shine like a fan. No pointer and no dots.",
        "All 18 knobs carry the same cap. It stands in a round recess of the cover, see well_ring and well_plain.",
    ],
    refs=[
        ("G4", "plan with 18 grooves and the rings of the top"),
        ("FORCE13", "the same cap from the side"),
        ("SP_KNOB", "the cap by itself"),
        ("KNOBS", "several close up, at an angle"),
        ("BDET", "real unit, very close"),
        ("BBACK", "side outline from the rear"),
        ("HERO", "at an angle"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 18 grooves with a round cutter of 0.7 mm along profile.grooves.",
        "Grey spun face on the flat top.",
    ],
    unknown=["underside"],
)
bodies(
    "knob",
    [dict(rz=KRZ)]
    + [dict(path=r2([r * sin(20 * n), -r * cos(20 * n), z] for r, z in GR), dia=0.7, cut=True) for n in range(18)]
    + [dict(cyl=[10.1, 0.03], at=[0, 0, 15.64], colour="#3d3f42", metal=True)],
    grooves=dict(middle_line_radius_height=r2(GR), count=18, first_deg=0, cutter_dia=0.7),
)


def well(id, name, outer, inner, refs, detail):
    P.part(
        id,
        name,
        "ring",
        dict(dia=T4(outer, "outer line round the knob"), h=est(1.2, "only a dark ring shows", 0.7)),
        dims=dict(opening_dia=T4(outer, "outer line round the knob"), inner_dia=T4(inner, "second line round the knob")),
        look=dict(type="ring"),
        material="part of the upper case",
        colour="#101011",
        finish="as the cover; reads as a dark ring round the skirt",
        detail=detail + ["Listed by itself only so that it is not forgotten: there is no joint."],
        refs=refs,
        build=["Bevel between both lines, then a flat floor below the skirt."],
        unknown=["depth", "hole for the shaft"],
    )
    o, i = outer / 2, inner / 2
    bodies(
        id,
        [dict(cyl=[outer, 0.2]), dict(rz=r2([[i, 0.2], [i, 1.2 - (o - i)], [o - 0.02, 1.2], [o - 0.02, 0.2], [i, 0.2]]))],
        ["depth 1.0", "the bevel is taken as 45 degrees"],
    )


well(
    "well_ring",
    "Round recess for a knob with lamps (part of the top moulding)",
    20.47,
    18.44,
    [
        ("G4", "three rings round every knob: 20.47, 20.07 and 18.44"),
        ("KNOBS", "dark ring round the skirts"),
        ("BDET", "real unit, very close"),
    ],
    ["A bevel 1.0 mm wide runs down to the skirt."],
)
well(
    "well_plain",
    "Round recess for the tempo and the cue knob (part of the top moulding)",
    19.59,
    18.57,
    [("G4", "both rings"), ("TOP", "straight on"), ("BTOP", "real unit")],
    ["A bevel 0.5 mm wide runs down to the skirt."],
)
ANG = [round(19.3 * k, 1) for k in range(-7, 8)]
P.part(
    "lamp_ring",
    "Ring of 15 lamp bars round a knob (one clear moulding below the cover)",
    "led",
    dict(dia=T4(29.4, "over the outer ends of the bars"), h=est(0.02, "the bars look flush with the cover", 0.15)),
    dims=dict(
        bar_count=T4(15, "counted", 0),
        bar_pitch_deg=T4(19.3, "from bar to bar, the middle one points to the rear"),
        first_bar_deg=T4(-135.1, "from the rear, clockwise"),
        last_bar_deg=T4(135.1, "from the rear, clockwise"),
        hole_w=T4(1.52, "opening of one bar, square to its length"),
        hole_r_in=T4(11.3, "inner end"),
        hole_r_out=T4(14.7, "outer end"),
        lens_w_in=T4(0.95, "lens at its inner end", 0.15),
        lens_w_out=T4(1.25, "lens at its outer end", 0.15),
        lens_r_in=T4(11.7, "inner end", 0.15),
        lens_r_out=T4(14.3, "outer end", 0.15),
    ),
    look=dict(type="led_ring", count=15, light="#ffa21e"),
    material="clear plastic (est)",
    colour="#4a4a46 off",
    finish="smooth, flush; off it is a dull dark grey",
    light=dict(colour="#ffa21e", where="each bar by itself", states=["amber", "off"], source="TOP"),
    detail=[
        "15 short bars in a fan, widening outward a little; the gap points to the player.",
        "All 16 rings are alike; the tempo and the cue knob have none.",
    ],
    refs=[
        ("G4", "plan of every bar"),
        ("SP_RING", "the ring by itself with its 15 light guides"),
        ("KNOBS", "lit, close up"),
        ("BDET", "off, very close"),
        ("TOP", "lit, straight on"),
    ],
    build=[
        "One bar, wedge-shaped with round corners, flush in its hole.",
        "Repeat it 15 times every 19.3 degrees round the knob.",
    ],
    unknown=["thickness of the cover at the bars"],
)
turnp = lambda L, a: r2([u * cos(a) - v * sin(a), u * sin(a) + v * cos(a)] for u, v in L)
bodies(
    "lamp_ring",
    [
        dict(xy=turnp([[-0.76, -14.7], [0.76, -14.7], [0.76, -11.3], [-0.76, -11.3]], a), h=0.03, at=[0, 0, 0], colour="#060607")
        for a in ANG
    ]
    + [
        dict(xy=turnp([[-0.62, -14.3], [0.62, -14.3], [0.48, -11.7], [-0.48, -11.7]], a), h=0.05, colour="#ffa21e", glow=0.6)
        for a in ANG
    ],
    ["drawn as thin plates on the cover"],
    what="15 dark holes and 15 lenses, shown lit",
)

# ---- cursor keys: x, y on the unit, minus the middle of the opening
KX0, KY0 = 314.85, 204.34
CH = float(CUR_H)
on = lambda L: r2([x - KX0, y - KY0] for x, y in L)
P.part(
    "cursor_well",
    "Opening of the cursor keys with its dark floor",
    "ring",
    dict(
        w=T4(34.19, "opening"),
        d=T4(25.14, "opening"),
        h=est(0.4, "dark floor between the keys, its depth is not seen", 0.3),
        corner_r=T4(1.73, "opening"),
    ),
    dims=dict(opening_w=T4(34.19, "opening"), opening_d=T4(25.14, "opening"), opening_corner_r=T4(1.73, "opening")),
    look=dict(type="ring"),
    material="dark gap",
    colour="#08080a",
    finish="dark",
    detail=["One opening for all four keys; only a gap of 0.4 to 0.8 mm shows round and between them."],
    refs=[("G4", "plan"), ("BDET", "real unit, very close")],
    build=["Rounded opening with a dark floor."],
    unknown=["depth"],
)
bodies("cursor_well", [dict(box=[34.1, 25.05, 0.4], r=1.7)], ["depth"])
CREF = [
    ("G4", "plan with ridges and signs"),
    ("BDET", "real unit, very close"),
    ("SP_CUR", "the four keys by themselves"),
    ("HERO", "at an angle"),
    ("TOP", "straight on"),
]
CMOT = dict(kind="press", axis="z", travel_mm=est(0.5, "short click of a tact switch", 0.3))
CD = [
    "The four keys fill one opening. The left and right key are flat outside and fall off inward; the up and down key are flat outside and slope down to the middle, so that a hollow lies in the centre."
]
P.part(
    "cursor_side",
    "Cursor key, left (the right one is its mirror image)",
    "button",
    dict(w=T4(10.04, "x 298.23 to 308.27 at the middle"), d=T4(23.4, "y 192.6 to 216.1"), h=CUR_H),
    dims=dict(
        flat_w=T4(7.53, "x 298.23 to 305.76: the flat part"),
        bulge=T4(2.51, "the inner edge reaches this much further in at the middle"),
        slope_drop=est(1.6, "the inner strip falls off toward the hollow; read only on the up key: 2.0 at the middle", 0.8),
    ),
    look=dict(type="button", style="rect", cap_color="#1c1c1e", cap_icon="left"),
    material="plastic (est)",
    colour="#1c1c1e",
    finish="satin black, white sign",
    motion=CMOT,
    detail=CD,
    refs=CREF,
    build=["Pull up the outline.", "Slope the strip inside the line x 305.76 down toward the middle."],
    unknown=["shape below the cover"],
)
LEFT = [
    [299.6, 192.55],
    [305.95, 192.55],
    [306.6, 197.5],
    [308.0, 203.0],
    [308.27, 204.34],
    [308.0, 205.7],
    [306.6, 211.2],
    [305.95, 216.1],
    [299.6, 216.1],
    [298.6, 215.7],
    [298.23, 214.88],
    [298.23, 193.79],
    [298.6, 192.95],
]
side = [[-5.02, -3], [-5.02, CH - 0.5], [-4.52, CH], [2.5, CH], [5.05, CH - 1.6], [5.05, -3]]
CXL = 303.25
bodies(
    "cursor_side",
    [dict(xy=r2([x - CXL, y - KY0] for x, y in LEFT), h=CH + 3, at=[0, 0, -3], within=dict(pts=side, d=30))],
    ["drop of the inner strip 1.6", "reaches 3 below the top face"],
)
P.part(
    "cursor_up",
    "Cursor key, up (the down key is the same, turned by half a turn)",
    "button",
    dict(w=T4(16.48, "x 306.56 to 323.04, rear edge"), d=T4(11.65, "y 192.29 to 203.94"), h=CUR_H),
    dims=dict(
        w_inner=T4(11.63, "x 308.99 to 320.62, at the middle"),
        flat_d=T4(8.03, "to the ridge at y 200.32"),
        slope_d=T4(3.62, "from the ridge to the middle"),
        slope_drop=CUR_DROP,
    ),
    look=dict(type="button", style="rect", cap_color="#1c1c1e", cap_icon="up"),
    material="plastic (est)",
    colour="#1c1c1e",
    finish="satin black, white sign",
    motion=CMOT,
    detail=CD,
    refs=CREF,
    build=[
        "Pull up the outline, a trapezoid that narrows toward the middle.",
        "Slope the part behind the ridge down toward the middle.",
    ],
    unknown=["shape below the cover"],
)
UY = 198.115
bodies(
    "cursor_up",
    [
        dict(
            xy=r2(
                [x - KX0, y - UY]
                for x, y in (
                    (306.56, 192.29),
                    (323.04, 192.29),
                    (322.3, 197.5),
                    (320.62, 203.94),
                    (308.99, 203.94),
                    (307.3, 197.5),
                )
            ),
            h=CH + 3,
            at=[0, 0, -3],
            within=dict(
                side=r2([[-5.825, -3], [-5.825, CH - 0.5], [-5.3, CH], [200.32 - UY, CH], [5.83, CH - 2.0], [5.83, -3]]), w=30
            ),
        )
    ],
    ["reaches 3 below the top face"],
)

# ---- faders
t0 = float(TR)
P.part(
    "fader_trough",
    "Sunk trough of a fader (part of the top moulding)",
    "fader_slot",
    dict(w=T4(22.16, "upper edge"), d=T4(65.26, "upper edge"), h=TR),
    dims=dict(
        opening_w=T4(22.16, "upper edge"),
        opening_d=T4(65.26, "upper edge"),
        opening_corner_r=est(0.3, "drawn with sharp corners", 0.3),
        floor_w=T4(21.10, "floor"),
        floor_d=photo(57.2, "BTOP+BDET", "floor of the production unit; the drawing shows 59.24 with shorter slopes", 0.7),
        end_slope_run=photo(
            4.0,
            "BTOP+BDET",
            "the front and rear end slope down to the floor; 3.01 on the drawing, but the real unit shows about 4",
            0.5,
        ),
        side_slope_run=T4(0.53, "the long sides are steep"),
        slot_w=T4(2.44, "slit in the floor"),
        slot_len=T4(54.2, "front end at y 242.18 on the drawing, rear end at y 188.0 on BDET", 0.5),
    ),
    look=dict(type="fader_slot"),
    material="part of the upper case",
    colour="#19191b",
    finish="as the cover; the walls look black",
    detail=[
        "A long trough with steep long sides and sloped ends. Its flat floor has the slit of the fader in the middle.",
        "Because the cap stands on the sunk floor, only its upper three quarters rise over the cover.",
        "Listed by itself only so that it is not forgotten: there is no joint.",
    ],
    refs=[
        ("G4", "plan of floor, slopes and slit"),
        ("CL_CAP", "real unit, very close, at an angle"),
        ("TOP", "straight on"),
        ("BTOP", "real unit"),
        ("HERO", "at an angle"),
    ],
    build=["Sink a pocket with the upper outline, sides leaning in to the floor outline.", "Cut the slit 2.44 mm wide."],
    unknown=["what shows through the slit"],
)


def ring(o, i, z0, z1):
    return dict(xy=rr(o[0], o[1], 0.2, 1), holes=[rr(i[0], i[1], 0.2, 1)], h=z1 - z0, at=[0, 0, z0])


STEPS = 5
bodies(
    "fader_trough",
    [dict(xy=rr(22.9, 66.0, 0.3, 1), holes=[rr(2.44, 54.2, 0.3, 1)], h=0.6, at=[0, 0, -0.6])]
    + [
        ring(
            (22.9, 66.0),
            (21.10 + 1.06 * (k + 0.5) / STEPS, 57.2 + 8.06 * (k + 0.5) / STEPS),
            t0 * k / STEPS,
            t0 * (k + 1) / STEPS - (0.03 if k == STEPS - 1 else 0),
        )
        for k in range(STEPS)
    ]
    + [dict(box=[8, 56, 0.2], at=[0, 0, -4.0], colour=HOLE)],
    ["the slopes are made in five steps", "a dark sheet 4 mm below the slit stands for the inside"],
)
cap_h = round(float(CAP_TOP) + t0 - CAP_GAP, 2)
CAPN = [
    [-6.52, 0],
    [-6.52, 0.9],
    [-6.0, 1.8],
    [-5.35, 2.9],
    [-4.95, 4.2],
    [-4.72, 5.8],
    [-4.58, 8.0],
    [-4.49, cap_h - 1.6],
    [-4.3, cap_h - 0.8],
    [-3.95, cap_h - 0.25],
    [-3.51, cap_h],
]
CAPW = [[-9.55, 0], [-9.55, 0.9], [-9.4, 2.5], [-8.75, cap_h - 1.8], [-8.6, cap_h - 0.8], [-8.3, cap_h - 0.2], [-7.92, cap_h]]
CN, CW = r2(CAPN + flip(CAPN)), r2(CAPW + flip(CAPW))
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T4(19.1, "long side, lower edge"),
            d=T4(13.05, "lower edge"),
            h=CAP_TOP + TR - CAP_GAP,
            color="#141415",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
            shape="saddle",
        )
    ),
    dims=dict(
        top_over_top_face=CAP_TOP,
        bottom_above_trough_floor=est(CAP_GAP, "small gap seen on the close photo", 0.4),
        top_w=T4(15.83, "flat top, long side"),
        top_d=T4(7.02, "flat top"),
        waist_d=T4(8.99, "upright part under the round edges"),
        line_w=T4(1.01, "white line across the middle"),
        foot_edge_h=photo(0.9, "CL_CAP", "upright edge at the foot", 0.4),
        travel=T4(45.18, "first to last engraved mark"),
    ),
    profile=dict(
        kind="solids",
        what="the body that the outline from the front and the outline from the side share, and the white line over the top and down both ends",
        base="lower edge of the cap",
        c="photo",
        src="G4+CL_CAP+FRONT",
        tol=0.4,
    ),
    look=dict(type="channel_fader", line_color="#f2f2f2"),
    material="plastic",
    colour="#141415, white middle line",
    finish="satin",
    motion=dict(kind="slide", axis="y", travel_mm=pub(45, "G27", "45 mm faders")),
    mount="pushed on the lever of the slide pot",
    detail=[
        "A saddle: the long faces run out in a hollow curve to a wide foot, the short ends are nearly upright.",
        "The top is flat with round edges. A white line, 1.0 mm wide, runs along the whole top and down both ends to the foot.",
        "The nine caps are alike.",
    ],
    refs=[
        ("CL_CAP", "three caps very close"),
        ("SP_CAP", "the cap by itself"),
        ("G4", "plan"),
        ("BTOP", "real unit"),
        ("HERO", "at an angle"),
        ("FRONT", "straight from the front"),
    ],
    build=[
        "Outline from the side pulled along the length, cut to the outline from the front.",
        "Round the edges slightly.",
        "White line as a flush strip 1.0 mm wide.",
    ],
    unknown=["socket for the lever"],
)
bodies(
    "fader_cap",
    [
        dict(pts=CW, d=13.05, within=dict(pts=CN, d=23, turn=90), round=0.25),
        dict(pts=[[x + (0.03 if x > 0 else -0.03), z + (0.03 if z > 5 else 0)] for x, z in CW], d=1.01, colour="#f2f2f2"),
        dict(box=[1.2, 1.2, 5], at=[0, 0, -5 + 0.1], colour="#8f9296", metal=True),
    ],
    ["the lever is drawn 1.2 mm square"],
)
XO = [
    [-4.5, 1.3],
    [-3.18, 14.5],
    [-2.9, 15.4],
    [-2.3, 16.05],
    [-1.2, 16.3],
    [1.2, 16.3],
    [2.3, 16.05],
    [2.9, 15.4],
    [3.18, 14.5],
    [4.5, 1.3],
]
XE = [[-10.04, 1.3], [-9.7, 15.85], [-9.3, 16.3], [9.3, 16.3], [9.7, 15.85], [10.04, 1.3]]
FO = lambda v, how, tol=0.15: drw(v, "FORCE14", how, tol)
P.part(
    "xfader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T4(20.09, "long side, y 226.38 to 246.47"),
            d=T4(9.04, "x 342.72 to 351.76"),
            h=XF_TOP,
            color="#121213",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
            shape="fin",
        )
    ),
    dims=dict(
        cap_height=FO(15.0, "the cap alone, z 55.45 to 70.45"),
        bottom_above_deck=C(1.3, "top less the height of the cap; 2.05 on the Force", 0.6),
        width_below_the_top=FO(6.36, "under the round top edge"),
        top_edge_r=FO(1.9, "round top edges", 0.2),
        groove_w=T4(0.99, "x 346.74 to 347.73"),
        groove_len_from_each_end=T4(5.2, "y 226.38 to 231.57", 0.2),
        groove_depth_in_the_top=FO(0.5, "groove below the top", 0.15),
    ),
    profile=dict(
        kind="solids",
        what="own x runs along the long side of the cap (the unit turns it by 90 degrees): the body that both outlines share, the white line at both ends of the top and down the ends",
        base="top face",
        c="drw",
        src="FORCE14+G4",
        tol=0.2,
    ),
    look=dict(type="crossfader", orientation="horizontal", outline_xz=XO),
    material="plastic",
    colour="#121213, white lines",
    finish="satin",
    motion=dict(kind="slide", axis="x", travel_mm=pub(45, "G27", "45 mm crossfader")),
    mount="pushed on the lever of the slide pot",
    detail=[
        "A slim fin: 9.0 mm wide at the foot, 6.4 mm under the round top, ends nearly upright.",
        "A white line runs up both ends and 5.2 mm onto the top; the middle of the top is plain.",
        "It is the cap of the Akai Force.",
    ],
    refs=[
        ("G4", "plan at the A end"),
        ("BDET", "real unit, very close"),
        ("HERO", "at the B end, at an angle"),
        ("BBACK", "from the rear"),
        ("FORCE14", "the same cap from the side"),
    ],
    build=[
        "Extrude the front outline 20.1 mm along the depth.",
        "Bevel the ends slightly.",
        "Cut the 1.0 mm grooves and fill them white.",
    ],
    unknown=["socket for the lever"],
)
XL = [[x + (0.04 if x > 0 else -0.04), z + (0.04 if z > 5 else 0)] for x, z in XE]
bodies(
    "xfader_cap",
    [
        dict(pts=XE, d=9.04, within=dict(pts=XO, d=24, turn=90), round=0.25),
        dict(pts=XL, d=0.99, colour="#f2f2f2"),
        dict(box=[9.7, 1.2, 0.1], at=[0, 0, 16.27], colour="#121213"),
        dict(box=[1.2, 1.2, 6], at=[0, 0, -5.5], colour="#8f9296", metal=True),
    ],
    ["the lever is drawn 1.2 mm square"],
)

# ---- rear pieces: own x to the right and own y down as seen from outside, height out of the wall
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=F5(12.0, "metal shell; 12.8 with its soft edge on the straight picture", 0.4),
        hgt=F5(10.7, "metal shell; reads 11.0 on the straight picture", 0.4),
        recess=est(0.3, "its frame looks level with the wall or just behind it", 0.4),
    ),
    dims=dict(
        cutout_w=R(12.8, "opening in the case", 0.5),
        mouth_w=F5(9.25, "opening for the plug"),
        mouth_h=F5(7.70, "opening for the plug"),
        tongue_w=F5(5.5, "black tongue"),
        tongue_h=F5(3.0, "black tongue"),
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="metal shell, black plastic inside",
    colour="#b9bcc0 shell, #0f0f10 inside",
    finish="bright metal frame, black mouth",
    detail=["The plug opening has its two upper corners cut at 45 degrees; the tongue stands in its middle."],
    refs=[
        ("REAR", "straight on"),
        ("BBACK", "real unit"),
        ("SP_MAIN", "on its board"),
        ("FIRE5", "front face of the same socket"),
    ],
    build=["Metal frame 12.0 x 10.7 mm, black insert, plug opening 9.25 x 7.7 mm with cut upper corners, tongue 5.5 x 3.0 mm."],
    unknown=["exact depth behind the wall"],
)
MOUTH = [[-4.62, 3.85], [-4.62, -2.2], [-3.0, -3.85], [3.0, -3.85], [4.62, -2.2], [4.62, 3.85]]
bodies(
    "usb_b",
    [
        dict(box=[13.6, 12.0, 0.3], r=0.4, at=[0, 0, -2.4], colour=HOLE),
        dict(box=[12.0, 10.7, 0.4], r=0.4, at=[0, 0, -0.7], colour="#b9bcc0", metal=True),
        dict(box=[11.9, 10.6, 9.0], r=0.4, at=[0, 0, -9.7], colour="#0f0f10"),
        dict(xy=MOUTH, h=9.0, at=[0, 0, -9.2], cut=True),
        dict(box=[5.5, 3.0, 7.0], r=0.2, at=[0, 0, -9.3], colour="#0f0f10"),
    ],
    ["depth of the mouth 8.9", "frame 0.3 behind the wall"],
    c="drw",
    src="FIRE5",
    tol=0.4,
)
P.part(
    "jack_635",
    "6.35 mm foot switch jack",
    "socket",
    dict(
        dia=T4(9.2, "x 273.5 to 282.7: the ring that stands out of the wall"),
        hole_dia=photo(6.4, "REAR+BBACK", "opening for the plug", 0.5),
        protrude=T4(0.57, "the ring reaches y -0.57"),
    ),
    look=dict(type="socket", style="jack_635"),
    standard="6.35 mm jack socket",
    material="metal ring, black plastic inside",
    colour="#a9acb0 ring, #0a0a0b inside",
    finish="bright metal ring",
    detail=["A plain round metal ring, 0.6 mm proud of the wall, no nut and no thread."],
    refs=[
        ("REAR", "straight on"),
        ("G4", "the ring stands out at the rear edge of the plan"),
        ("BBACK", "real unit"),
        ("SP_MAIN", "on its board"),
    ],
    build=["Turned ring 9.2 mm wide with a hole of 6.4 mm."],
    unknown=["depth"],
)
bodies(
    "jack_635",
    [
        dict(
            rz=[[3.2, -9.0], [4.6, -9.0], [4.6, 0.3], [4.35, 0.57], [3.6, 0.57], [3.2, 0.2], [3.2, -9.0]],
            metal=True,
            colour="#a9acb0",
        ),
        dict(cyl=[6.6, 0.3], at=[0, 0, -9.0], colour=HOLE),
    ],
    ["depth 9"],
)
P.part(
    "power_button",
    "Power button",
    "button",
    dict(dia=RB(9.1, "silver cap: 9.0 and 9.3; 9.24 on the Force", 0.3), protrude=PWR_OUT),
    dims=dict(
        hole_dia=DISH,
        icon_dia=photo(4.8, "BBACK", "round power sign", 0.6),
        dish_depth=est(3.0, "a dark ring round the button", 1.5),
    ),
    look=dict(type="button", style="round_icon grey", cap_icon="power", cap_color="#b4b5b8"),
    material="plastic, silver paint (est)",
    colour="#b4b5b8",
    finish="satin silver, the sign a little raised",
    motion=dict(kind="press", axis="rear", travel_mm=est(2.0, "usual push switch that stays in", 1.0)),
    detail=["A silver round cap in the middle of a round dark hole. The power sign on it is raised, silver on silver."],
    refs=[("REAR", "straight on"), ("BBACK", "real unit"), ("SP_MAIN", "its push switch on the board"), ("USED_R", "used unit")],
    build=["Turned cap with a small bevel.", "Raise the power sign by 0.2 mm.", "Dark round hole in the wall."],
    unknown=["how far it moves", "whether it glows"],
)
po = float(PWR_OUT)
bodies(
    "power_button",
    [
        dict(rz=r2([[0, -5], [4.65, -5], [4.65, po - 0.5], [4.15, po], [0, po]])),
        dict(rz=r2([[1.95, po - 0.1], [2.4, po - 0.1], [2.4, po + 0.15], [1.95, po + 0.15], [1.95, po - 0.1]]), colour="#d3d4d6"),
        dict(box=[1.1, 1.2, 1], at=[0, -2.2, po + 0.02], cut=True),
        dict(box=[0.45, 2.2, 0.25], at=[0, -1.5, po - 0.1], colour="#d3d4d6"),
        dict(cyl=[float(DISH) + 0.8, 0.3], at=[0, 0, -5.2], colour=HOLE),
        dict(
            rz=r2(
                [
                    [float(DISH) / 2, -5.2],
                    [float(DISH) / 2 + 0.5, -5.2],
                    [float(DISH) / 2 + 0.5, -2.02],
                    [float(DISH) / 2, -2.02],
                    [float(DISH) / 2, -5.2],
                ]
            ),
            colour="#161617",
        ),
    ],
    ["depth of the hole 5", "the wall of the hole behind the case wall"],
    c="photo",
    src="REAR+BBACK",
    tol=0.5,
)
P.part(
    "lock_slot",
    "Security lock slot, upright",
    "socket",
    dict(w=LOCK_W, hgt=LOCK_H, recess=est(3, "usual depth behind such a slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    standard="kensington_slot",
    material="opening in the upper half",
    colour="#050505",
    finish="dark opening",
    detail=["A plain upright slot with small round corners."],
    refs=[("REAR", "straight on"), ("BBACK", "real unit"), ("G6", "the guide names it a lock slot (its number 4 on page 4)")],
    build=["Upright slot cut in the rear wall."],
    unknown=["what lies behind it"],
)
bodies(
    "lock_slot",
    [
        dict(box=[float(LOCK_W) + 0.8, float(LOCK_H) + 0.8, 0.2], r=0.5, at=[0, 0, -3.2]),
        dict(
            xy=rr(float(LOCK_W) + 0.8, float(LOCK_H) + 0.8, 0.5, 2),
            holes=[rr(float(LOCK_W), float(LOCK_H), 0.4, 2)],
            h=1.0,
            at=[0, 0, -3.05],
        ),
    ],
    ["a dark sheet 3 mm behind the wall stands for the inside"],
    c="photo",
    src="REAR",
    tol=0.4,
)
# ---- 4. places -----------------------------------------------------------------------------------------------------------
P.place("lower_case", "case.lower", W / 2, D / 2, 0)
P.place("upper_walls", "case.upper", W / 2, D / 2, 0)
P.place("top_cover", "case.top", W / 2, D / 2, H - 2.0)
U = lambda v, tol=0.8: photo(v, "UNDER", "photo from below, laid flat on the corners of the underside", tol)
for n, x, y in FEET:
    P.place("foot", f"foot.{n}", U(x), U(y), 0)
for i, (x, y) in enumerate(SCREWS, 1):
    P.place("case_screw", f"bottom.screw_{i:02d}", U(x), U(y), FOOT + est(5.0, "deep in its well", 2.0), face="bottom")
P.place("label_small", "bottom.label_small", U(266.95), U(165.35), FOOT, face="bottom")
P.place("label_rating", "bottom.label_rating", U(242.2), U(130.8), FOOT, face="bottom")
P.place("label_barcode", "bottom.label_barcode", U(239.25), U(92.75), FOOT, face="bottom")
COL = [21.51, 53.66, 85.80, 117.95, 150.10, 182.24, 214.39, 246.54]
ROW = [46.94, 62.33, 77.72, 93.11, 108.52]
m = lambda x, y, how="middle": (T4(x, how), T4(y, how))
for r, y in enumerate(ROW, 1):
    for c, x in enumerate(COL, 1):
        P.put("key_clip", f"clip.{r}_{c}", m(x, y), "clips", f"Clip launch, scene {r}, track {c}", manual_ref="5")
    P.put(
        "key_scene",
        f"scene.{r}",
        m(273.66, y),
        "clips",
        f"Scene launch {r}",
        manual_ref="6",
        **(dict(label="SCENE LAUNCH") if r == 1 else {}),
    )
QUANT = ["NONE", "8 BARS", "4 BARS", "2 BARS", "1 BARS", "1/4", "1/8", "1/16"]
for c, x in enumerate(COL, 1):
    P.place("stop_recess", f"recess.stop_{c}", T4(x + 0.04, "middle"), T4(125.58, "middle"), H - STOP_D)
    P.put(
        "key_stop",
        f"stop.{c}",
        m(x + 0.04, 125.58),
        "tracks",
        f"Clip stop, track {c}",
        manual_ref="7",
        **(dict(side_label="CLIP STOP") if c == 1 else {}),
    )
    P.put(
        "key_select",
        f"select.{c}",
        m(x, 142.64),
        "tracks",
        f"Track select {c}",
        label=str(c),
        sublabel=QUANT[c - 1],
        manual_ref="9",
    )
    P.put("key_number", f"track_on.{c}", m(x - 8.04, 158.70), "tracks", f"Track {c} on", cap_text=str(c), manual_ref="10")
    P.put(
        "key_ab", f"crossfade.{c}", m(x + 8.03, 158.70), "tracks", f"Crossfade assign, track {c}", cap_text="A|B", manual_ref="10"
    )
    P.put("key_solo", f"solo.{c}", m(x - 8.04, 172.75), "tracks", f"Solo, track {c}", cap_text="S", manual_ref="10")
    P.put("key_arm", f"arm.{c}", m(x + 8.03, 172.75), "tracks", f"Record arm, track {c}", cap_icon="record", manual_ref="10")
P.place("stop_recess", "recess.stop_all", T4(273.65, "middle"), T4(125.58, "middle"), H - STOP_D)
P.put("key_stop", "stop.all", m(273.65, 125.58), "tracks", "Stop all clips", label="STOP ALL CLIPS", manual_ref="8")
P.put("key_select_master", "select.master", m(273.66, 142.64), "tracks", "Master track select", label="MASTER", manual_ref="9")
for k, x, y, word, sec, ref, part, more in (
    ("pan", 304.88, 39.46, "Pan mode", "modes", "14", "key_small", dict(label="PAN")),
    ("sends", 304.88, 57.54, "Sends mode", "modes", "15", "key_small", dict(label="SENDS")),
    ("user", 304.70, 75.65, "User mode", "modes", "16", "key_small", dict(label="USER")),
    ("metronome", 336.85, 57.53, "Metronome", "transport", "28", "key_small", dict(label="METRONOME")),
    ("tap", 369.04, 57.53, "Tap tempo", "transport", "30", "key_small_grey", dict(label="TAP TEMPO")),
    ("nudge_down", 336.67, 75.65, "Nudge down", "transport", "31", "key_small_grey", dict(label="NUDGE -")),
    ("nudge_up", 368.86, 75.65, "Nudge up", "transport", "31", "key_small_grey", dict(label="NUDGE +")),
    ("device_left", 304.70, 158.63, "Device left / bank 1", "device", "19", "key_small", dict(side_label="1")),
    ("device_right", 336.76, 158.63, "Device right / bank 2", "device", "19", "key_small", dict(side_label="2")),
    ("bank_left", 369.13, 158.63, "Bank left / bank 3", "device", "23", "key_small", dict(side_label="3")),
    ("bank_right", 401.18, 158.64, "Bank right / bank 4", "device", "23", "key_small", dict(side_label="4")),
    (
        "device_on",
        304.71,
        176.70,
        "Device on or off / bank 5",
        "device",
        "21",
        "key_small",
        dict(sublabel="DEV. ON/OFF", side_label="5"),
    ),
    (
        "device_lock",
        336.76,
        176.71,
        "Device lock / bank 6",
        "device",
        "22",
        "key_small",
        dict(sublabel="DEV. LOCK", side_label="6"),
    ),
    (
        "clip_view",
        369.13,
        176.71,
        "Clip or device view / bank 7",
        "device",
        "18",
        "key_small",
        dict(sublabel="CLIP/DEV. VIEW", side_label="7"),
    ),
    (
        "detail_view",
        401.19,
        176.70,
        "Detail view / bank 8",
        "device",
        "17",
        "key_small",
        dict(sublabel="DETAIL VIEW", side_label="8"),
    ),
    ("shift", 368.95, 194.83, "Shift", "device", "26", "key_small_grey", dict(sublabel="SHIFT")),
    ("bank", 401.01, 194.83, "Bank", "device", "25", "key_small", dict(sublabel="BANK")),
    ("play", 336.86, 35.65, "Play", "transport", "32", "key_play", dict(label="PLAY")),
    ("record", 369.00, 35.65, "Record", "transport", "33", "key_record", dict(label="RECORD")),
    ("session", 401.15, 35.64, "Session record", "transport", "34", "key_record", dict(label="SESSION")),
):
    P.put(part, f"key.{k}", m(x, y), sec, word, manual_ref=ref, **more)
for k, x, col in (("play", 336.85, "#3fe03a"), ("record", 369.00, "#ff3040"), ("session", 401.15, "#ff3040")):
    P.put("led", f"lamp.{k}", m(x, 25.10), "transport", f"Lamp of the {k} key", light=col)
KN = [
    (f"track_{c}", x, 22.34, f"Assignable knob {c}", "knobs", "13", {})
    for c, x in enumerate((21.45, 53.65, 85.61, 117.81, 150.04, 182.24, 214.19, 246.40), 1)
]
KN += [
    (f"device_{c}", x, y, f"Device control knob {c}", "device", "20", dict(sublabel=str(c)))
    for c, (x, y) in enumerate([(x, y) for y in (102.52, 134.79) for x in (304.76, 336.95, 368.90, 401.11)], 1)
]
for k, x, y, name, sec, ref, more in KN:
    P.put(
        "knob",
        f"knob.{k}",
        m(x, y),
        sec,
        name,
        manual_ref=ref,
        led_ring=dict(count=15, r_in=11.7, r_out=14.3, first_deg=-135.1, last_deg=135.1, colour="#ffa21e"),
        **more,
    )
    P.place("well_ring", f"well.{k}", T4(x + 0.05, "middle of the rings"), T4(y, "middle of the rings"), H - 1.2)
    P.place("lamp_ring", f"lamps.{k}", T4(x + 0.05, "middle of the bars"), T4(y, "middle of the bars"), H)
for k, x, y, name, sec, ref, word in (
    ("tempo", 401.20, 66.51, "Tempo", "transport", "29", "TEMPO"),
    ("cue", 273.67, 165.73, "Cue level", "master", "11", "CUE LEVEL"),
):
    P.put("knob", f"knob.{k}", m(x, y), sec, name, manual_ref=ref, label=word)
    P.place("well_plain", f"well.{k}", T4(x, "middle"), T4(y, "middle"), H - 1.2)
P.place("cursor_well", "well.cursor", T4(KX0, "middle"), T4(204.32, "middle"), H - 3.0)
P.put("cursor_side", "cursor.left", m(CXL, 204.34), "cursor", "Bank select left", manual_ref="24")
P.put(
    "cursor_side",
    "cursor.right",
    m(2 * KX0 - 0.05 - CXL, 204.34),
    "cursor",
    "Bank select right",
    manual_ref="24",
    cap_icon="right",
    rot_deg=180,
)
P.put("cursor_up", "cursor.up", m(KX0, UY), "cursor", "Bank select up", manual_ref="24")
P.put(
    "cursor_up",
    "cursor.down",
    m(KX0, 2 * KY0 - UY),
    "cursor",
    "Bank select down",
    manual_ref="24",
    cap_icon="down",
    rot_deg=180,
    sublabel="BANK SELECT",
)
FX = [T4(x, "middle of the trough, 32.15 apart") for x in (21.51, 53.65, 85.80, 117.95, 150.10, 182.24, 214.39, 246.54)] + [
    T4(273.66, "middle of the trough")
]
SHOW = [192.52, 192.52, 192.52, 192.52, 192.52, 192.52, 192.52, 192.52, 192.52]
for n, x in enumerate(FX, 1):
    k = f"track_{n}" if n < 9 else "master"
    P.place("fader_trough", f"trough.{k}", x, T4(215.11, "middle of the trough"), H - TR)
    P.put(
        "fader_cap",
        f"fader.{k}",
        (x - 0.05, T4(SHOW[n - 1], "drawn at the top of its travel")),
        "faders",
        f"Track {n} volume" if n < 9 else "Master volume",
        manual_ref="12",
        slot=dict(x=float(x), y0=188.0, y1=242.18, w=2.44),
        h_seat=round(CAP_GAP - t0, 2),
        **(dict(label="MASTER") if n == 9 else {}),
    )
P.put(
    "xfader_cap",
    "crossfader.fader",
    m(347.24, 236.42, "middle of the cap, drawn at the A end"),
    "crossfader",
    "Crossfader, drawn at the A end",
    slot=dict(
        y=236.39,
        x0=T4(342.6, "left end, hidden by the cap in the drawing; symmetric to the right end", 0.5),
        x1=T4(396.96, "right end"),
        w=T4(2.42, "y 235.18 to 237.60"),
    ),
    orientation="horizontal",
    side_labels=["A", "B"],
    centre_position=T4(369.80, "middle line"),
    manual_ref="27",
)
P.put("usb_b", "rear.usb", USB, "rear", "USB to the computer, also the power supply", face="rear", label="USB", manual_ref="1")
P.put("jack_635", "rear.footswitch", JACK, "rear", "Foot switch", face="rear", label="FS", manual_ref="3")
P.put("power_button", "rear.power", PWR, "rear", "Power button", face="rear", manual_ref="2")
P.put("lock_slot", "rear.lock", LOCK, "rear", "Security lock slot", face="rear", manual_ref="4")

# ---- 5. printing: boxes round the letters, read from the letter outlines of the drawing ---------------------------------------
t = lambda s, *b, **k: P.text(s, list(b), "G4", color=k.pop("color", WHITE), **k)
for s, *b in (
    ("PLAY", 333.37, 26.97, 340.51, 29.09),
    ("RECORD", 363.09, 26.91, 375.13, 29.14),
    ("SESSION", 395.07, 26.91, 407.20, 29.14),
    ("PAN", 302.12, 31.95, 307.57, 34.08),
    ("SCENE", 269.68, 34.99, 278.09, 36.97),
    ("LAUNCH", 268.75, 37.93, 279.06, 39.91),
    ("SENDS", 300.16, 50.34, 309.69, 52.56),
    ("METRONOME", 327.63, 50.34, 346.31, 52.56),
    ("TAP TEMPO", 360.88, 50.34, 377.10, 52.56),
    ("TEMPO", 396.11, 52.22, 406.17, 54.45),
    ("USER", 301.21, 68.12, 308.71, 70.34),
    ("NUDGE -", 331.58, 68.12, 343.13, 70.34),
    ("NUDGE +", 363.06, 68.11, 375.39, 70.34),
    ("DEVICE CONTROL", 339.33, 83.27, 366.93, 85.74),
    ("STOP ALL CLIPS", 263.98, 115.83, 283.99, 117.81),
    ("CLIP", 4.53, 123.44, 10.00, 125.42),
    ("STOP", 3.92, 125.92, 10.56, 127.90),
    ("MASTER", 268.24, 134.26, 279.93, 136.48),
    ("CUE LEVEL", 266.44, 151.99, 281.74, 154.21),
    ("MASTER", 268.24, 179.03, 279.93, 181.25),
    ("DEVICE", 316.01, 163.81, 324.95, 165.79),
    ("BANK", 381.72, 163.81, 388.75, 165.79),
    ("DEV. ON/OFF", 296.70, 181.57, 312.70, 184.01),
    ("DEV. LOCK", 330.25, 181.57, 343.38, 184.01),
    ("CLIP/DEV. VIEW", 359.59, 181.57, 378.91, 184.01),
    ("DETAIL VIEW", 393.34, 181.57, 408.88, 184.01),
    ("BANK", 397.50, 199.58, 405.40, 201.70),
    ("BANK SELECT", 305.01, 218.83, 324.49, 221.06),
):
    t(s, *b)
for n, (a, b) in enumerate(
    (
        (20.56, 21.74),
        (52.47, 54.38),
        (84.62, 86.57),
        (116.78, 118.75),
        (148.95, 150.89),
        (181.16, 183.10),
        (213.37, 215.26),
        (245.47, 247.43),
    ),
    1,
):
    t(str(n), a, 133.9, b, 136.75)
for n, (x, y) in enumerate([(x, y) for y in (114.79, 147.40) for x in (304.3, 336.6, 369.0, 401.4)], 1):
    t(str(n), x - (0.55 if n == 1 else 0.95), y, x + (0.55 if n == 1 else 0.95), y + 2.57)
for n, (x, y) in enumerate([(x, y) for y in (157.09, 175.30) for x in (313.6, 346.0, 378.3, 410.5)], 1):
    t(str(n), x - (0.55 if n == 1 else 0.95), y, x + (0.55 if n == 1 else 0.95), y + 2.57)
for n, (x0, word) in enumerate(zip((15.28, 47.43, 79.58, 111.74, 143.89, 176.05, 208.20, 240.35), QUANT)):
    box = [x0, 148.61, x0 + 12.56, 151.82]
    wide = {"NONE": 7.8, "1/4": 3.9, "1/8": 3.9, "1/16": 5.3}.get(word, 9.8)
    P.print(
        "printed_fill",
        box,
        "G4",
        color=WHITE,
        corner_r=0.5,
        note="white box; the word is left free in it, so it shows the black of the cover",
    )
    t(word, x0 + 6.28 - wide / 2, 149.17, x0 + 6.28 + wide / 2, 151.28, color="#17181a")
P.print(
    "printed_fill",
    [362.78, 199.66, 375.33, 202.97],
    "G4",
    color=WHITE,
    corner_r=0.5,
    note="white box; the word is left free in it",
)
t("SHIFT", 365.41, 200.25, 373.04, 202.36, color="#17181a")
for word, x0, lx0, lx1 in (("A", 344.68, 345.74, 348.69), ("B", 389.78, 391.23, 393.77)):
    P.print(
        "printed_fill",
        [x0, 217.19, x0 + 5.12, 222.31],
        "G4",
        color=WHITE,
        corner_r=0.81,
        note="white box; the letter is left free in it",
    )
    t(word, lx0, 218.2, lx1, 221.2, color="#17181a")
P.print(
    "printed_lines",
    [346.99, 224.88, 392.62, 247.86],
    "G4",
    points=[
        [347.24, 224.88, 347.24, 235.18],
        [347.24, 237.60, 347.24, 247.86],
        [392.36, 224.88, 392.36, 235.18],
        [392.36, 237.60, 392.36, 247.86],
    ],
    line_mm=0.5,
    color=WHITE,
    note="end lines of the crossfader",
)
P.print(
    "printed_lines",
    [369.45, 224.88, 370.15, 247.86],
    "G4",
    points=[[369.80, 224.88, 369.80, 235.18], [369.80, 237.60, 369.80, 247.86]],
    line_mm=0.7,
    color=WHITE,
    note="middle line of the crossfader",
)
P.print(
    "printed_lines",
    [35.79, 142.60, 264.57, 142.77],
    "G4",
    points=[
        [a, 142.69, b, 142.69]
        for a, b in (
            (35.79, 39.37),
            (67.94, 71.54),
            (100.07, 103.67),
            (132.22, 135.83),
            (164.36, 167.96),
            (196.53, 200.13),
            (228.67, 232.27),
            (260.82, 264.57),
        )
    ],
    line_mm=0.17,
    color=WHITE,
    note="thin line that joins the select keys",
)


def path(points, note):
    P.print(
        "printed_path",
        [
            min(p[0] for p in points) - 0.09,
            min(p[1] for p in points) - 0.09,
            max(p[0] for p in points) + 0.09,
            max(p[1] for p in points) + 0.09,
        ],
        "G4",
        points=r2(points),
        line_mm=0.18,
        color=WHITE,
        note=note,
    )


A9 = lambda x, y, r, a0, a1: [[x + r * cos(a), y + r * sin(a)] for a in ((a0, (2 * a0 + a1) / 3, (a0 + 2 * a1) / 3, a1))]
path(
    [[261.39, 7.13]] + A9(263.53, 8.13, 1.0, -90, 0) + A9(263.53, 34.73, 1.0, 0, 90) + [[261.39, 35.73]],
    "bracket right of the eight assignable knobs",
)
path([[264.62, 32.42], [291.80, 32.42]], "line from that bracket to the mode keys")
path(
    [[294.98, 29.29]] + A9(292.84, 30.29, 1.0, 270, 180) + A9(292.84, 79.96, 1.0, 180, 90) + [[294.98, 80.96]],
    "bracket left of PAN, SENDS and USER",
)
path(
    [[323.64, 50.46]] + A9(324.64, 48.32, 1.0, 180, 270) + A9(413.66, 48.32, 1.0, -90, 0) + [[414.66, 50.46]],
    "bracket over METRONOME to TEMPO",
)
path([[291.87, 87.59]] + A9(292.87, 85.45, 1.0, 180, 270) + [[335.64, 84.45]], "left half of the bracket over the device knobs")
path([[369.42, 84.45]] + A9(413.79, 85.45, 1.0, -90, 0) + [[414.79, 87.59]], "right half of the bracket over the device knobs")
AL = [[6.26, 1.59], [1.08, 1.59], [2.94, 0.35], [2.70, 0], [0, 1.81], [2.70, 3.62], [2.94, 3.27], [1.08, 2.02], [6.26, 2.02]]
for word, x0, left in (("left", 301.55, 1), ("right", 333.24, 0), ("left", 366.15, 1), ("right", 397.85, 0)):
    L = r2([x0 + (a if left else 6.26 - a), 162.99 + b] for a, b in AL)
    P.print("printed_icon", [x0, 162.99, x0 + 6.26, 166.61], "G4", icon=f"arrow, {word}", outline=L, color=WHITE)
# signs on the keys
for c, x in enumerate(COL, 1):
    x1, x2 = x - 8.04, x + 8.03
    t(str(c), x1 - (0.75 if c == 1 else 1.2), 156.97, x1 + (0.75 if c == 1 else 1.2), 160.50, color="#a9b1b6", on=f"track_on.{c}")
    t("A", x2 - 3.93, 157.05, x2 - 0.99, 160.12, color="#a9b1b6", on=f"crossfade.{c}")
    t("B", x2 + 1.37, 157.05, x2 + 3.91, 160.12, color="#a9b1b6", on=f"crossfade.{c}")
    P.print("printed_line", [x2 - 0.10, 156.7, x2 + 0.14, 160.8], "G4", color="#a9b1b6", on=f"crossfade.{c}")
    t("S", x1 - 1.25, 171.01, x1 + 1.25, 174.52, color="#a9b1b6", on=f"solo.{c}")
for id, icon, L in (
    ("cursor.up", "chevron, up", ((312.11, 196.86), (314.71, 194.95), (317.31, 196.86))),
    ("cursor.down", "chevron, down", ((312.11, 211.72), (314.71, 213.63), (317.31, 211.72))),
    ("cursor.left", "chevron, left", ((303.26, 202.71), (300.80, 204.29), (303.26, 205.87))),
    ("cursor.right", "chevron, right", ((326.16, 202.71), (328.60, 204.29), (326.16, 205.87))),
):
    P.print(
        "printed_path",
        [min(a for a, _ in L) - 0.2, min(b for _, b in L) - 0.2, max(a for a, _ in L) + 0.2, max(b for _, b in L) + 0.2],
        "G4",
        points=r2(L),
        line_mm=0.45,
        color=WHITE,
        on=id,
        note=icon
        + (
            ". The test unit (BDET) agrees with the drawing; the maker picture HERO shows a taller, narrower sign: follow the drawing"
            if id in ("cursor.left", "cursor.right")
            else ""
        ),
    )
# engraved marks beside the faders: three heights, in every bridge between two troughs
BR = (
    [(8.30, 10.43)]
    + [(a + 22.16, a + 32.14) for a in (10.43, 42.57, 74.72, 106.87, 139.02, 171.16, 203.31)]
    + [(257.62, 262.58), (284.74, 286.9)]
)
for y0, y1 in ((192.02, 192.88), (201.42, 201.92), (237.35, 237.85)):
    for a, b in BR:
        P.print(
            "recess",
            [a, y0, b, y1],
            "G4",
            corner_r=0.05,
            shape="flat groove about 0.3 mm deep (est), same colour as the cover",
            note="engraved mark of the fader travel, black on black",
        )
P.brand([330.0, 8.9, 408.2, 20.0], "G4", "model name, white")
P.brand([294.8, 233.0, 335.0, 245.4], "G4", "maker name in low relief, black on black")
P.brand([34.4, 14.1, 70.9, 25.4], "FRONT", "maker name on the front wall, silver-white", face="front")
P.brand([352.5, 16.2, 398.9, 23.3], "FRONT", "partner name with its sign on the front wall, silver-white", face="front")
P.brand([355.5, 15.6, 409.4, 23.0], "REAR", "partner name with its sign on the rear wall, white", face="rear")
P.brand([11.3, 13.8, 139.6, 26.0], "REAR", "maker name and model name on the rear wall, white", face="rear")
for word, b in (("USB", USB_TXT), ("FS", FS_TXT)):
    P.text(word, b, "REAR", face="rear", color=WHITE)

# ---- 6. spare parts, proof and words -----------------------------------------------------------------------------------------
SHOP = "https://www.mpcstuff.com/akai-apc40-mkii-spare-parts-and-accessories/"
for parts, number, src, shows in (
    ("fader_cap", "MPCBSKN", "SP_CAP", "the fader cap alone: saddle shape, white line over the top and the end"),
    ("knob", "1APT15106150", "SP_KNOB", "the knob cap alone"),
    (["key_small"], "1APT1110685", "SP_KEY", "the clear function key alone"),
    (["cursor_side", "cursor_up"], "1APT151063901", "SP_CUR", "the four cursor keys on their carrier"),
    (["fader_trough", "xfader_cap"], "1AVRS10304533", "SP_POT", "the slide pot below a fader"),
    (["well_ring", "well_plain"], "1A0-09-0044", "SP_ENC", "the encoder below a knob"),
    (
        ["usb_b", "jack_635", "power_button"],
        "1ATWPC13A00101",
        "SP_MAIN",
        "the main board with USB socket, foot switch jack and power switch",
    ),
    (
        ["key_clip", "key_scene", "key_select", "key_stop", "key_number"],
        "1ATWPC13A00201",
        "SP_TOP",
        "the top board with the switches of all keys, the encoders and slide pots",
    ),
):
    P.spare(parts, number, P.src[src]["url"], SHOP, shows)
P.parts["lamp_ring"]["references"].append(P.ref(("SP_RING", "shop picture of the ring, sold for this unit")))
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json")
for k, f in (("HERO", "cam-hero"), ("BDET", "cam-bdet"), ("BBACK", "cam-bback"), ("ANG", "cam-ang"), ("HERO2", "cam-hero2")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(
            k,
            f"work/{f}.json",
            note="the lens bend was taken out of the picture before the camera was used (lens_bend_k1, tools/helpers/plane.py); on the untouched picture places near the corners lie up to 1.5 % of its width further in or out",
        )
P.gaps = GAPS
P.brief = dict(
    summary="A flat black controller over a thin red lower half: 16 slender fluted knobs with rings of amber lamp bars, a field of 45 glowing keys, nine faders in sunk troughs and a crossfader.",
    start_from="akai-fire: the same knob cap, small and large keys, foot and case construction. akai-force: the same crossfader cap.",
    new_shapes=[
        "Saddle-shaped fader cap with a white line.",
        "Fader trough with sloped ends.",
        "Fan of 15 lamp bars round a knob.",
        "Four-way cursor block with a hollow middle.",
        "Clip stop keys in sunk recesses.",
        "Rear apron and red tab behind the sockets.",
    ],
)
P.play = [
    "Clip keys glow in the colour of the clip; pressing one starts it. Scene keys start a whole row.",
    "Stop keys stop one track, the one at the right stops all.",
    "Track select keys light the chosen track; with SHIFT held they choose the quantization printed below them.",
    "PAN, SENDS and USER choose what the eight upper knobs do; the lamps show the value.",
    "The eight right knobs control the chosen device; the keys below them move between devices and banks.",
    "SHIFT with the keys 1 to 8 calls up a bank of the device.",
    "The cursor keys move the 8 x 5 window; with BANK lit they move by a whole page.",
    "PLAY, RECORD and SESSION light the lamp above them.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
