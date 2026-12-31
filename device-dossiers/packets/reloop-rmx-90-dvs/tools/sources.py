# ---- 1. sources ------------------------------------------------------------------------------------------------------------
M, M80 = "manual/232554_Reloop_IM.pdf", "manual/224791_Reloop_IM.pdf"
P.source(
    "TOP",
    M,
    page=4,
    title="Instruction manual p.4: top view, the maker's drawing, true to scale (picture of 1,032 x 1,182 px)",
    tag="drw",
    tol=0.15,
)
P.source("FRONT_D", M, page=5, title="Instruction manual p.5: front view, drawing true to scale", tag="drw", tol=0.15)
P.source("REAR_D", M, page=5, title="Instruction manual p.5: rear view, drawing true to scale", tag="drw", tol=0.15)
P.source(
    "DISP_D", M, page=5, title="Instruction manual p.5: the display window with every word and figure lit", tag="drw", tol=0.15
)
P.source("NAMES", M, page=15, title="Instruction manual p.15: names of the 58 controls, sockets and display fields")
P.source("USE", M, page=16, title="Instruction manual p.16: connections, equaliser, filter, faders")
P.source("USE2", M, page=17, title="Instruction manual p.17: fader start, microphone, headphones, master, effects")
P.source("FXS", M, page=18, title="Instruction manual p.18: what each effect does")
P.source("SPEC", M, page=42, title="Instruction manual p.42: technical specifications")
P.source(
    "TOP80",
    M80,
    page=4,
    title="Instruction manual of the sister mixer RMX-80 Digital p.4: top view of the same case, knobs, caps and keys, drawing at double resolution",
    tag="drw",
    tol=0.1,
)
P.source(
    "WALL80",
    M80,
    page=5,
    title="Instruction manual of the sister mixer RMX-80 Digital p.5: front and rear view of the same case, drawing at double resolution",
    tag="drw",
    tol=0.1,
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
    "TP", "photo/reloop_232554_Reloop_TP.jpg", title="Maker photo, straight from above, lights on, 2,953 px", tag="photo", tol=0.2
)
FLAT = "; the measured copy has the curve of the lens taken out"
P.source("PP", "work/und-PP.jpg", title="Maker photo, three-quarter view from the front right" + FLAT, tag="photo", tol=0.3)
P.source("AB1", "work/und-AB1.jpg", title="Maker photo, three-quarter view from the front left" + FLAT, tag="photo", tol=0.3)
P.source("FR", "work/und-FR.jpg", title="Maker photo, front wall" + FLAT, tag="photo", tol=0.25)
P.source("BA", "work/und-BA.jpg", title="Maker photo, rear wall" + FLAT, tag="photo", tol=0.25)
P.source(
    "DSPP",
    "work/und-DSPP.jpg",
    title="Maker photo of a real unit, switched off under a clear dust cover, from the front right" + FLAT,
    tag="photo",
    tol=0.3,
)
P.source(
    "DSTP",
    "photo/reloop_239067_Reloop_TP.jpg",
    title="Maker photo of a real unit, switched off under a clear dust cover, straight from above, 2,953 px",
    tag="photo",
    tol=0.3,
)
P.source("FXPIC", "photo/reloop_detail_fx.jpg", title="Maker photo, display window and effect section, close")
P.source("EQPIC", "photo/reloop_detail_extensive_options.jpg", title="Maker photo, channel strips, close")
P.source("XFPIC", "photo/reloop_detail_innofader.jpg", title="Maker photo, crossfader plate, close")
P.source("USBPIC", "photo/reloop_detail_usb.jpg", title="Maker photo, USB sockets on the rear, close")
P.source("REN_F", "photo/reloop_general_2.jpg", title="Maker render, front wall and top from the front")
P.source("REN_R", "photo/reloop_highlight.jpg", title="Maker render, left two thirds of the rear wall")
P.source("DYK", "photo/reloop_dyk_rmx_90_club_setup.jpg", title="Maker photo, gain knobs, meters and display, close and tilted")
P.source("CASEPIC", "photo/reloop_242077_Reloop_AB2.jpg", title="Maker photo, the mixer in a transport case: front wall")
P.source(
    "KNOBS",
    "photo/reloop_231175_Reloop_PP.jpg",
    title="Maker photo, knob caps of the RMX mixers on their own: side, flutes, underside with its D-shaped hole",
    tag="photo",
    tol=0.3,
)
P.source(
    "CAPS",
    "photo/reloop_231170_Reloop_PP.jpg",
    title="Maker photo, fader caps of the RMX mixers on their own: both sides, relief, underside",
    tag="photo",
    tol=0.3,
)
P.source(
    "CAPCHART",
    "manual/Reloop-knobs_and_caps_compatibility_2020.pdf",
    page=1,
    title="Maker's chart: which knob and fader caps fit which unit, the RMX-90 DVS among them",
)
P.source(
    "XFCAP",
    "photo/reloop_234052_Reloop_PP.jpg",
    title="Maker photo, spare crossfader for the RMX mixers: lever, body, cap taken off, 2,953 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "XFCAP2",
    "photo/reloop_234052_Reloop_AB1.jpg",
    title="Maker photo, spare crossfader for the RMX mixers with its cap, from the side",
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
    "TP80",
    "photo/reloop_224791_Reloop_TP.jpg",
    title="Maker photo of the sister mixer RMX-80 Digital, straight from above: same case, knobs and caps",
)
P.source(
    "PP80",
    "photo/reloop_224791_Reloop_PP.jpg",
    title="Maker photo of the sister mixer RMX-80 Digital, three-quarter view: same case, knobs and caps",
)
P.source(
    "BA80",
    "photo/reloop_224791_Reloop_BA.jpg",
    title="Maker photo of the sister mixer RMX-80 Digital, rear: same sockets and screws",
)
P.source(
    "PAGE",
    url="https://www.reloop.com/reloop-rmx-90-dvs",
    title="Maker's product page: size, weight, sockets, finish",
    kind="page",
)
P.source(
    "SERATO", url="https://serato.com/dj/hardware/reloop-rmx-90-dvs", title="Software partner's page about the mixer", kind="page"
)
P.source(
    "NEWS",
    url="https://djtechtools.com/2017/01/17/reloop-launching-rmx-90-dvs-mixer-namm-2017/",
    title="Magazine news of 17 January 2017: the mixer is shown at the NAMM show",
    kind="page",
)
t = lambda v, how, tol=0.15: drw(v, "TOP+TOP80", how, tol)  # own and sister drawing agree within 0.15 mm: the mean of both
f = lambda v, how, tol=0.15: drw(v, "FRONT_D+WALL80", how, tol)
r = lambda v, how, tol=0.15: drw(v, "REAR_D+WALL80", how, tol)
c = lambda v, how, tol=0.1: drw(v, "CAD44", how, tol)
p = lambda v, how, tol=0.2, src="TP": photo(v, src, how, tol)
box = lambda name: {q["id"]: q for q in json.load(open(f"{RAW}/work/{name}.json"))["features"]}
