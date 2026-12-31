# ---- 1. sources ------------------------------------------------------------------------------------------------------------
M = "manual/232553_Reloop_IM.pdf"
P.source(
    "TOP",
    M,
    page=4,
    title="Instruction manual p.4: top view, drawing true to scale (picture of 975 x 1,167 px)",
    tag="drw",
    tol=0.1,
)
P.source(
    "FRONT_D", M, page=5, title="Instruction manual p.5: front view, drawing true to scale (975 px wide)", tag="drw", tol=0.1
)
P.source("REAR_D", M, page=5, title="Instruction manual p.5: rear view, drawing true to scale (975 px wide)", tag="drw", tol=0.1)
P.source(
    "DISP_D", M, page=5, title="Instruction manual p.5: the display window with every word and figure lit", tag="drw", tol=0.1
)
P.source("NAMES", M, page=15, title="Instruction manual p.15: names of the 57 controls, sockets and display fields")
P.source("USE", M, page=16, title="Instruction manual p.16: connections, equaliser, filter, faders")
P.source("USE2", M, page=17, title="Instruction manual p.17: fader start, microphone, headphones, master, effects")
P.source("FXS", M, page=18, title="Instruction manual p.18: what each effect does with TIME, LEVEL/DEPTH and BEAT")
P.source("SPEC", M, page=20, title="Instruction manual p.20: technical specifications")
P.source(
    "CAD44",
    url="https://www.reloop.com/media/catalog/product/pdf/2/4/3/243591_Reloop_IM.pdf",
    page=2,
    kind="manual",
    title="Instruction manual of the sister mixer RMX-44 BT p.2: the maker's CAD of the same knobs, fader cap and slide switch as a vector drawing",
    tag="drw",
    tol=0.05,
)
P.source("TP", "232553_Reloop_TP.jpg", title="Maker photo, straight from above, 1800 px", tag="photo", tol=0.2)
P.source("PP", "232553_Reloop_PP.jpg", title="Maker photo, three-quarter view from the front left, 1800 px", tag="photo", tol=0.3)
P.source("BA", "232553_Reloop_BA.jpg", title="Maker photo, rear wall and top from behind, 1800 px", tag="photo", tol=0.2)
P.source("FXPIC", "detail_fx.jpg", title="Maker photo, effect section from above")
P.source("EQPIC", "detail_eq.jpg", title="Maker photo, gain, equaliser and filter knobs from above")
P.source("DISPIC", "detail_display.jpg", title="Maker photo, the display lit")
P.source("SETUP", "reloop_rmx60_setup_example.jpg", title="Maker drawing, rear, front and left strip of the top with cables")
P.source(
    "XFCAP",
    "234052_Reloop_PP.jpg",
    title="Maker photo, spare crossfader for the RMX mixers with the same cap shape, 2953 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "XFCAP2", "234052_Reloop_AB1.jpg", title="Maker photo, spare crossfader, cap from the side, 2506 px", tag="photo", tol=0.3
)
P.source(
    "XFGUIDE", "234052_Reloop_IM.pdf", page=1, title="Maker's guide to changing the crossfader: photos of an opened RMX mixer"
)
P.source(
    "COVER", "239067_Reloop_PP.jpg", title="Maker photo, dust cover on the sister unit RMX-90 DVS: front, right end and feet"
)
for k, n, t in (
    ("TH_FRONT", 9928521, "front wall and top from the front above"),
    ("TH_FR", 9928526, "three-quarter view from the front right"),
    ("TH_FL", 9928531, "three-quarter view from the front left"),
    ("TH_BACK", 9928536, "rear wall and top from behind"),
    ("TH_REAR", 9928541, "rear wall straight on"),
    ("TH_TOP", 9928546, "straight from above, switched on"),
    ("TH_L1", 9928551, "front left corner with the left end"),
    ("TH_L2", 9928556, "left end from behind above"),
    ("TH_R1", 9928561, "right end from behind above"),
    ("TH_R2", 9928571, "front right corner with the right end"),
    ("TH_FXON", 9928566, "front right corner of the top, keys switched off"),
    ("TH_RL", 9928576, "rear left part, close"),
    ("TH_RR", 9928581, "rear right part, close"),
):
    P.source(
        k, f"thomann_{n}.jpg", title=f"Thomann studio photo of a real unit, earlier printing, 3,000 px: {t}", tag="photo", tol=0.2
    )
for k, n, t in (  # test of the magazine bonedo.de: a real unit, 2,048 px, real lens
    ("BO_LEFT", "09-Headphone-Section", "left column of the top, close, keys off"),
    ("BO_FRONT", "10-Headphone-Out2-und-Mic-In2", "front wall and top from the front"),
    ("BO_REAR", "11-Backpanel-total", "rear wall and top from behind"),
    ("BO_REAR2", "12-Backpanel-nah-schraeg", "rear wall at an angle, close"),
    ("BO_FILTER", "13-Cue-und-Filter-Schuss-von-unten", "channel strips from the player's side"),
    ("BO_FX", "15-FX-von-oben-alles", "effect column from above, keys off"),
    ("BO_FXON", "17-FX-On-Button", "FX ON key off, EQ CURVE switch, TIME and LEVEL/DEPTH knobs, close"),
    ("BO_ANGLE", "01-Teaser", "left end, front wall and top"),
):
    P.source(k, f"{n}-2048x1205.jpg", title=f"Test photo of a real unit (bonedo.de), 2,048 px: {t}", tag="photo", tol=0.3)
P.source(
    "UNDER",
    "17976444385500xjk2zh555.jpg",
    title="Photo of a used unit: underside at the rear wall with rating plate, import label and one pressed dish",
    tag="photo",
    tol=1.0,
)
P.source("SHOP", url="https://www.thomann.de/be/reloop_rmx_60_digital.htm", title="Shop page: size, weight, sockets", kind="page")
T, F, R = P.drawing("work/top.json", "TOP"), P.drawing("work/front.json", "FRONT_D"), P.drawing("work/rear.json", "REAR_D")
t = lambda v, how, tol=0.1: drw(v, "TOP", how, tol)
f = lambda v, how, tol=0.1: drw(v, "FRONT_D", how, tol)
r = lambda v, how, tol=0.1: drw(v, "REAR_D", how, tol)
c = lambda v, how, tol=0.05: drw(v, "CAD44", how, tol)
NUM = lambda *v: [round(float(q), 3) for q in v]
