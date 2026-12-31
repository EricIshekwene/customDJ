# ---- 1. sources ------------------------------------------------------------------------------------------------------------
M = "manual/232339_Reloop_IM.pdf"
P.source(
    "TOP_D",
    M,
    page=4,
    title="Instruction manual p.4: top view, drawing true to scale (picture of 975 x 1,362 px, 3.84 px per mm)",
    tag="drw",
    tol=0.1,
)
P.source(
    "FRONT_D",
    M,
    page=5,
    title="Instruction manual p.5: front view, drawing true to scale (858 px wide, 3.38 px per mm)",
    tag="drw",
    tol=0.1,
)
P.source(
    "REAR_D",
    M,
    page=5,
    title="Instruction manual p.5: rear view, drawing true to scale (858 px wide, 3.38 px per mm)",
    tag="drw",
    tol=0.1,
)
P.source("NAMES", M, page=13, title="Instruction manual p.13: names of the 35 controls and sockets, in English")
P.source("USE", M, page=14, title="Instruction manual p.14: connections, inputs, equaliser, faders, in English")
P.source("USE2", M, page=15, title="Instruction manual p.15: microphone, headphones, effects, in English")
P.source(
    "SPEC",
    M,
    page=8,
    title="Instruction manual p.8: technical data with size and weight (German page; the English one has no size)",
)
P.source("SPEC_EN", M, page=16, title="Instruction manual p.16: technical data, in English")
P.source(
    "CAD44",
    url="https://www.reloop.com/media/catalog/product/pdf/2/4/3/243591_Reloop_IM.pdf",
    page=2,
    kind="manual",
    title="Instruction manual of the sister mixer RMX-44 BT p.2: the maker's CAD of the same knobs, fader cap and slide switch as a vector drawing",
    tag="drw",
    tol=0.05,
)
P.source("TP", "232339_Reloop_TP.jpg", title="Maker photo, straight from above, 1800 px, current printing", tag="photo", tol=0.15)
P.source(
    "PP",
    "232339_Reloop_PP.jpg",
    title="Maker photo, three-quarter view from the front right, 1800 px, current printing",
    tag="photo",
    tol=0.3,
)
P.source(
    "AB1",
    "232339_Reloop_AB1.jpg",
    title="Maker photo, low three-quarter view with a tablet on a stand behind the mixer, 1800 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "BA",
    "232339_Reloop_BA.jpg",
    title="Maker photo, rear wall and top from behind, 1800 px, current printing",
    tag="photo",
    tol=0.2,
)
P.source(
    "TH_TOP",
    "thomann_10355287.jpg",
    title="The same shot as TP at 4153 px, first printing of the panel, everything lit (Thomann)",
    tag="photo",
    tol=0.1,
)
P.source("TH_3Q", "thomann_10355282.jpg", title="The same shot as PP at 3000 px, first printing (Thomann)", tag="photo", tol=0.2)
P.source(
    "TH_LOW", "thomann_10355272.jpg", title="The same shot as AB1 at 3000 px, first printing (Thomann)", tag="photo", tol=0.2
)
P.source(
    "TH_REAR", "thomann_10355277.jpg", title="The same shot as BA at 3000 px, first printing (Thomann)", tag="photo", tol=0.2
)
P.source(
    "B_FRONT",
    "bonedo_reloop_rmx22i_IMG_6694.jpg",
    title="bonedo test, front wall straight on, first printing: sockets, metal tabs under the plate, feet",
    tag="photo",
    tol=0.4,
)
P.source(
    "B_REAR",
    "bonedo_reloop_rmx22i_IMG_6695.jpg",
    title="bonedo test, rear wall straight on, first printing: sockets, one metal tab, feet",
    tag="photo",
    tol=0.3,
)
P.source("B_CABLES", "bonedo_reloop_rmx22i_IMG_6698.jpg", title="bonedo test, rear wall at an angle with plugs in it")
P.source(
    "B_KEYS", "bonedo_reloop_rmx22i_IMG_6707.jpg", title="bonedo test, effect keys, INSTANT FX knob and meters from close by"
)
P.source(
    "B_HALF", "bonedo_reloop_rmx22i_IMG_6710.jpg", title="bonedo test, front half of the top: faders, crossfader plate, trimmers"
)
P.source(
    "B_LEVERS", "bonedo_reloop_rmx22i_IMG_6712.jpg", title="bonedo test, input levers, gain, equaliser and master from above"
)
P.source(
    "B_CUE", "bonedo_reloop_rmx22i_IMG_6713.jpg", title="bonedo test, headphones section, trimmers and a fader cap from close by"
)
P.source("FXPIC", "reloop_detail_fx.jpg", title="Maker photo, effect strip from above, close")
P.source("EQPIC", "reloop_detail_eq.jpg", title="Maker photo, EQ CURVE switch and headphones section from above, close")
P.source(
    "XFPIC", "reloop_detail_innofader.jpg", title="Maker photo, crossfader plate with screws, slot and scale from above, close"
)
P.source(
    "DJT_FX",
    "digitaldjtips_Reloop-FX.jpg",
    title="Digital DJ Tips test, effect strip and CUE keys lit, from above, close, first printing",
)
P.source("DJT_REAR", "digitaldjtips_Reloop-Rear.jpg", title="Digital DJ Tips test, rear wall, first printing")
P.source(
    "DJT_MIC",
    "digitaldjtips_RMX22i-iPad-Stereo.jpg",
    title="Digital DJ Tips test, microphone column, lever and rack notch from above, close",
)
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
    "XFGUIDE",
    "234052_Reloop_IM.pdf",
    page=1,
    title="Maker's guide to changing the crossfader (names the RMX-22i): photos of an opened RMX mixer",
)
P.source(
    "U_ANGLE",
    "marktplaats_1426b02d-4d47-4c72-8527-6f8d06a837aa.jpg",
    title="Photo of a used RMX-22i, switched off: knobs, keys, meters, lamps, levers upright, first printing",
)
P.source(
    "U_TOP",
    "marktplaats_0f5b7a6f-1a2e-4e07-a1dd-d1418f4a869c.jpg",
    title="Photo of a used RMX-22i, whole top at an angle, switched off, first printing",
)
P.source(
    "U_HALF",
    "marktplaats_f10dba2d-4f6b-4ddf-a263-de2bb2b9b5ed.jpg",
    title="Photo of a used RMX-22i, front half: fader caps, crossfader plate, trimmers, first printing",
)
P.source(
    "S33_R",
    "imageflux_IMG_20261202_173046.jpg",
    title="Used sister mixer RMX-33i with the same case, right side with screws and feet (second-hand shop)",
    tag="photo",
    tol=0.5,
)
P.source(
    "S33_L",
    "imageflux_IMG_20261202_173058.jpg",
    title="Used sister mixer RMX-33i with the same case, left side with screws and feet (second-hand shop)",
    tag="photo",
    tol=0.5,
)
P.source(
    "S33_REAR",
    "imageflux_IMG_20261202_173018.jpg",
    title="Used sister mixer RMX-33i, rear wall and top from behind (second-hand shop)",
)
P.source(
    "S33_FRONT", "imageflux_IMG_20261202_173033.jpg", title="Used sister mixer RMX-33i, front wall and top (second-hand shop)"
)
P.source("SHOP", url="https://www.thomann.de/be/reloop_rmx_22i.htm", title="Shop page: size, weight, sockets, year", kind="page")
P.source(
    "TEST",
    url="https://www.bonedo.de/artikel/reloop-rmx-22i-test",
    title="bonedo test: metal case, painted plate, sunk screws, click in the middle of the equaliser and FX knobs",
    kind="page",
)
READ = 0.18  # y was read from the zero line of the drawing's picture; the rear edge of the plate lies 0.18 mm behind that line
Yt = lambda v: round(v + READ, 2)
t = lambda v, how, tol=0.1: drw(v, "TOP_D", how, tol)  # from the top view
f = lambda v, how, tol=0.1: drw(v, "FRONT_D", how, tol)  # from the front view
r = lambda v, how, tol=0.1: drw(v, "REAR_D", how, tol)  # from the rear view
c = lambda v, how, tol=0.05: drw(v, "CAD44", how, tol)  # from the CAD drawing of the sister mixer
ph = lambda v, src, how, tol: photo(v, src, how, tol)
