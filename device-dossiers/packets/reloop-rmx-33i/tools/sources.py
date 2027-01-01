# ---- 1. sources ------------------------------------------------------------------------------------------------------------
M = "manual/232340_Reloop_IM.pdf"
P.source(
    "TOP_D",
    M,
    page=12,
    title="Instruction manual p.12: top view, drawing true to scale (picture of 975 x 1,362 px, 3.84 px per mm)",
    tag="drw",
    tol=0.1,
)
P.source(
    "FRONT_D",
    M,
    page=13,
    title="Instruction manual p.13: front view, drawing true to scale (858 px wide, 3.36 px per mm)",
    tag="drw",
    tol=0.1,
)
P.source(
    "REAR_D",
    M,
    page=13,
    title="Instruction manual p.13: rear view, drawing true to scale (858 px wide, 3.37 px per mm); it still shows a GND post on channel 3 that the real mixer does not have",
    tag="drw",
    tol=0.1,
)
P.source("NAMES", M, page=13, title="Instruction manual p.13: names of the 35 controls and sockets, in English")
P.source("USE", M, page=14, title="Instruction manual p.14: connections, inputs, equaliser, faders, in English")
P.source("USE2", M, page=15, title="Instruction manual p.15: microphone, headphones, iPAD split, effects, in English")
P.source(
    "SPEC",
    M,
    page=8,
    title="Instruction manual p.8: technical data with size and weight (German page; the English one has no size)",
)
P.source("SPEC_EN", M, page=16, title="Instruction manual p.16: technical data, in English")
P.source(
    "CAD44",
    "manual/243591_Reloop_IM.pdf",
    page=2,
    title="Instruction manual of the sister mixer RMX-44 BT p.2: the maker's CAD of the same knobs, fader cap and slide switch as a vector drawing",
    tag="drw",
    tol=0.05,
)
P.source(
    "TP",
    "reloop_232340_Reloop_TP.jpg",
    title="Maker photo, straight from above, everything lit, 2953 px (7.3 px per mm); its rear half is stretched by about 1 percent from front to rear, so it is used for sizes of small pieces, not for places",
    tag="photo",
    tol=0.15,
)
P.source(
    "PP",
    "reloop_232340_Reloop_PP.jpg",
    title="Maker photo, three-quarter view from the front right, 2953 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "AB1",
    "reloop_232340_Reloop_AB1.jpg",
    title="Maker photo, low three-quarter view with a tablet on a stand behind the mixer, 2953 px",
    tag="photo",
    tol=0.3,
)
P.source("BA", "reloop_232340_Reloop_BA.jpg", title="Maker photo, rear wall and top from behind, 2953 px", tag="photo", tol=0.2)
P.source("FXPIC", "reloop_detail_fx.jpg", title="Maker photo, effect strip from above, close, lamps off")
P.source("EQPIC", "reloop_detail_eq.jpg", title="Maker photo, EQ CURVE switch and headphones section from above, close")
P.source(
    "XFPIC", "reloop_detail_innofader.jpg", title="Maker photo, crossfader plate with screws, slot and scale from above, close"
)
P.source(
    "HEN",
    "co_RDJPRMX33I1-ProductMain_Top.jpg",
    title="Maker photo straight from above without the stretch, FILTER and CUE lit, other keys off, meters half lit, 5.57 px per mm (Henley Audio)",
    tag="photo",
    tol=0.1,
)
P.source(
    "OFF_TOP",
    "boullard_187631-reloop-rmx-33i-reloop-66d31e4527dc4-1.jpg",
    title="Maker photo straight from above, everything switched off, 1412 x 1920 px, 5.20 px per mm (Boullard)",
    tag="photo",
    tol=0.1,
)
P.source("DW_TOP", "djworx_reloop-rmx22i-rmx33i-2.jpg", title="DJWORX test, whole mixer from the front right")
P.source(
    "DW_OPEN",
    "djworx_reloop-rmx22i-rmx33i-1.jpg",
    title="DJWORX test, top plate taken off: carrier plate, two channel faders, both crossfaders, brackets",
)
P.source(
    "DW_TRIM",
    "djworx_reloop-rmx22i-rmx33i-3.jpg",
    title="DJWORX test, both fader curve trimmers and a grey-ring knob from close by",
)
P.source(
    "DW_KEYS",
    "djworx_reloop-rmx22i-rmx33i-5.jpg",
    title="DJWORX test, effect keys, INSTANT FX knobs, slide switch and meters, lit (the two-channel sister with the same pieces)",
)
P.source("DW_FX", "djworx_reloop-rmx22i-rmx33i-7.jpg", title="DJWORX test, INSTANT FX knob with its lit lamp from close by")
P.source(
    "DW_KNOB", "djworx_reloop-rmx22i-rmx33i-9.jpg", title="DJWORX test, large knob from the side, very close: flutes and pointer"
)
P.source(
    "DW_METER",
    "djworx_reloop-rmx22i-rmx33i-10.jpg",
    title="DJWORX test, end of a level meter window from close by: bevel and lamps behind it",
)
P.source("DW_MIC", "djworx_reloop-rmx22i-rmx33i-11.jpg", title="DJWORX test, microphone and AUX sockets from close by")
P.source("DW_REV", "djworx_reloop-rmx22i-rmx33i-12.jpg", title="DJWORX test, XFADER REVERSE switch from close by")
P.source(
    "DW_LEVER", "djworx_reloop-rmx22i-rmx33i-13.jpg", title="DJWORX test, input lever of channel 2 in its slot from close by"
)
P.source(
    "DW_CAPS",
    "djworx_reloop-rmx22i-rmx33i-15.jpg",
    title="DJWORX test, fader caps from the front, very low: lever, cap and raised emblem",
)
P.source(
    "DW_REAR", "djworx_reloop-rmx22i-rmx33i-16.jpg", title="DJWORX test, rear wall of the RMX-33i with plugs in it, straight on"
)
P.source("DW_CUE", "djworx_reloop-rmx22i-rmx33i-18.jpg", title="DJWORX test, INSTANT FX knobs and CUE keys lit, low view")
P.source(
    "DW_PAIR",
    "djworx_reloop-rmx22i-rmx33i-20.jpg",
    title="DJWORX test, both sister mixers side by side: same case, one channel more",
)
P.source(
    "XFCAP",
    "reloop_234052_Reloop_PP.jpg",
    title="Maker photo, spare crossfader for the RMX mixers with the same cap shape, 2953 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "XFCAP2",
    "reloop_234052_Reloop_AB1.jpg",
    title="Maker photo, spare crossfader, cap from the side, 2506 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "XFGUIDE",
    "manual/234052_Reloop_IM.pdf",
    page=1,
    title="Maker's guide to changing the crossfader (names the RMX-33i): photos of an opened RMX mixer",
)
P.source(
    "U_TOP", "imageflux_IMG_20261202_173005.jpg", title="Photo of a used RMX-33i, whole top, switched off (second-hand shop)"
)
P.source(
    "U_LEFT",
    "imageflux_IMG_20261202_173006.jpg",
    title="Photo of a used RMX-33i, rear left part of the top, levers upright, lamps off",
)
P.source(
    "U_RIGHT",
    "imageflux_IMG_20261202_173007.jpg",
    title="Photo of a used RMX-33i, rear right part of the top, lamps and meters off",
)
P.source(
    "U_HALF",
    "imageflux_IMG_20261202_173009.jpg",
    title="Photo of a used RMX-33i, front left part: trimmers, fader cap, crossfader plate",
)
P.source(
    "U_HALF2",
    "imageflux_IMG_20261202_173010.jpg",
    title="Photo of a used RMX-33i, front right part: fader caps, crossfader plate",
)
P.source("U_REAR", "imageflux_IMG_20261202_173018.jpg", title="Photo of a used RMX-33i, rear wall and top from behind")
P.source("U_FRONT", "imageflux_IMG_20261202_173033.jpg", title="Photo of a used RMX-33i, front wall and top")
P.source(
    "U_R",
    "imageflux_IMG_20261202_173046.jpg",
    title="Photo of a used RMX-33i, right side with screws and feet",
    tag="photo",
    tol=0.5,
)
P.source(
    "U_L",
    "imageflux_IMG_20261202_173058.jpg",
    title="Photo of a used RMX-33i, left side with screws and feet",
    tag="photo",
    tol=0.5,
)
S22 = "https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2015/08/reloop_rmx22i_IMG_6694.jpg"
P.source(
    "B_FRONT",
    url=S22,
    kind="photo",
    title="bonedo test of the sister mixer RMX-22i (same case and front wall), front wall straight on: metal tabs under the plate, feet",
    tag="photo",
    tol=0.4,
)
P.source(
    "TEST22",
    url="https://www.bonedo.de/artikel/reloop-rmx-22i-test",
    title="bonedo test of the sister mixer RMX-22i: metal case, painted plate, sunk screws, click in the middle of the equaliser and FX knobs",
    kind="page",
)
P.source(
    "TEST",
    url="https://djworx.com/review-reloop-rmx22i-and-rmx33i-mixers/",
    title="DJWORX test of both mixers, April 2015",
    kind="page",
)
P.source(
    "NEWS",
    url="https://djtechtools.com/2015/04/13/new-reloop-rmx-22i-rmx-33i-mixers-with-ipad-split-connection/",
    title="DJ TechTools news of 13 April 2015: both mixers shown",
    kind="page",
)
READ = 0.18  # y was read from the zero line of the drawing's picture; the rear edge of the plate lies 0.18 mm behind that line
Yt = lambda v: round(v + READ, 2)
t = lambda v, how, tol=0.1: drw(v, "TOP_D", how, tol)  # from the top view
f = lambda v, how, tol=0.1: drw(v, "FRONT_D", how, tol)  # from the front view
r = lambda v, how, tol=0.1: drw(v, "REAR_D", how, tol)  # from the rear view
c = lambda v, how, tol=0.05: drw(v, "CAD44", how, tol)  # from the CAD drawing of the sister mixer
ph = lambda v, src, how, tol: photo(v, src, how, tol)
