# ---- 1. sources ------------------------------------------------------------------------------------------------------------
M = "manual/245272_Reloop_IM.pdf"
P.source(
    "TOP",
    M,
    page=5,
    title="Instruction manual p.5: top view, the maker's drawing, true to scale (the drawings of p.5 are one picture of 1,674 x 3,267 px)",
    tag="drw",
    tol=0.1,
)
P.source("FRONT_D", M, page=5, title="Instruction manual p.5: front view, drawing true to scale", tag="drw", tol=0.1)
P.source("REAR_D", M, page=5, title="Instruction manual p.5: rear view, drawing true to scale", tag="drw", tol=0.1)
P.source("NAMES", M, page=12, title="Instruction manual p.12: names of the 59 controls, sockets and display fields")
P.source("USE", M, page=13, title="Instruction manual p.13: crossfader, microphones, monitoring, master, effects")
P.source("SPEC", M, page=15, title="Instruction manual p.15: technical data")
P.source(
    "SETUP",
    "reloop_reloop_rmx-95_setup_examples.jpg",
    title="Maker's drawing of the rear and front with cables",
    tag="drw",
    tol=0.3,
)
P.source(
    "CAD44",
    url="https://www.reloop.com/media/catalog/product/pdf/2/4/3/243591_Reloop_IM.pdf",
    page=2,
    kind="manual",
    title="Instruction manual of the sister mixer RMX-44 BT p.2: the maker's CAD of the same knobs, fader cap and slide switch as a vector drawing",
    tag="drw",
    tol=0.05,
)
P.source(
    "TP",
    "photo/reloop_245272_Reloop_TP.jpg",
    title="Maker render, straight from above, all lights on, 1,800 px",
    tag="photo",
    tol=0.15,
)
P.source(
    "PP",
    "photo/reloop_245272_Reloop_PP.jpg",
    title="Maker render, three-quarter view from the front right, 1,800 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "AB1",
    "photo/reloop_245272_Reloop_AB1.jpg",
    title="Maker render, three-quarter view from the front left, 1,800 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "BA", "photo/reloop_245272_Reloop_BA.jpg", title="Maker render, rear wall and top from behind, 1,800 px", tag="photo", tol=0.2
)
P.source(
    "AB2",
    "photo/reloop_245272_Reloop_AB2.jpg",
    title="Maker render, rear wall and one end from low down, 1,800 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "AB3",
    "photo/reloop_245272_Reloop_AB3.jpg",
    title="Maker render, close: display, master meter, keys and trimmers",
    tag="photo",
    tol=0.2,
)
P.source(
    "AB4",
    "photo/reloop_245272_Reloop_AB4.jpg",
    title="Maker render, close: front left corner, crossfader plate, fader caps",
    tag="photo",
    tol=0.2,
)
P.source("AB6", "photo/reloop_245272_Reloop_AB6.jpg", title="Maker render, close: sockets of the rear", tag="photo", tol=0.3)
P.source(
    "REAL",
    "photo/bonedo_01_Reloop_RMX_95-51165.jpg",
    title="Magazine photo of a real unit (first edition), three-quarter view from the front left with the left end, 2,560 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "REAL_REAR",
    "photo/thedjhookup_rmx95_image3.jpg",
    title="Shop photo of a real unit (first edition), rear wall straight on, 1,920 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "REAL_TOP",
    "photo/thedjhookup_rmx95_image1.jpg",
    title="Shop photo of a real unit (first edition), switched off, from the front above, 1,920 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "VIDEO", "photo/nitrocdn_resonance.jpg", title="Picture from a review video: a real unit switched on, straight from above"
)
P.source(
    "FR",
    "photo/thedjhookup_245272_reloop_fr.jpg",
    title="Maker render of the first edition from the front, 1,800 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "USED_REAR",
    "photo/marktplaats_a5cb63d5-5e43-4274-9165-c877118f3172.jpg",
    title="Photo of a used unit (first edition) from behind and above",
)
P.source(
    "USED_TOP",
    "photo/marktplaats_93c51945-bac4-4b93-b6b3-6b251a415a00.jpg",
    title="Photo of a used unit (first edition), switched off, from above",
)
for k, n, what in (
    ("TH_FRONT", 18856492, "front wall straight on"),
    ("TH_FL", 18856520, "three-quarter view from the front left with the left end"),
    ("TH_FR", 18856517, "three-quarter view from the front right with the right end"),
    ("TH_CORNER", 18856497, "front left part from above, close"),
    ("TH_REAR", 18856498, "rear wall straight on"),
    ("TH_BOTTOM", 18856507, "underside straight on"),
    ("TH_XF", 18856508, "crossfader part from the front left"),
    ("TH_BACK", 18856519, "rear and top from behind"),
    ("TH_TOP", 18856542, "straight from above, switched on"),
    ("TH_KNOBS", 18856547, "knobs, filter rings, CUE keys and meters, close"),
    ("TH_CAPS", 18856552, "fader caps, FX FREQUENCY, EQ PRESET and FX ON, close"),
    ("TH_DISP", 18856557, "display, master knob, round keys and trimmers, close"),
    ("TH_OFF", 20366701, "three-quarter view, switched off, with its cables"),
):
    P.source(
        k,
        f"photo/thomann_{n}.jpg",
        title=f"Shop studio photo of a real unit (first edition), 3,000 px: {what}",
        tag="photo",
        tol=0.4,
    )
for k, n, what, tol_ in (
    ("TPS_TOP", "0_januar22708n", "straight from above, switched on, 4,698 px", 0.15),
    ("TPS_REAR", "0_januar22710n", "rear wall straight on, 4,984 px", 0.15),
    ("TPS_XF", "0_januar22721n", "crossfader, its plate and the front edge from the front left, close, 4,884 px", 0.3),
    ("TPS_DISP", "0_januar22728n", "display, MASTER LEVEL and filter knobs, close, 5,492 px", 0.3),
    ("TPS_HERO", "1_januar22735", "whole mixer from the front, 3,460 px", 0.3),
):
    P.source(
        k,
        f"photo/thomann_tps_2866_567261_{n}.jpg",
        title=f"Shop studio photo of a real unit (first edition): {what}",
        tag="photo",
        tol=tol_,
    )
P.source(
    "CAPS",
    "photo/reloop_231170_Reloop_PP.jpg",
    title="Maker photo, fader caps of the RMX mixers on their own (part 231170): both sides, relief, underside",
    tag="photo",
    tol=0.3,
)
P.source(
    "KNOBS",
    "photo/reloop_231175_Reloop_PP.jpg",
    title="Maker photo, knob caps of the RMX mixers on their own (part 231175): side, flutes, underside with its D-shaped hole",
    tag="photo",
    tol=0.3,
)
P.source(
    "XFPART",
    "photo/reloop_234052_Reloop_PP.jpg",
    title="Maker photo, spare crossfader for the RMX mixers (part 234052): body, lever, cable, cap taken off, 2,953 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "XFCAP",
    "photo/reloop_234052_Reloop_AB1.jpg",
    title="Maker photo, spare crossfader with its cap, from the side, 2,506 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "XFGUIDE",
    "manual/234052_Reloop_IM.pdf",
    page=1,
    title="Maker's guide to changing the crossfader: photos of an opened RMX mixer",
)
P.source(
    "PAGE", url="https://www.reloop.com/reloop-rmx-95", title="Maker's product page: size, weight, sockets, finish", kind="page"
)
P.source(
    "NEWS",
    url="https://www.digitaldjtips.com/2023/01/reloop-rmx-95-is-a-new-fully-featured-digital-club-mixer/",
    title="News page of January 2023 on the launch of the mixer",
    kind="page",
)
T, F, R = P.drawing("work/top.json", "TOP"), P.drawing("work/front.json", "FRONT_D"), P.drawing("work/rear.json", "REAR_D")
t = lambda v, how, tol=0.1: drw(v, "TOP", how, tol)
f = lambda v, how, tol=0.1: drw(v, "FRONT_D", how, tol)
r = lambda v, how, tol=0.1: drw(v, "REAR_D", how, tol)
c = lambda v, how, tol=0.05: drw(v, "CAD44", how, tol)
p = lambda v, src, how, tol=0.2: photo(v, src, how, tol)
NUM = lambda *v: [round(float(q), 3) for q in v]
