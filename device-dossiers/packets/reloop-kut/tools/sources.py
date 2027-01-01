# ---- 1. sources ------------------------------------------------------------------------------------------------------------
M = "manual/36096-KUTInstructionManual.pdf"
P.source(
    "TOP_D",
    M,
    page=3,
    title="Instruction manual p.3: top view, the maker's CAD as a vector drawing, true to scale",
    tag="drw",
    tol=0.05,
)
P.source("FRONT_D", M, page=3, title="Instruction manual p.3: front view, vector drawing, true to scale", tag="drw", tol=0.05)
P.source("REAR_D", M, page=3, title="Instruction manual p.3: rear view, vector drawing, true to scale", tag="drw", tol=0.05)
P.source("USE", M, page=4, title="Instruction manual p.4: connections, inputs, faders, equaliser, effects, in English")
P.source("SPEC", M, page=6, title="Instruction manual p.6: technical data with size and weight, in English")
P.source(
    "WEB",
    url="https://www.reloop.com/reloop-kut",
    title="Maker's page: size 254 x 104 x 355 mm, weight, features, discontinued",
    kind="page",
)
P.source(
    "TP", "reloop_236497_Reloop_TP.jpg", title="Maker photo, straight from above, everything lit, 1800 px", tag="photo", tol=0.15
)
P.source(
    "PP",
    "reloop_236497_Reloop_PP.jpg",
    title="Maker photo, three-quarter view from the front right, 1800 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "AB1",
    "reloop_236497_Reloop_AB1.jpg",
    title="Maker photo, three-quarter view from the front right, steeper, 1800 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "AB2",
    "reloop_236497_Reloop_AB2.jpg",
    title="Maker photo, three-quarter view from the front left, 1800 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "BA",
    "reloop_236497_Reloop_BA.jpg",
    title="Maker photo, rear wall straight on and top from behind, 1800 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "FR",
    "reloop_236497_Reloop_FR.jpg",
    title="Maker photo, front wall straight on and top from the front, 1800 px",
    tag="photo",
    tol=0.2,
)
P.source("B_ANGLE", "bonedo_11_Reloop_KUT.jpg", title="bonedo test, whole mixer at an angle, switched off", tag="photo", tol=0.4)
P.source("B_TOP", "bonedo_13_Reloop_KUT.jpg", title="bonedo test, top from above, switched off", tag="photo", tol=0.4)
P.source(
    "B_HALF",
    "bonedo_14_Reloop_KUT.jpg",
    title="bonedo test, faders, crossfader plate and keys from close by",
    tag="photo",
    tol=0.4,
)
P.source(
    "B_EQ",
    "bonedo_19_Reloop_KUT.jpg",
    title="bonedo test, EQUALIZER PRESET switch and CUE MIX knob from close by",
    tag="photo",
    tol=0.4,
)
P.source(
    "B_TRIM",
    "bonedo_21_Reloop_KUT.jpg",
    title="bonedo test, trimmers, CUE key and one gold knob from close by, switched off",
    tag="photo",
    tol=0.4,
)
P.source(
    "B_KEYS",
    "bonedo_22_Reloop_KUT.jpg",
    title="bonedo test, effect keys, XF REVERSE switch and gold knobs from close by, switched off",
    tag="photo",
    tol=0.4,
)
P.source("B_FRONT", "googleapis_10_Reloop_KUT.jpg", title="bonedo test, front wall straight on", tag="photo", tol=0.4)
P.source(
    "B_REAR",
    "googleapis_12_Reloop_KUT.jpg",
    title="bonedo test, rear wall straight on, black caps on the PHONO sockets",
    tag="photo",
    tol=0.3,
)
P.source("B_BOX", "bonedo_07_Reloop_KUT.jpg", title="bonedo test, mixer with manual, 5 V supply and USB cable")
P.source("U_ANGLE", "105412.webp", title="Photo of a used KUT in a shop, switched off, at an angle")
P.source("U_TOP", "105428.webp", title="Photo of a used KUT in a shop, top, switched off")
P.source("U_FRONT", "105438.webp", title="Photo of a used KUT in a shop, front wall")
P.source("U_REAR", "105540.webp", title="Photo of a used KUT in a shop, rear wall")
P.source(
    "TEST",
    url="https://www.bonedo.de/?p=220468",
    title="bonedo test: metal case, gold effect knobs, metal fader caps, click in the middle of the equaliser and FX knobs",
    kind="page",
)
P.source(
    "S33_R",
    "imageflux_IMG_20261202_173046.jpg",
    title="Used sister mixer RMX-33i with the same case, right side with screws and feet (second-hand shop)",
    tag="photo",
    tol=0.6,
)
P.source(
    "S33_L",
    "imageflux_IMG_20261202_173058.jpg",
    title="Used sister mixer RMX-33i with the same case, left side with screws and feet (second-hand shop)",
    tag="photo",
    tol=0.6,
)
P.source(
    "SHOP", url="https://www.long-mcquade.com/GearHunter/463286/Reloop-KUT.htm", title="Shop page of the used unit", kind="page"
)
t = lambda v, how, tol=0.1: drw(v, "TOP_D", how, tol)  # from the top view
f = lambda v, how, tol=0.1: drw(v, "FRONT_D", how, tol)  # from the front view
r = lambda v, how, tol=0.1: drw(v, "REAR_D", how, tol)  # from the rear view
c = f  # side outlines of knobs and caps stand in the front view
ph = lambda v, src, how, tol: photo(v, src, how, tol)
