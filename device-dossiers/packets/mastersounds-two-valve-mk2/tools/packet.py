"""MasterSounds Two Valve MK2 / Union Audio two.valve packet.
Run:  /home/user/envs/measure/bin/python tools/packet.py [out folder]      (needs the private raw folder; see sources.json)

Measured unit: the black Union Audio two.valve (the maker sells the mixer under this name since 2024). It is the same hardware as
the MasterSounds Two Valve MK2: same knobs, keys, meters, hole pattern, case and sockets; only the printing, the faceplate colours
and three small pieces differ. All differences are in dossier.json under "variants".
Places: mm on the faceplate, origin rear-left corner, x right, y toward the player. Heights of pieces count from the faceplate."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
import kit as _kit

ID = "mastersounds-two-valve-mk2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
WORK = f"{P.raw}/work"
read = lambda name: json.load(open(f"{WORK}/{name}"))

# ---- sources -------------------------------------------------------------------------------------------------------------
G24, LE, LEFX = (
    "manual/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
    "manual/Orbit_LE_User_Guide_Issue_1.pdf",
    "manual/Orbit_LE_fx_User_Guide_Issue_1.pdf",
)
P.source(
    "TOP",
    G24,
    page=8,
    title="two.valve / four.valve user guide p.8: top view drawing (a picture inside the pdf, 5.10 px per mm)",
    tag="drw",
    tol=0.2,
)
P.source(
    "REARD",
    LE,
    page=8,
    title="orbit LE user guide p.8: rear view drawing, the same rear panel as the two.valve (12.19 px per mm)",
    tag="drw",
    tol=0.15,
)
P.source(
    "LEFX",
    LEFX,
    page=8,
    title="orbit LE fx user guide p.8: top view drawing with the rear parts and the same three knob sizes (12.2 px per mm)",
    tag="drw",
    tol=0.2,
)
P.source("GREAR", G24, page=16, title="two.valve / four.valve user guide p.16: rear panel connections")
P.source("GCH", G24, page=10, title="two.valve / four.valve user guide p.10: channel controls (aux, pre, trim, RIAA/Line)")
P.source("GEQ", G24, page=11, title="two.valve / four.valve user guide p.11: channel EQ and high pass filter")
P.source("GCUE", G24, page=12, title="two.valve / four.valve user guide p.12: cue key, X fader switch, channel fader")
P.source("GMAS", G24, page=13, title="two.valve / four.valve user guide p.13: master, booth, split, phones, add mix")
P.source("GXF", G24, page=14, title="two.valve / four.valve user guide p.14: crossfader, contour, meters, headphones socket")
P.source("GISO", G24, page=15, title="two.valve / four.valve user guide p.15: 3-band isolator")
P.source("SPEC", G24, page=19, title="two.valve / four.valve user guide p.19: dimensions and weight")
P.source(
    "BRO", "manual/2026_Product_Guide.pdf", page=12, title="Union Audio 2026 product guide p.12: black two.valve from the right"
)
P.source(
    "FLAT",
    "photo/shopify_two_valve.png",
    title="Maker picture, black two.valve straight from above, 2048 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "HERO",
    "photo/shopify_two-valve_front34.png",
    title="Maker picture, black two.valve, three-quarter view from the front left, 2048 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "REAR", "photo/shopify_Two-ValveRear.png", title="Maker picture, black two.valve, rear panel, 2048 px", tag="photo", tol=0.3
)
P.source("SIGTOP", "photo/shopify_signaturetwo.valvetop.png", title="Maker picture, signature edition from above, 3832 px")
P.source(
    "SIGTOP2",
    "photo/shopify_signaturetwo.valvetop2.png",
    title="Maker picture, signature edition, close view of faders, cue keys and crossfader, 4924 px",
)
P.source(
    "SIGF", "photo/shopify_signaturetwo.valvefront.png", title="Maker picture, signature edition, front view from above, 4124 px"
)
P.source("SIGF2", "photo/shopify_signaturetwo.valvefront2.png", title="Maker picture, signature edition, low front view, 4391 px")
P.source("SIGL", "photo/shopify_signaturetwo.valveleft.png", title="Maker picture, signature edition from the left, 4686 px")
P.source(
    "SIGL2",
    "photo/shopify_signaturetwo.valveleft2.png",
    title="Maker picture, signature edition from the front left, close, 5112 px",
)
P.source("SIGR", "photo/shopify_signaturetwo.valveright.png", title="Maker picture, signature edition from the right, 4682 px")
P.source(
    "SIGR2",
    "photo/shopify_signaturetwo.valveright2.png",
    title="Maker picture, signature edition from the front right, close, 5311 px",
)
P.source("SIGREAR", "photo/shopify_signature_two.valve_rear.png", title="Maker picture, signature edition, rear, 3613 px")
P.source(
    "THOFF", "photo/thomann_21636833.jpg", title="Shop studio photo, black two.valve from above, switched off, 3000 x 3730 px"
)
P.source("THON", "photo/thomann_21636818.jpg", title="Shop studio photo, black two.valve from above, switched on, 3000 x 3643 px")
P.source(
    "THREAR",
    "photo/thomann_21636823.jpg",
    title="Shop studio photo, black two.valve, rear, 3000 px: edge of the sheet, folds and corner cuts",
)
BO = "photo/bonedo_"
P.source(
    "BOLEFT",
    BO + "00_MasterSounds_Two_Valve_MK2_DJ-Mixer_Test_Review-72780.jpg",
    title="bonedo test photo, MasterSounds unit from the front left, 2032 px: left wall, Split key pressed and lit",
)
P.source(
    "BORIGHT",
    BO + "07_MasterSounds_Two_Valve_MK2_DJ-Mixer_Test_Review-72789-1024x614.jpg",
    title="bonedo test photo, MasterSounds unit from the right: the whole right wall",
)
P.source(
    "BOFRONT",
    BO + "05_MasterSounds_Two_Valve_MK2_DJ-Mixer_Test_Review-72795-1024x614.jpg",
    title="bonedo test photo, MasterSounds unit: front wall without vents, one phones socket",
)
P.source(
    "BO26F",
    BO + "06_Union_Audio_Two_Valve_Test.jpg",
    title="bonedo test photo, Union Audio unit of 2026, 2032 px: front wall with vent holes and two phones sockets",
)
P.source(
    "BO26T",
    BO + "07_Union_Audio_Two_Valve_Test.jpg",
    title="bonedo test photo, Union Audio unit of 2026 from the front and above",
)
P.source(
    "BO26R",
    BO + "05_Union_Audio_Two_Valve_Test.jpg",
    title="bonedo test photo, Union Audio unit of 2026 from behind and above, 2032 px: folded rear panel, all sockets, knobs from the side",
)
P.source(
    "BOGLOW",
    BO + "21_Union_Audio_Two_Valve_Test.jpg",
    title="bonedo test photo, Union Audio unit: red light behind the valve vents, +6 LED lit orange, toggles left and right",
)
P.source(
    "BOLEDS",
    BO + "22_Union_Audio_Two_Valve_Test.jpg",
    title="bonedo test photo, Union Audio unit: green LEDs lit, cue key off, crossfader cap with white line",
)
P.source("BOMETER", BO + "04_Union_Audio_Two_Valve_Test.jpg", title="bonedo test photo, Union Audio unit: both meters lit red")
P.source(
    "BO4LED",
    BO + "10_Union_Audio_4_Valve_Test.jpg",
    title="bonedo test photo, Union Audio four.valve (sister): +3 and +6 LEDs lit orange, 0 and below green",
)
P.source(
    "BO4UA",
    BO + "UA_V4_Test.jpg",
    title="bonedo test photo, Union Audio four.valve (sister), 2032 px: green LEDs, cue ring and RIAA / Line keys lit",
)
P.source(
    "MSBK",
    "photo/shopify_BK_R2V_Master_466a23c9-c842-42fd-8fc3-533bf3e13627.jpg",
    title="MasterSounds Two Valve MK2, black, straight from above, switched on",
)
P.source(
    "MSSI",
    "photo/shopify_Silver_R2V_MASTER_c85147e0-19df-4378-b094-44dc83071bf0.jpg",
    title="MasterSounds Two Valve MK2, silver, straight from above, switched on",
)
P.source(
    "MSHPF",
    "photo/shopify_Bk_HPF_Detail.jpg",
    title="MasterSounds Two Valve MK2, close: high-pass knob from the side, vent slots, toggle",
)
P.source(
    "MSXF",
    "photo/shopify_Two_valve_MK2_silver_detail.jpg",
    title="MasterSounds Two Valve MK2, close: crossfader cap, slot and screws",
)
P.source(
    "MSVU",
    "photo/shopify_TWOVALVEBLACK_CLOSE_2.jpg",
    title="MasterSounds Two Valve MK2, close: both meters lit, window edge, knobs",
)
P.source(
    "MSPLATE",
    "photo/shopify_two-valve-mk2-red-faceplate-770036.jpg",
    title="MasterSounds Two Valve MK2, bare faceplate: every hole",
)
P.source("MSPAIR", "photo/shopify_TWOVALVEPAIR_6.jpg", title="MasterSounds Two Valve MK2, black and silver side by side")
P.source(
    "MSWALL",
    "photo/shopify_seriously-warm-and-wonderfully-mellow-musictechcom-choice-award-for-valve-mk2-15.jpg",
    title="MasterSounds Two Valve MK2, black and blue: left wall with vent holes, front wall",
)
P.source(
    "MS4SEC",
    "photo/pcdn_mixer-section-r4v-black.jpg.optimal.jpg",
    title="MasterSounds Four Valve MK2 (sister), straight from above and close, 1966 px: LEDs lit from green over amber and orange to red, lit cue keys, vents",
)
P.source(
    "MSMID",
    "photo/pcdn_silver-r2v-center.jpg.optimal.jpg",
    title="MasterSounds Two Valve MK2, silver, straight from above and close: RIAA / Line and Split keys lit red, knobs, red light behind the vents",
)
P.source(
    "MS4ANG",
    "photo/pcdn_r4v-innofader-black-angle.jpg.optimal.jpg",
    title="MasterSounds Four Valve MK2 (sister), front corner close: crossfader cap with white line, phones socket, fader knob from the side",
)
P.source(
    "E6DIM",
    "manual/Elara_6_User_Guide_Iss_1.pdf",
    page=18,
    title="elara.6 (sister mixer) user guide p.18: drawing with sizes; the same round feet, 8.00 mm high, 25 mm from the front and rear edges",
    tag="drw",
    tol=0.4,
)
P.source(
    "E6UNDER",
    "photo/bonedo_10_Union_Audio_elara_6-2048x1205.jpg",
    title="bonedo test photo, elara.6 (sister mixer) from below: the same type of round foot with its recess and screw, a field of vent holes in the base",
)
P.source(
    "KNOBPIC_F",
    "photo/co_33d21119-ab8d-4c9f-8101-c12a0cd9c876_1200x1200.jpg",
    title="RN-99F knob on its own, close (type of the small knob)",
)
P.source(
    "KNOBPIC_D",
    "photo/co_4df8ad30-f9d5-402c-acfe-69f02fdecada_621007de-214d-4d7e-8765-5e122bbfe086_1200x1.jpg",
    title="RN-99D knob on its own, close (type of the isolator knob)",
)
P.source(
    "KNOBPIC_C",
    "photo/co_dd4c4bf7-3849-4ea8-9da2-33d2acdce798_1200x1200.jpg",
    title="RN-99C knob on its own, close (type of the channel fader knob)",
)
P.source(
    "CUEDRW",
    "photo/sparkfun_SPDTLEDRingPushbutton-Dimensions.png",
    title="Drawing with sizes of a 16 mm ring-lit metal push button: bezel 17.97, thread 15.86, 30.98 long",
    tag="drw",
    tol=0.2,
)
P.source("VUPIC", "photo/hackaday_3081781478206277424.jpg", title="TR-35 round VU meter, lit: what stands behind the dark mask")
P.source(
    "VUREAL",
    "photo/exactdn_IMG_3761.jpg",
    title="Magnetic Magazine, own photo, Union Audio two.valve: both meters lit, needles at rest, 2048 px",
)
P.source(
    "MAGREAL",
    "photo/exactdn_IMG_3763.jpg",
    title="Magnetic Magazine, own photo (2025), black Union Audio two.valve in use: red crossfader line, 3.5 mm and 6.35 mm phones sockets, vents in the right wall, 2048 px",
)
P.source(
    "MS4TOP",
    "photo/shopify_valve-mk2-is-here-1955203.jpg",
    title="MasterSounds Four Valve MK2 (sister), black, from above: all ten level LEDs of channel 2 lit",
)
P.source(
    "MS4BLUE",
    "photo/shopify_MasterSounds-4-Valve-Bundle_11a06066-cada-411a-bdd8-e35c85a54a58.jpg",
    title="MasterSounds Four Valve MK2 (sister), blue with gold print, from above: all ten level LEDs of channel 2 lit",
)
P.source(
    "MSBLUE",
    "photo/shopify_MasterSounds-2-Valve-bundle_3cabb5a6-102e-4703-a3fd-645b769247f3.jpg",
    title="MasterSounds Two Valve MK2, limited blue edition with gold printing",
)
P.source("MS4SIDE", "photo/shopify_R4VMK2_SIL_SIDE_1.jpg", title="MasterSounds Four Valve MK2, silver, left wall with vent holes")
P.source("E4R", "photo/shopify_elara.4mk2rear2048.png", title="elara.4 mk2 (sister mixer), rear, straight: the same sockets")
P.source(
    "E4F",
    "photo/shopify_elara.4mk2front12048.png",
    title="elara.4 mk2 (sister mixer), front: the same crossfader cap and phones sockets",
)
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/mastersounds-two-valve-mk2-dj-mixer-test/",
    title="bonedo review of the MasterSounds Two Valve MK2 (230 x 283 x 84 mm, 3.3 kg; four large feet, vent holes in the underside)",
    kind="page",
)
P.source(
    "BONEUA",
    url="https://www.bonedo.de/artikel/union-audio-two-valve-und-four-valve-test/",
    title="bonedo review of the Union Audio two.valve and four.valve: Innofader, Alps rotary faders, 6.3 and 3.5 mm phones sockets",
    kind="page",
)
P.source(
    "ATTACK",
    url="https://www.attackmagazine.com/news/mastersounds-and-union-audio-release-new-mk2-version-of-their-flagship-valve-driven-rotary-mixer/",
    title="attack magazine: launch text with the maker's size note (283 x 84 mm without knobs)",
    kind="page",
)
P.source(
    "KORN",
    url="https://www.musikhaus-korn.de/en/union-audio-twovalve-rotary-desktop-dj-mixer/pd/230504",
    title="Musikhaus Korn: Union Audio two.valve, 23.0 x 10.0 x 28.3 cm, 3.5 kg",
    kind="page",
)
P.source(
    "MAGN",
    url="https://magneticmag.com/2025/07/editors-choice-award-winner-union-audios-stunning-two-valve-rotary-mixer/",
    title="Magnetic Magazine review: aluminium faceplate, valve grate glows soft amber",
    kind="page",
)
P.source(
    "KNOBSCI",
    url="https://www.rapidonline.com/sci-rn-99-series-control-knobs-for-6-35mm-in-shafts-screw-fixing-549225",
    title="SCI RN-99 knob series: the same knob type in 19.5, 26.8 and 33 mm (phenolic, spun aluminium inlay, white line)",
    kind="page",
)
P.source(
    "KNOB_F",
    url="https://united-automation.com/product/rn-99f-pointer-knob-for-1-4-dia-spindle/",
    title="RN-99F knob, 19.5 mm: type of the small knob",
    kind="page",
)
P.source(
    "KNOB_D",
    url="https://pro.maplin.co.uk/products/rn-99d-aluminium-inlay-6-4mm-control-knob-26-8mm",
    title="RN-99D knob, 26.8 mm: type of the isolator knob",
    kind="page",
)
P.source(
    "KNOB_C",
    url="https://pro.maplin.co.uk/products/rn-99c-aluminium-inlay-6-4mm-control-knob-33mm",
    title="RN-99C knob, 33 mm: type of the channel fader knob",
    kind="page",
)
P.source(
    "KNOBTE",
    url="https://www.farnell.com/datasheets/3980373.pdf",
    title="TE Alcoswitch PKES60 data sheet: phenolic, fluted, with skirt, line on top, side and skirt, spun aluminium inlay, 19 mm",
    kind="page",
)
P.source(
    "CUESHOP",
    url="https://www.sparkfun.com/metal-pushbutton-momentary-16mm-red-1.html",
    title="16 mm metal push button with ring light: type of the cue key",
    kind="page",
)
P.source(
    "CUEPDF",
    url="http://cdn.sparkfun.com/datasheets/Components/Switches/com-11966.pdf",
    title="Data sheet of a 16 mm ring-lit metal push button",
    kind="page",
)
P.source(
    "VUTYPE",
    url="https://hackaday.io/project/17596-pga2311-diy-preamp/log/48533-vu-meter-dimensions",
    title="TR-35 round VU meter: a similar type, slightly smaller",
    kind="page",
)
P.source(
    "XLRD",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf",
    page=19,
    title="Neutrik connector guide p.19: A series male XLR for circuit boards",
    kind="page",
)
P.source(
    "HIDJAX",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/specs/211750_datasheet.pdf",
    page=1,
    title="Switchcraft Hi-D Jax data sheet: 6.35 mm jack with threaded metal bush",
    kind="page",
)
P.source(
    "JACKNUT",
    url="https://www.digikey.co.uk/en/products/detail/switchcraft-inc/P10001/1288574",
    title="Switchcraft nut P10001: 12.7 mm across flats, 2.39 thick",
    kind="page",
)
P.source(
    "ROCKER",
    url="https://www.we-online.com/catalog/datasheet/471016264142.pdf",
    title="Wurth rocker switch, 15 x 21 mm frame: type of the power switch",
    kind="page",
)
P.source(
    "DCJ",
    url="https://www.we-online.com/components/products/datasheet/694106106102.pdf",
    title="Wurth DC socket data sheet: type of the power inlet",
    kind="page",
)
P.source(
    "RCAJ",
    url="https://www.sameskydevices.com/product/resource/rcj-04.pdf",
    title="Same Sky RCJ-04 phono socket data sheet: type of the RCA sockets",
    kind="page",
)
P.source(
    "GNDSCREW",
    url="https://cdn.shopify.com/s/files/1/0585/4419/3741/files/DS_24790_0096__en.pdf",
    title="Knurled thumb screw DIN 464: type of the ground post",
    kind="page",
)
P.source(
    "ISO14581",
    url="https://cdn.standards.iteh.ai/samples/56219/1ae60f07e2a24bb691e8e71ff0a064f4/ISO-14581-2013.pdf",
    title="ISO 14581 countersunk screw with Torx socket, table 1",
    kind="page",
)
P.source(
    "ISO14583",
    url="https://cdn.standards.iteh.ai/samples/56457/0bac81ddea0f4a65ac3ef4f2233e35e0/ISO-14583-2011.pdf",
    title="ISO 14583 pan head screw with Torx socket, table 1",
    kind="page",
)
P.source(
    "FOOTSHOP",
    url="https://www.parts-express.com/Penn-Elcom-F1687-Rubber-Cabinet-Foot-1-1-2-Dia.-x-3-8-H-260-777",
    title="Penn Elcom F1687 rubber foot, 38.1 mm: same diameter, slightly higher",
    kind="page",
)
P.source(
    "TOGGLE",
    url="https://raw.githubusercontent.com/nophead/NopSCADlib/master/vitamins/toggles.scad",
    title="Sizes of miniature toggle switches (bush 6.1 mm, C&K 7000 type)",
    kind="page",
)
P.source(
    "LEDPDF", url="https://www.kingbrightusa.com/images/catalog/SPEC/WP710A10ID.pdf", title="3 mm LED data sheet", kind="page"
)
P.source(
    "INNO",
    url="http://www.innofader.com/fitting.php",
    title="Innofader fitting guide: 77.5 mm long, screws 65 mm apart, stem 8 mm, travel 41 mm",
    kind="page",
)
P.source(
    "RK27",
    url="https://dtsheet.com/doc/1389015/27mm-size-metal-shaft-type-rk271-series810kb",
    title="Alps RK271 potentiometer: type of the channel faders",
    kind="page",
)

# ---- small helpers ---------------------------------------------------------------------------------------------------------
top = lambda v, how=None, tol=0.2: drw(v, "TOP", how, tol)
rd = lambda v, how=None, tol=0.15: drw(v, "REARD", how, tol)
flat = lambda v, how=None, tol=0.25: photo(v, "FLAT", how, tol)
SIX = (
    "SIGF+SIGF2+SIGL+SIGL2+SIGR+SIGR2"  # six solved photos of the signature edition: outlines were fitted on all of them together
)
fit = lambda v, how=None, tol=0.15: photo(v, SIX, how, tol)
xb = lambda v: 230.0 - v  # the rear is measured from behind: x counted from the viewer's left


def box(x0, y0, x1, y1, src="TOP", tag="drw", tol=0.2, name="word box"):
    return _kit.Shape(
        dict(x0=x0, y0=y0, x1=x1, y1=y1, x=(x0 + x1) / 2, y=(y0 + y1) / 2, w=x1 - x0, h=y1 - y0), src, tag, tol, name
    )


def arc_pts(cx, cz, r, a0, a1, n=5):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
            round(cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
        ]
        for i in range(n + 1)
    ]


CLOCK = "clock angle seen from above: 0 = toward the rear, clockwise"

# ---- body ------------------------------------------------------------------------------------------------------------------
W = pub(230, "SPEC")
D = drw(282, "TOP", "screw rows at y 6, 141 and 276 lie symmetric in 282; the guide prints 283", 0.5)
PLATE, FOOT = photo(2.0, "HERO+SIGF2", "front edge of the faceplate", 0.15), drw(
    8.0, "REARD", "foot; 7.0 to 7.6 on the photos", 0.5
)
CASE = drw(76.0, "REARD", "case below the faceplate", 0.3)
H = PLATE + CASE + FOOT
P.identity = dict(
    brand="MasterSounds (2023), Union Audio (since 2024)",
    model="Two Valve MK2 / two.valve",
    maker="Union Audio, Cornwall, England",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=tp(2023, "ATTACK", "launch of the MK2 in spring 2023"),
    status="current as Union Audio two.valve",
    measured_version="black Union Audio two.valve",
    naming='Show as "in the style of a 2-channel valve rotary mixer"; never as the maker\'s product.',
    colours=[
        "black (Union Audio)",
        "bronze signature edition with wood cheeks (Union Audio)",
        "black, silver, red, midnight blue with gold print (MasterSounds)",
    ],
)
FEET = [(30.06, 25.0), (200.04, 25.0), (30.06, 257.0), (200.04, 257.0)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.7, "FLAT", "corner of the faceplate", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=pub(283, "SPEC"),
        height_with_knobs_mm=pub(100, "SPEC", "printed as 100 mm (inc. knobs)"),
        height_without_knobs_mm=tp(84, "BONEDO"),
        weight_kg=pub(3.5, "SPEC"),
        weight_review_kg=tp(3.3, "BONEDO"),
    ),
    measured=dict(
        faceplate_mm=PLATE,
        case_mm=CASE,
        overall_height_with_fader_knobs_mm=H + fit(18.7, "top of the channel fader knob"),
        front_socket_stands_out_mm=photo(7.6, "HERO", "mouth of the phones socket; 6.5 on the signature edition", 0.2),
        rear_sockets_stand_out_mm=drw(7.04, "LEFX", "RCA shells", 0.5),
    ),
    feet=dict(
        count=4,
        diameter_mm=38.1,
        centres_mm=[list(f) for f in FEET],
        note="rear pair seen from behind; the front pair is not on any picture of this mixer: placed 25 mm from the front edge, as the maker's drawing of the elara.6 shows it",
    ),
    engine=dict(
        body_color="#21201f",
        face_color="#21201f",
        top_color="#252426",
        legend_color="#e2e6e9",
        legend_dim_color="#e2e6e9",
        top_roughness=0.62,
        top_metalness=0.0,
        body_roughness=0.55,
        top_plate_mm=2.0,
        top_plate_color="#252426",
    ),
)
P.materials = [
    dict(
        part="faceplate",
        material="aluminium, 2 mm",
        finish="black powder coat with a fine grain, white print",
        color="#252426",
        src="FLAT+MAGN",
    ),
    dict(
        part="case",
        material="sheet metal, about 1.2 mm, folded; steel or aluminium is not stated",
        finish="fine matt black coat",
        color="#21201f",
        src="HERO+THREAR",
    ),
    dict(
        part="knobs",
        material="phenolic plastic, high gloss black, spun aluminium inlay",
        finish="gloss",
        color="#0e0e10",
        src="KNOBSCI+SIGL2",
    ),
]
P.specs = dict(
    power="external supply, 18 V DC, 30 to 40 W; the panel prints DC-18V 25W MAX",
    valves="two ECC82 (bonedo)",
    weight_kg=pub(3.5, "SPEC"),
    packed="370 x 370 x 200 mm, 5 kg",
    eq="H 2 kHz, M 1 kHz, L 150 Hz, -20 / +6 dB",
    high_pass="15 Hz to 1.5 kHz, resonance follows by itself",
    isolator="200 Hz, 800 Hz, 2 kHz, off to +6 dB (MasterSounds print: +12)",
    headphones="750 mW into 33 ohm",
)
P.io = [
    dict(panel="rear", what="MASTER OUT, XLR male", count=2),
    dict(panel="rear", what="AUX RETURN / INSERT, 6.35 mm", count=2),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm", count=2),
    dict(panel="rear", what="AUX OUT, 6.35 mm", count=2),
    dict(panel="rear", what="RIAA (phono) and LINE in for two channels, RCA", count=8),
    dict(panel="rear", what="RECORD OUT, RCA", count=2),
    dict(panel="rear", what="18 V DC inlet", count=1),
    dict(panel="rear", what="earth post", count=1),
    dict(panel="front", what="phones, 6.35 mm; units since 2025 and the signature edition add a 3.5 mm socket above it", count=1),
]

# ---- case pieces -----------------------------------------------------------------------------------------------------------
Wf, Df, Hf, Zf = float(W), float(D), float(H), float(FOOT)
ZT = Hf - float(PLATE)
T, YE, ZW = 1.2, 279.6, 83.7  # sheet; front end of the side walls; top of the walls (0.3 mm below the faceplate)
SLOT_X, SLOT_Y = (10.65, 219.4), 11.0  # relief slots beside the folds, 1 mm wide, down to 81.05 above the desk
SIDE_ROWS = [
    (-15.7, 20, 41.0, 136.0),
    (-20.7, 22, 36.0, 141.0),
    (-25.7, 24, 31.0, 146.0),
    (-30.7, 22, 36.0, 141.0),
    (-35.7, 20, 41.0, 136.0),
]
WALLS = "BORIGHT+MS4SIDE+BOLEFT+MSWALL"  # both side walls, laid flat from their own edges on four photos
u_outside = [[0.0, ZW]] + arc_pts(2.4, Zf + 2.4, 2.4, 180, 270) + arc_pts(Wf - 2.4, Zf + 2.4, 2.4, -90, 0) + [[Wf, ZW]]
u_inside = [[Wf - T, ZW]] + arc_pts(Wf - 2.4, Zf + 2.4, 1.2, 0, -90) + arc_pts(2.4, Zf + 2.4, 1.2, 270, 180) + [[T, ZW]]
front_sheet = (
    [[0.0, 10.7], [2.35, 10.7], [2.35, 10.4], [Wf - 2.35, 10.4], [Wf - 2.35, 10.7], [Wf, 10.7]]
    + arc_pts(Wf - 1.4, ZW - 1.4, 1.4, 0, 90)
    + [[220.1, ZW], [220.1, 81.05], [219.1, 81.05], [219.1, 81.3], [11.2, 81.3], [11.2, 81.05], [10.2, 81.05], [10.2, ZW]]
    + arc_pts(1.4, ZW - 1.4, 1.4, 90, 180)
)
P.part(
    "case",
    "Case tray: base, front wall and folds",
    "chassis",
    dict(w=W, d=D, h=CASE),
    dims=dict(
        sheet=photo(
            T,
            "SIGREAR+REAR",
            "edge of the sheet round the rear opening: 1.3 on the signature edition, 0.9 on the black unit",
            0.3,
        ),
        lower_edge_outer_r=rd(2.4, "fold between base and walls", 0.3),
        lower_edge_inner_r=rd(1.2, "fold between base and walls", 0.3),
        upper_fold_r=photo(2.4, "BORIGHT+HERO", "bright line along the upper edge of the front wall and of both side walls", 0.6),
        upper_fold_depth=est(11.5, "the faceplate screws stand 6 mm from the edge, in the middle of the folded strip", 2),
        gap_under_faceplate=photo(0.3, "HERO+SIGF2", "dark line between faceplate and case", 0.15),
        front_sheet_from_y=photo(280.8, "MSWALL+BORIGHT", "inner face of the front wall; its end shows from the side", 0.4),
        front_corner_joint_w=photo(
            1.2,
            "MSWALL+BORIGHT+MS4SIDE",
            "open dark joint between the end of a side wall and the front wall, y 279.6 to 280.8",
            0.4,
        ),
        front_lower_corner_cut_w=photo(2.35, "SIGF2+HERO", "the lower fold of the front stops this far from both ends", 0.3),
        front_lower_corner_cut_h=photo(2.7, "SIGF2+HERO", "the ends of the front wall stop 10.7 mm above the desk", 0.3),
        front_upper_corner_r=photo(1.4, "HERO+BO26F", "outer upper corners of the front wall", 0.5),
        relief_slot_w=photo(1.0, "HERO+MSWALL", "small slots beside the folds", 0.2),
        relief_slot_h=photo(2.95, "HERO+MSWALL", "below the underside of the faceplate", 0.3),
        front_slot_x_left=photo(SLOT_X[0], "HERO+SIGF2", "slot centre", 0.3),
        front_slot_x_right=photo(SLOT_X[1], "HERO+SIGF2+BO26F", "slot centre", 0.3),
        inside_w=est(227.6, "230 less two sheets", 0.6),
        inside_d=est(279.4, "from the rear panel to the front wall", 0.8),
        inside_h=est(74.5, "from the base to the folds", 0.6),
        rear_opening_w=rd(225.6, "opening for the rear panel, x 2.2 to 227.8", 0.3),
        rear_opening_h=rd(73.6, "z 10.2 to 83.8", 0.3),
        front_socket_hole_dia=est(9.6, "hole for a 9.5 mm threaded bush", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="x from the left edge, z from the desk",
        seen_from_front=front_sheet,
        seen_from_behind=u_outside + u_inside,
        c="photo",
        src="HERO+SIGF2+REARD",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="painted sheet metal (steel or aluminium is not stated)",
    colour="#21201f",
    finish="fine matt black coat, smoother than the faceplate",
    detail=[
        "One folded sheet: base, front wall and both side walls. The side walls are listed as a piece of their own (case_side) only because of their 108 holes.",
        "The faceplate lies on top and covers the case to its outer edge; a dark gap of 0.2 to 0.4 mm runs round under it.",
        "The upper edges of front and side walls are folded inward (r 2.4), so a soft highlight runs along under the faceplate. The folds end at small slots 1 mm wide: two in the front wall, one in each side wall near the rear. Behind the side slot the wall stands straight up.",
        "The front wall covers the ends of the side walls: seen from the side its 1.2 mm edge stands behind an open dark joint of about 1 mm.",
        "The lower front corners are open: the lower fold of the front stops 2.35 mm from each end, there the wall ends sharp and 2.7 mm higher.",
        "The front wall is plain on this unit: only the phones socket, no printing. Units of 2026 have a field of vent holes and a second socket in it: see variants.",
        "The rear is open; the rear panel is a folded sheet of its own that closes it.",
    ],
    refs=[
        ("HERO", "front wall, gap, slots, open lower corners"),
        ("SIGF2", "front wall from low down"),
        ("REARD", "case outline from behind"),
        ("THREAR", "edge of the sheet from behind, 3000 px"),
        ("BO26F", "upper corner, slot and lower corner close"),
        ("BORIGHT", "joint between side wall and front wall"),
        ("MSWALL", "the same joint on the left"),
    ],
    build=[
        "Base 1.2 mm with lower folds r 2.4 outside, 1.2 inside.",
        "Front wall from its outline, 1.2 mm thick, lower and upper fold between the cuts.",
        "Two case_side pieces, the right one mirrored; weld them to the base if one body is wanted.",
        "Keep the open joints at the front corners, the slots and the 0.3 mm dark gap under the faceplate: they make it look real.",
    ],
    unknown=[
        "underside: bonedo reports vent holes there too, no picture of this mixer shows them (the elara.6 has one field of 8 x 13 holes, 3 mm, in its base)",
        "metal and true sheet thickness",
        "inside",
    ],
)
P.part(
    "case_side",
    "Case side wall with vent holes (left; the right one is its mirror image)",
    "panel",
    dict(
        w=photo(YE, WALLS, "from the rear edge to the open joint at the front", 0.5),
        d=photo(73.3, "HERO+BORIGHT", "from the lower fold to the gap under the faceplate", 0.4),
        hgt=photo(73.3, "HERO+BORIGHT", "from the lower fold to the gap under the faceplate", 0.4),
        h=photo(T, "SIGREAR+REAR", "sheet", 0.3),
    ),
    dims=dict(
        vent_hole_dia=photo(3.0, WALLS, "round holes", 0.2),
        vent_pitch=photo(5.0, WALLS, "square grid; 4.97 to 5.01 measured", 0.05),
        vent_holes_per_wall=photo(108, WALLS, "rows of 20, 22, 24, 22, 20", 0),
        vent_middle_row_first_y=photo(31.0, WALLS, "from the rear edge; 30.8 to 31.2 measured", 0.4),
        vent_middle_row_last_y=photo(146.0, WALLS, "145.4 to 146.5 measured", 0.5),
        vent_middle_row_below_faceplate_top=photo(25.7, WALLS, "25.4 to 26.1 measured", 0.4),
        relief_slot_y=photo(SLOT_Y, WALLS, "slot centre, 1 mm wide; 10.3 to 11.4 measured", 0.5),
        upper_fold_r=photo(2.4, "BORIGHT+HERO", "from the slot to the front end", 0.6),
        upper_fold_depth=est(10.5, "reaches past the faceplate screws at x 6", 2),
        screw_hole_dia=est(5.6, "countersunk head sits flush in it", 0.4),
        screw_y=photo(6.2, WALLS, "both screws", 0.5),
    ),
    look=dict(type="panel"),
    material="painted sheet metal, one sheet with the base",
    colour="#21201f",
    finish="fine matt black coat",
    detail=[
        "Rows of holes, measured down from the top face: "
        + "; ".join(f"{-z:g} mm: {n} holes, y {a:g} to {b:g}" for z, n, a, b in SIDE_ROWS)
        + ".",
        "Both walls carry the same field: the right wall was measured on its own photo and agrees within 0.5 mm.",
        "Two flush countersunk Torx screws near the rear edge hold the folded sides of the rear panel.",
        "Through the holes one sees only the dark inside; lit parts on the boards give a few red points when the mixer is on.",
    ],
    refs=[
        ("BORIGHT", "right wall, almost straight on"),
        ("BOLEFT", "left wall, 2032 px"),
        ("MSWALL", "left wall with slot, screws and front joint"),
        ("MS4SIDE", "left wall of the four-channel sister: the same field"),
        ("BRO", "right wall of the black Union Audio unit"),
    ],
    build=[
        "Flat sheet with 108 holes and two screw holes, open slot, upper fold in front of the slot.",
        "Mirror it for the right side.",
    ],
)
P.part(
    "top_cover",
    "Faceplate (top cover)",
    "plate",
    dict(w=W, d=D, h=PLATE),
    dims=dict(
        corner_r=photo(1.7, "FLAT", "corners of the faceplate", 0.3),
        edge_round=photo(0.5, "HERO", "upper edge all round; it makes the thin bright line along the edge", 0.2),
        plate_screw_hole_dia=flat(5.95, "dark ring round the screw heads", 0.2),
        pot_hole_dia=photo(7.2, "MSPLATE", "holes for the small and medium knobs", 0.15),
        pot_locating_hole_dia=photo(3.2, "MSPLATE", "small hole 8 mm behind each pot hole, hidden under the knob", 0.2),
        fader_pot_hole_dia=photo(8.2, "MSPLATE", "holes of the two channel faders", 0.2),
    ),
    look=dict(type="plate"),
    material="aluminium",
    colour="#252426",
    finish="matt black powder coat with a fine grain (grain size about 0.3 mm), white print",
    detail=[
        "Flat plate, no folds, held by ten black countersunk Torx screws that sit flush.",
        "Hole pattern checked on the bare MasterSounds plate: the same within 0.3 mm.",
        "Every opening is given with its control in assembly.json; the hidden locating holes are 8 mm (faders 10 mm) behind the shaft holes, for Contour and Add Mix 7.8 mm to the left.",
    ],
    refs=[
        ("TOP", "outline and every opening"),
        ("FLAT", "finish, printing, screws"),
        ("MSPLATE", "the bare plate"),
        ("MAGN", "says aluminium"),
    ],
    build=[
        "Flat 2 mm plate with 1.7 mm corner radius, upper edge rounded 0.5 mm.",
        "Cut every opening and slot from assembly.json.",
        "Fine-grain bump on the top, white print from the printing list.",
    ],
    unknown=["alloy", "how it is stiffened below"],
)
P.part(
    "rear_panel",
    "Rear panel (shallow tray)",
    "panel",
    dict(
        w=rd(225.6, "x 2.2 to 227.8", 0.3),
        d=rd(73.6, "z 10.2 to 83.8", 0.3),
        hgt=rd(73.6, "z 10.2 to 83.8", 0.3),
        h=est(T, "same sheet as the case", 0.3),
    ),
    dims=dict(
        corner_cut_w=photo(2.06, "REAR+SIGREAR+THREAR", "all four corners are notched", 0.2),
        corner_cut_h=photo(5.4, "REAR+SIGREAR", "all four corners are notched", 0.3),
        edge_bend_r=photo(1.75, "SIGREAR+THREAR", "all four edges are folded into the case", 0.4),
        fold_depth=est(
            11.0, "the screws of the side walls and of the faceplate stand 6 mm from the rear edge and hold these folds", 2
        ),
        sunk=photo(0.2, "REAR+SIGREAR", "face behind the rear edge of the faceplate", 0.4),
    ),
    look=dict(type="panel"),
    material="painted sheet metal",
    colour="#21201f",
    finish="black coat with a fine grain, white print",
    detail=[
        "Neither raised nor sunk to the eye: its face lies flush with the rear edge of the faceplate (0 to 0.3 mm behind it).",
        "A fine dark joint runs round it; the four corners are cut out 2.06 x 5.4 mm, there one looks into the dark case and, at the top, sees light under the faceplate.",
        "Held by three Torx pan screws of its own (panel_screw), the two XLR sockets add four more.",
    ],
    refs=[
        ("REARD", "outline and holes"),
        ("REAR", "black unit"),
        ("THREAR", "the same photo at 3000 px: folds and corner cuts"),
        ("SIGREAR", "folded edges and corner cuts"),
        ("BO26R", "from behind and above"),
    ],
    build=[
        "Flat sheet with cut corners, all four edges folded 11 mm into the case with a 1.75 mm outer radius.",
        "Cut the holes: RCA 10.2, jacks 10.6, XLR 22.4, insert key 6.0, power switch and DC inlet as their frames.",
        "Print the white words.",
    ],
    unknown=["how deep the folded edges go"],
)
P.part(
    "foot",
    "Rubber foot with a recess for its screw",
    "foot",
    dict(dia=rd(38.1, "both rear feet", 0.2), h=FOOT),
    dims=dict(
        lower_edge_r=rd(4.0, "round lower edge", 0.4),
        straight_side_h=rd(4.0, "upper half", 0.4),
        recess_dia=photo(28.0, "E6UNDER", "opening in the middle, seen from below", 0.8),
        inner_ring_outer_dia=photo(24.0, "E6UNDER", "a second ring inside; a dark groove 2 mm wide lies between", 0.8),
        inner_ring_inner_dia=photo(20.2, "E6UNDER", "", 0.8),
        screw_head_dia=photo(7.7, "E6UNDER", "round glossy head in the middle", 0.6),
        screw_head_above_desk=photo(4.0, "E6UNDER", "from its shift against the rim, camera about 465 mm away", 1.5),
        floor_above_desk=photo(5.5, "E6UNDER", "from its shift against the rim", 1.5),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [0, 5.5],
            [10.0, 5.5],
            [10.2, 1.3],
            [10.7, 0.9],
            [11.6, 0.9],
            [12.0, 1.4],
            [12.0, 5.0],
            [14.0, 5.0],
            [14.0, 0.5],
            [14.5, 0.05],
            [15.05, 0],
            [16.84, 0.49],
            [17.6, 0.98],
            [18.09, 1.47],
            [18.44, 1.97],
            [18.7, 2.46],
            [18.89, 2.95],
            [18.99, 3.44],
            [19.05, 4.0],
            [19.05, 8.0],
            [0, 8.0],
        ],
        base="the desk",
        c="drw",
        src="REARD+E6UNDER",
        tol=0.5,
    ),
    look=dict(type="foot"),
    material="black rubber",
    colour="#0f0f10",
    finish="matt; the screw head glossy black",
    detail=[
        "Wide and flat: 38 mm across, 8 mm high, the lower half is one round 4 mm edge.",
        "The outside is measured on this mixer's own rear drawing. The underside is read on the elara.6 of the same maker, whose drawing shows the same foot (38 x 8 mm, same round edge).",
    ],
    refs=[
        ("REARD", "outline of both rear feet"),
        ("E6UNDER", "the same type from below: recess, inner ring, screw"),
        ("E6DIM", "drawing with sizes: 8.00 mm high, 25 mm from the edges"),
        ("REAR", "both feet from behind"),
        ("SIGREAR", "feet of the signature edition"),
        ("FOOTSHOP", "a foot of the same diameter"),
    ],
    build=["Revolve the profile.", "Glossy black round screw head in the middle."],
    unknown=["underside of the two.valve's own feet: no picture of it from below"],
)
P.part(
    "plate_screw",
    "Countersunk Torx screw, black (faceplate, crossfader, side walls)",
    "screw",
    dict(dia=flat(5.3, "head", 0.2), h=pub(1.65, "ISO14581", "M3")),
    dims=dict(
        thread=pub(3.0, "ISO14581", "M3"),
        torx_point_to_point=pub(2.8, "ISO14581", "T10"),
        torx_depth=pub(0.83, "ISO14581", "largest"),
        opening_dia=flat(5.95, "dark ring round the head", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[1.5, 0], [2.62, 1.45], [2.65, 1.65], [1.4, 1.65], [1.25, 0.85]],
        base="lowest point of the head; the top of the head is level with the faceplate",
        c="pub",
        src="ISO14581",
        tol=0.2,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#121213",
    finish="black, satin",
    detail=[
        "Ten hold the faceplate, two hold the crossfader left and right of its slot, two sit in each side wall near the rear edge (heads there 5.5 +- 0.5 mm on the photos).",
        "The heads sit flush in countersunk holes; a thin dark ring shows round them.",
        "The flat heads mirror a lamp: on the main picture the two at the front left shine white, the others stay dark.",
        "The silver MasterSounds unit has bright screws.",
    ],
    standard="screw_countersunk_torx_iso14581",
    refs=[
        ("FLAT", "all twelve from above"),
        ("ISO14581", "sizes of the head"),
        ("SIGTOP2", "crossfader screws close"),
        ("MSWALL", "flush heads in the side wall"),
        ("MSPLATE", "screws in the bare plate"),
    ],
    build=["Revolve the head, cut a six-lobe T10 socket 0.8 mm deep."],
)
P.part(
    "panel_screw",
    "Rear panel screw, pan head Torx",
    "screw",
    dict(dia=rd(5.6, "head", 0.15), h=rd(2.09, "stands out; 1.26 cylinder, then a dome", 0.3)),
    dims=dict(
        thread=pub(3.0, "ISO14583", "M3"),
        torx_point_to_point=pub(2.8, "ISO14583", "T10"),
        torx_depth=pub(1.27, "ISO14583", "largest"),
        cylinder_h=drw(1.26, "LEFX", "side of the head", 0.3),
    ),
    profile=dict(
        kind="revolve",
        rz=[[2.8, 0], [2.8, 1.26], [2.45, 1.62], [1.9, 1.9], [1.4, 2.03], [1.4, 2.05], [1.35, 0.95]],
        base="the rear panel",
        c="drw",
        src="LEFX",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#17171a",
    finish="black, satin (bright zinc on the signature edition)",
    detail=[
        "Three on the rear, between the phono sockets. The four small screws of the XLR sockets are another kind (xlr_screw)."
    ],
    standard="screw_pan_torx_iso14583",
    refs=[
        ("REARD", "places and diameter"),
        ("REAR", "black heads on the black unit"),
        ("SIGREAR", "bright heads close"),
        ("ISO14583", "sizes of the head"),
    ],
    build=["Revolve the head, cut a six-lobe T10 socket."],
)
P.part(
    "xlr_screw",
    "XLR socket screw, small pan head with a Pozidriv cross",
    "screw",
    dict(
        dia=photo(4.75, "REAR+SIGREAR", "head; the same on all eight screws of both units", 0.12),
        h=est(1.9, "usual for a head of this size", 0.4),
    ),
    dims=dict(
        cross_over_arms=photo(2.8, "REAR+SIGREAR", "tip to tip", 0.2),
        cross_arm_w=photo(0.65, "REAR+SIGREAR", "one arm", 0.15),
        cross_core_dia=photo(1.9, "REAR+SIGREAR", "the wide middle between the arms", 0.2),
        cross_depth=est(1.2, "usual", 0.3),
        tick_len=photo(0.55, "SIGREAR", "thin lines on the head between the arms, the mark of a Pozidriv cross", 0.15),
        tick_w=est(0.1, "hair line", 0.05),
    ),
    profile=dict(
        kind="revolve",
        rz=[[2.3, 0], [2.375, 0.12], [2.375, 0.65], [2.28, 1.0], [2.05, 1.33], [1.7, 1.6], [1.4, 1.74], [0.95, 0.7]],
        base="the rear panel",
        c="est",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#17171a",
    finish="black zinc, smoother and brighter than the panel beside it (bright on the signature edition)",
    detail=[
        "Four on the rear: upper right and lower left of each XLR socket.",
        "Smaller than the three Torx screws of the panel, and with a cross instead of a star.",
    ],
    standard="screw_pan_pozidriv_small",
    refs=[("SIGREAR", "all four close, lines between the arms"), ("REAR", "on the black unit"), ("REARD", "places")],
    build=["Revolve the head, cut the cross 1.2 mm deep, score four thin lines between the arms."],
)

# ---- valve vents ------------------------------------------------------------------------------------------------------------
VENT_X, VENT_Y = [48.0, 52.0, 56.05, 60.0, 64.1, 68.1, 72.1], [
    (172.0, 182.0),
    (167.1, 187.1),
    (164.5, 189.6),
    (162.2, 192.0),
    (164.5, 189.6),
    (167.1, 187.1),
    (172.0, 182.0),
]
P.part(
    "vent_slot",
    "Valve vent slot in the faceplate (an opening, with the dark mesh behind it)",
    "grille",
    dict(
        w=flat(2.1, "slot width", 0.15),
        d=flat(29.8, "longest slot; the length of each is with its place", 0.3),
        h=est(0.05, "a dark strip behind the mesh that marks the place: cut the slot instead", 0.03),
    ),
    dims=dict(end_r=flat(1.05, "round ends", 0.1), pitch=flat(4.02, "slot to slot", 0.05)),
    look=dict(type="vent", style="slot"),
    material="opening, black perforated sheet behind",
    colour="#0a0a0b",
    finish="matt",
    detail=[
        "Seven slots make a diamond-like field over each valve: 10, 20, 25.1, 29.8, 25.1, 20, 10 mm long.",
        "Two fields, 60.05 mm apart.",
        "Behind the slots, touching the faceplate from below, lies the perforated sheet (vent_mesh).",
    ],
    light=None,
    refs=[
        ("TOP", "places and lengths"),
        ("FLAT", "slots with the mesh behind"),
        ("MSHPF", "slots close, from the side"),
        ("MSPLATE", "slots in the bare plate"),
    ],
    build=["Cut slots with round ends (r 1.05) through the faceplate; the mesh shows through."],
)
P.part(
    "vent_mesh",
    "Perforated sheet under the vent slots",
    "grille",
    dict(
        w=flat(26.2, "the part that shows through the slots", 0.3),
        d=flat(29.8, "the part that shows through the slots", 0.3),
        h=est(1.0, "usual perforated sheet", 0.4),
    ),
    dims=dict(
        hole_dia=flat(2.05, "round holes", 0.1),
        hole_pitch=flat(2.765, "along x on the black unit", 0.03),
        hole_row_pitch=flat(2.396, "rows, along y on the black unit; every second row shifted by half a pitch", 0.03),
        top_below_faceplate_top=flat(2.1, "lies against the underside of the 2 mm plate", 0.2),
        whole_w=est(34, "must overlap the slots all round", 6),
        whole_d=est(38, "must overlap the slots all round", 6),
    ),
    look=dict(type="grille"),
    material="perforated steel sheet",
    colour="#29292b",
    finish="satin black",
    detail=[
        "Holes stand in a 60 degree pattern, rows along x on the black unit; on the signature edition the sheet is turned by 90 degrees (pitch 2.75 along y, columns 2.4 apart).",
        "The place of the sheet differs between the two vents and from unit to unit: here it follows the straight picture of the black unit.",
        "When the mixer is on, a red LED below shines up: bright red points in some of the holes, different ones from every side (bonedo photo of a Union Audio unit, MasterSounds pictures). Magnetic Magazine calls the glow soft amber.",
        "The assembled pose keeps it dark, as the three-quarter picture shows it.",
    ],
    refs=[
        ("FLAT", "holes behind the slots"),
        ("SIGTOP2", "holes behind the wider openings of the signature edition"),
        ("MSHPF", "mesh from the side"),
        ("BOGLOW", "red light through both vents, close"),
        ("MAGN", "glow of the valve grate"),
    ],
    build=[
        "Flat sheet, round holes 2.05 mm, 2.765 mm apart in rows 2.396 mm apart.",
        "For the lit state: a small red light #e0141e under each field, some way below the sheet (its depth is not known), and at most a weak warm one #e8641e.",
    ],
    unknown=["true size of the sheet", "how it is fixed"],
)

# ---- knobs ------------------------------------------------------------------------------------------------------------------
KNOB_MAT, KNOB_FIN = (
    "phenolic plastic, one piece, with a glued aluminium disc",
    "high gloss black, sharp edges on the scoops; white line inlaid",
)
KNOB_NOTE = "Type: skirted knob with scooped grip as sold in the SCI RN-99 and TE Alcoswitch PKES60 / 90 / 120 series; the maker of the knobs on this mixer is not printed anywhere."


def knob(
    id,
    name,
    rz,
    dia,
    h,
    cap_dia,
    body,
    axis_top,
    axis_base,
    cutter,
    floor,
    pointer,
    pr,
    under,
    opening,
    count_txt,
    shop,
    pub_dia,
    pub_h,
    style,
):
    cap_h = 0.5
    phi = lambda rc, ax: math.degrees(math.acos((rc**2 + ax**2 - cutter**2) / (2 * rc * ax)))
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=fit(dia, "skirt, widest point; the drawing shows the same"), h=fit(h, "top of the knob above the faceplate", 0.2)
        ),
        look=dict(type="knob", style="cap", cap_color="#d4cdcd", body_color="#0e0e10", ribs=7),
        dims=dict(
            opening_dia=opening,
            underside_above_faceplate=fit(under, "the knob floats: gap under the skirt", 0.25),
            body_dia_at_grip=fit(2 * body, "across two crests, half way up"),
            cap_dia=fit(cap_dia, "aluminium disc", 0.1),
            scoop_count=fit(7, "counted on all photos", 0),
            scoop_cutter_r=fit(cutter, "each scoop is a piece of a cylinder with this radius", 0.2),
            scoop_axis_from_centre_top=fit(axis_top, "centre of that cylinder at the top edge", 0.2),
            scoop_axis_from_centre_base=fit(axis_base, "centre of that cylinder where the scoop meets the skirt", 0.2),
            scoop_floor_r_top=fit(axis_top - cutter, "smallest radius in the middle of a scoop, top", 0.2),
            scoop_floor_r_base=fit(axis_base - cutter, "smallest radius in the middle of a scoop, base", 0.2),
            scoop_ends_at_z=fit(floor, "the scoops stop on the skirt; below this the knob is round", 0.3),
            scoop_opening_deg=fit(round(2 * phi(body, axis_top), 1), "width of one scoop at the crest radius", 1.5),
            pointer_w=fit(pointer, "white line", 0.1),
            pointer_len=fit(
                pr, "part of the line on the flat top, from the aluminium disc to where the crest starts to fall", 0.2
            ),
            pointer_total="runs from the aluminium disc over the crest, down the body and across the skirt to its edge",
            pointer_sunk=fit(0.3, "at the top corner; on the body it lies flush", 0.15),
            shaft_dia=tp(6.0, "RK27" if id == "knob_large" else "KNOBSCI", "6.1 or 6.4 mm bore for a 6 mm shaft", 0.4),
        ),
        profile=dict(
            kind="revolve",
            what="outline through two crests (the widest shape); cut the scoops out of it",
            rz=rz + [[cap_dia / 2, h - cap_h], [0, h - cap_h]],
            base="top face of the faceplate; the skirt starts above it",
            c="photo",
            src=SIX,
            tol=0.15,
        ),
        material=KNOB_MAT,
        colour="#0e0e10",
        finish=KNOB_FIN,
        detail=[
            f"Seven concave scoops, {360 / 7:.2f} degrees apart, leave seven narrower crests; the white line runs down the middle of one crest.",
            "The scoops end in a crisp arch on the skirt; the skirt itself is round, with a sloped top and a soft edge.",
            "The rim round the aluminium disc is slightly domed; the disc lies level with it (piece " + id + "_disc).",
            "On a real unit no knob stands perfectly straight: on the black one the discs lean 0.3 to 0.7 mm to one side of the shaft. A random lean of 0.5 to 1.5 degrees looks right.",
            KNOB_NOTE,
            f"Published for that type: {pub_dia} mm across, {pub_h} mm high; here it measures {dia:g} across and {h - under:.1f} from skirt to top.",
            count_txt,
        ],
        motion=dict(
            kind="rotate",
            axis="z",
            range_deg=drw(296, "TOP", "end dots of the printed ring", 5),
            centre_click="EQ knobs have a middle mark; a detent is not stated",
        ),
        mount="set screw on a 6 mm shaft",
        refs=[
            ("SIGL2", "side, scoops and white line close"),
            ("SIGF2", "low front view"),
            ("HERO", "on the black unit"),
            ("LEFX", "plan drawing"),
            (shop, "the knob type on its own, shop page"),
            ("KNOBPIC_" + shop[-1], "the knob type on its own, close"),
            ("KNOBTE", "data sheet of the same type"),
        ],
        build=[
            "Revolve the profile (outline through the crests).",
            "Cut seven scoops with a cylinder of scoop_cutter_r whose axis leans from scoop_axis_from_centre_base to scoop_axis_from_centre_top; stop them at scoop_ends_at_z.",
            "Sink the 0.5 mm seat for the aluminium disc.",
            "Inlay the white line along the middle of one crest, from the disc to the edge of the skirt.",
            "Round the scoop edges 0.2 mm for the gloss highlight.",
        ],
        unknown=["set screw place", "knob maker"],
    )
    P.part(
        id + "_disc",
        "Aluminium disc of the " + name.lower(),
        "other",
        dict(dia=fit(cap_dia, "bright disc", 0.1), h=est(cap_h, "thin sheet let into the knob", 0.2)),
        dims=dict(edge_line_w=fit(0.15, "dark joint round the disc", 0.1)),
        look=dict(type="disc"),
        material="aluminium",
        colour="#d4cdcd" if id != "knob_large" else "#e8e4e3",
        finish="spun: fine circles, two bright fans that turn with the light",
        detail=[
            "Flat, level with the black rim round it.",
            "The fans come from the circular grain: use an anisotropic finish round the centre.",
        ],
        refs=[("SIGL2", "disc close"), ("SIGTOP", "all discs from above"), (shop, "the knob type on its own")],
        build=["Flat disc, radial anisotropic metal."],
    )


knob(
    "knob_small",
    "Small knob",
    [
        [9.55, 2.5],
        [9.8, 3.2],
        [9.9, 3.8],
        [9.78, 4.3],
        [9.48, 4.78],
        [9.12, 5.2],
        [8.8, 5.55],
        [8.45, 6.0],
        [8.25, 6.7],
        [8.17, 7.6],
        [8.1, 10.0],
        [8.05, 12.4],
        [8.03, 13.1],
        [7.95, 13.7],
        [7.75, 14.12],
        [7.35, 14.45],
        [6.9, 14.68],
        [6.35, 14.8],
        [5.9, 14.86],
        [5.3, 14.93],
        [4.86, 14.93],
    ],
    19.8,
    14.93,
    9.72,
    8.1,
    11.47,
    11.6,
    4.42,
    5.6,
    1.08,
    1.45,
    2.5,
    photo(7.2, "MSPLATE", "shaft hole in the plate, hidden under the knob", 0.2),
    "17 on the mixer: aux, trim, three EQ bands and high pass on both channels, Master, Booth, Phones, Contour, Add Mix.",
    "KNOB_F",
    19.5,
    11.5,
    "cap",
)
knob(
    "knob_medium",
    "Medium knob (isolator)",
    [
        [12.95, 0.8],
        [13.15, 1.7],
        [13.17, 3.6],
        [13.1, 4.2],
        [12.9, 4.7],
        [12.6, 5.1],
        [12.3, 5.5],
        [12.05, 6.2],
        [11.95, 7.5],
        [11.88, 11.0],
        [11.84, 14.0],
        [11.82, 15.0],
        [11.75, 15.7],
        [11.5, 16.2],
        [11.0, 16.52],
        [10.0, 16.8],
        [9.55, 16.88],
        [9.0, 16.93],
        [7.89, 16.97],
    ],
    26.34,
    16.97,
    15.8,
    11.88,
    19.34,
    19.5,
    8.44,
    5.2,
    1.35,
    2.0,
    0.8,
    photo(7.2, "MSPLATE", "shaft hole in the plate, hidden under the knob", 0.2),
    "Three on the mixer: isolator High, Mid, Low.",
    "KNOB_D",
    26.8,
    15.8,
    "cap",
)
knob(
    "knob_large",
    "Large knob (channel fader)",
    [
        [16.3, 1.0],
        [16.4, 2.0],
        [16.35, 3.2],
        [16.1, 3.75],
        [15.75, 4.25],
        [15.4, 4.7],
        [15.1, 5.1],
        [14.85, 5.6],
        [14.68, 6.3],
        [14.6, 7.5],
        [14.58, 10.0],
        [14.6, 14.0],
        [14.62, 16.6],
        [14.56, 17.45],
        [14.38, 17.98],
        [14.05, 18.3],
        [13.5, 18.48],
        [12.95, 18.6],
        [12.1, 18.67],
        [11.52, 18.7],
    ],
    32.8,
    18.7,
    23.0,
    14.58,
    20.54,
    20.7,
    7.11,
    5.3,
    1.35,
    1.8,
    1.0,
    photo(8.2, "MSPLATE", "shaft hole in the plate, hidden under the knob", 0.2),
    "Two on the mixer: the rotary channel faders. On the black unit the left one sits about 0.5 mm higher.",
    "KNOB_C",
    33,
    16,
    "cap",
)
P.part(
    "pot_nut",
    "Hex nut of the small potentiometers",
    "other",
    dict(dia=fit(13.9, "across the corners", 0.5), h=fit(2.0, "seen in the gap under the small knobs", 0.4)),
    dims=dict(across_flats=fit(12.0, "nut", 0.5)),
    look=dict(type="nut"),
    material="nickel plated steel or brass",
    colour="#8d8d8f",
    finish="satin nickel, in deep shadow",
    detail=["Only a dark hint of it shows under the floating skirt of the small knobs."],
    refs=[("SIGF2", "gap under the small knobs"), ("SIGL", "gap under the small knobs from the side")],
    build=["Hexagon 12 mm across flats, 2 mm high, on the faceplate round the shaft hole."],
    unknown=["thread size"],
)

# ---- keys -------------------------------------------------------------------------------------------------------------------
P.part(
    "key_pre",
    "Pre key (aux before or after the fader)",
    "button",
    dict(dia=fit(4.7, "black cap", 0.15), h=fit(6.2, "standing out (post fader)", 0.2)),
    dims=dict(
        opening_dia=flat(5.9, "hole in the faceplate", 0.2),
        top_rim_w=fit(0.35, "rim round the dished top", 0.1),
        dish_depth=est(0.3, "shading of the top", 0.15),
    ),
    profile=dict(
        kind="revolve",
        rz=[[2.35, 0], [2.35, 5.95], [2.25, 6.15], [2.12, 6.2], [2.0, 6.15], [1.85, 5.92], [0, 5.88]],
        base="top face of the faceplate",
        c="photo",
        src=SIX,
        tol=0.2,
    ),
    look=dict(type="button", style="unlit", shape="round", cap_color="#29292b", hole_dia=5.9),
    material="black plastic",
    colour="#29292b",
    finish="satin black, not lit",
    detail=["Push-push switch: out = post fader, pressed = pre fader.", "Dished top with a thin rim."],
    motion=dict(
        kind="press",
        axis="z",
        travel_mm=est(2.5, "latching switch; the pressed key is not on a solved picture", 1.0),
        latching=True,
    ),
    mount="cap of a push-push switch on the circuit board",
    refs=[("SIGL2", "side of the key"), ("FLAT", "from above"), ("GCH", "what it does"), ("THOFF", "from above, second photo")],
    build=["Revolve the profile."],
    unknown=["height when pressed"],
)
P.part(
    "key_riaa",
    "RIAA / Line key",
    "button",
    dict(dia=fit(6.0, "clear cap", 0.15), h=fit(7.0, "out: RIAA, not lit", 0.2)),
    dims=dict(
        opening_dia=flat(7.0, "hole in the faceplate", 0.2),
        h_pressed=fit(4.0, "pressed: Line, lit red", 0.3),
        hole_centre_from_cap_x=flat(-0.25, "the caps sit 0.25 mm right of the hole centre on the black unit", 0.15),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.0, 0], [3.0, 6.55], [2.88, 6.86], [2.6, 7.0], [0, 7.0]],
        base="top face of the faceplate",
        c="photo",
        src=SIX,
        tol=0.2,
    ),
    look=dict(type="button", style="lit_full clear", shape="round", cap_color="#7d787f", light="#e8343f", hole_dia=7.0),
    material="clear transparent plastic over an LED",
    colour="#8a868c",
    finish="glossy, transparent",
    light=dict(
        colour="#e8343f",
        where="the whole cap when pressed (Line)",
        off="clear, looks grey: #7d787f; the dark inside of the switch shows through",
    ),
    detail=[
        "Out = RIAA (phono), dark. Pressed in = Line, 3 mm lower and lit red (blue on the signature edition).",
        "MasterSounds fits opal white caps instead of clear ones; on the bonedo unit they stand 5.9 mm out, and glow red over the whole cap when pressed.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=fit(3.0, "7.0 out, 4.0 in", 0.35), latching=True),
    refs=[
        ("SIGL2", "side of the key"),
        ("THON", "both keys pressed and lit red"),
        ("MSMID", "opal caps lit red, close"),
        ("THOFF", "both keys not lit"),
        ("GCH", "what it does"),
    ],
    build=["Revolve the profile in clear plastic.", "Small dark plunger and LED inside.", "Lit state: red glow, key 3 mm lower."],
)
P.part(
    "key_split",
    "Split key",
    "button",
    dict(dia=fit(6.0, "white cap", 0.15), h=fit(5.0, "not pressed", 0.2)),
    dims=dict(
        opening_dia=flat(7.0, "hole in the faceplate; 6.4 on the bare MasterSounds plate", 0.2),
        h_pressed=photo(3.3, "BOLEFT", "pressed and lit; the cap seen from the side on the solved test photo", 0.4),
        edge_r=fit(0.4, "rounded top edge", 0.15),
        hole_centre_from_cap_x=flat(-0.25, "the cap sits 0.25 mm right of the hole centre on the black unit", 0.15),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.0, 0], [3.0, 4.6], [2.88, 4.88], [2.6, 5.0], [0, 5.0]],
        base="top face of the faceplate",
        c="photo",
        src=SIX,
        tol=0.2,
    ),
    look=dict(type="button", style="lit_full", shape="round", cap_color="#e1e3ef", light="#f0323f", hole_dia=7.0),
    material="opal white translucent plastic",
    colour="#e1e3ef",
    finish="glossy",
    light=dict(
        colour="#f0323f",
        where="the whole cap when split cue is on: bright red on the MasterSounds pictures from above, pale pink #f0bfce in daylight",
        off="opal white #e1e3ef",
    ),
    detail=["Out = off, white. Pressed = split cue on, 1.7 mm lower and lit red.", "The same key sits on the elara.4 mk2."],
    motion=dict(kind="press", axis="z", travel_mm=photo(1.7, "BOLEFT+" + SIX, "5.0 out, 3.3 in", 0.5), latching=True),
    refs=[
        ("SIGR2", "side of the key"),
        ("FLAT", "from above"),
        ("MSMID", "lit red, from above, close"),
        ("BOLEFT", "pressed and lit, from the side"),
        ("GMAS", "what it does"),
        ("SIGTOP2", "white key at an angle"),
    ],
    build=["Revolve the profile in opal plastic.", "Lit state: red glow through the whole cap, key 1.7 mm lower."],
)
P.part(
    "cue_key",
    "Cue key: 16 mm metal push button with ring light",
    "button",
    dict(dia=fit(17.9, "bezel, outer edge", 0.15), h=fit(2.75, "top of the button in the middle", 0.15)),
    dims=dict(
        opening_dia=photo(16.2, "MSPLATE", "hole in the faceplate, hidden under the bezel", 0.15),
        bezel_edge_h=fit(0.35, "thin straight edge", 0.15),
        bezel_cone_top_dia=fit(14.0, "end of the cone", 0.2),
        bezel_flat_h=fit(1.6, "flat ring", 0.2),
        ring_outer_dia=fit(11.9, "ring light", 0.15),
        ring_inner_dia=fit(9.3, "ring light", 0.15),
        button_dia=fit(9.2, "middle button", 0.15),
        button_above_bezel=fit(1.15, "middle button", 0.2),
        body_dia_below=pub(16.0, "CUESHOP", "thread through the faceplate"),
        body_length_below=tp(31.0, "CUEPDF", "from the bezel down, with terminals", 1.0),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [8.95, 0],
            [8.95, 0.35],
            [7.0, 1.6],
            [5.95, 1.6],
            [5.95, 1.3],
            [4.65, 1.3],
            [4.65, 1.6],
            [4.6, 2.65],
            [4.5, 2.75],
            [0, 2.75],
        ],
        base="top face of the faceplate",
        c="photo",
        src=SIX,
        tol=0.15,
    ),
    look=dict(
        type="button",
        style="halo metal_bezel",
        shape="round",
        cap_color="#1b1b1b",
        ring_light=dict(inner_dia=9.3, outer_dia=11.9, color="#e8343f", lit=False),
        light="#e8343f",
        hole_dia=16.2,
    ),
    material="black anodised or plated metal",
    colour="#1f1f20",
    finish="bezel polished black metal with soft fan-like reflections, middle button spun with fine circles",
    light=None,
    detail=[
        "Stands on the faceplate: a cone rises from a thin edge to a flat ring, then the light ring (piece cue_ring), then the round middle button that stands 1.15 mm higher.",
        "Off: the ring is milky grey. On: the ring glows red, only the ring.",
    ],
    motion=dict(
        kind="press",
        axis="z",
        travel_mm=est(1.5, "usual for 16 mm metal buttons", 0.7),
        latching=False,
        note="the logic toggles; the button springs back",
    ),
    mount="nut from below on a 16 x 1 mm thread",
    standard="similar: 16 mm ring-lit metal push button (SparkFun COM-11966)",
    refs=[
        ("SIGTOP2", "both keys lit, at an angle"),
        ("SIGL2", "cone and button from the side"),
        ("FLAT", "from above, off"),
        ("THON", "black unit, lit"),
        ("BOGLOW", "lit and unlit side by side, close"),
        ("CUESHOP", "the button type on its own"),
        ("CUEPDF", "sizes of the type"),
        ("CUEDRW", "drawing with sizes of the type"),
    ],
    build=["Revolve the profile.", "Set the light ring into its groove.", "Middle button: spun metal, radial anisotropy."],
    unknown=["maker of the button"],
)
P.part(
    "cue_ring",
    "Light ring of the cue key",
    "light",
    dict(dia=fit(11.9, "outer edge", 0.15), h=est(0.5, "only its top shows", 0.2)),
    dims=dict(
        inner_dia=fit(9.3, "inner edge", 0.15),
        ring_w=fit(1.3, "bright band", 0.15),
        top_above_faceplate=fit(1.5, "just below the flat ring of the bezel", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[4.65, 0], [5.95, 0], [5.95, 0.5], [4.65, 0.5]],
        base="groove of the cue key",
        c="photo",
        src=SIX,
        tol=0.15,
    ),
    look=dict(type="light"),
    material="milky translucent plastic",
    colour="#656366",
    finish="satin",
    light=dict(colour="#e8343f", where="the whole ring; core almost white #ffd392, edge #e04a30", off="milky grey #656366"),
    refs=[("SIGTOP2", "lit ring close"), ("FLAT", "ring when off"), ("THON", "lit on the black unit")],
    build=["Flat ring, 1.3 mm wide, emissive red when cue is on."],
)

# ---- toggle, LEDs ----------------------------------------------------------------------------------------------------------
P.part(
    "toggle",
    "Crossfader assign toggle",
    "switch",
    dict(
        w=fit(6.1, "round threaded bush", 0.15),
        d=fit(6.1, "round threaded bush", 0.15),
        h=fit(7.1, "tip of the lever, middle position", 0.2),
    ),
    dims=dict(
        opening_dia=flat(6.5, "hole in the faceplate", 0.15),
        bush_dia=fit(6.1, "end face, level with the faceplate", 0.1),
        bush_bore_dia=fit(3.9, "dark hole round the lever", 0.15),
        key_notch_w=fit(0.75, "notch on the right side of the bush", 0.15),
        lever_dia=fit(2.6, "round lever", 0.1),
        ball_centre_z=fit(5.8, "round tip, radius 1.3", 0.2),
        throw_deg=tp(12.5, "TOGGLE", "to each side", 1),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.05, 0], [3.05, 0.05], [1.95, 0.05], [1.3, 0.05], [1.3, 5.8], [1.2, 6.3], [0.92, 6.72], [0.5, 7.0], [0, 7.1]],
        base="top face of the faceplate",
        c="photo",
        src=SIX,
        tol=0.2,
    ),
    look=dict(type="switch", style="toggle metal", positions=["X", "off", "Y"], position=1),
    material="nickel plated brass bush, steel lever",
    colour="#b8b5b0",
    finish="bright nickel",
    detail=[
        "Three positions: left X, middle off, right Y; the pictures show the middle.",
        "No nut on top: the bush ends level with the faceplate and is held from below.",
        "The lever leans about 12.5 degrees left or right.",
    ],
    motion=dict(kind="tilt", axis="y", positions_deg=[-12.5, 0, 12.5]),
    standard="toggle_mini_6mm",
    refs=[
        ("SIGTOP2", "lever and bush close"),
        ("MSHPF", "toggle beside the vents"),
        ("FLAT", "from above, notch on the right"),
        ("TOGGLE", "sizes of the type"),
        ("GCUE", "what it does"),
    ],
    build=[
        "Bush: tube 6.1 / 3.9 mm, level with the plate, with a small notch at the right.",
        "Lever: 2.6 mm rod with a round tip.",
    ],
)
LED_COL = dict(
    red=("#d81e30", "PK", "MS4SEC+MS4TOP+MS4BLUE", "seen lit only on the four-channel MasterSounds sister"),
    orange=("#f0561f", "+9", "MS4SEC+MS4TOP+MS4BLUE", "seen lit only on the four-channel MasterSounds sister"),
    amber=(
        "#ff9a1e",
        "+6 and +3",
        "MS4SEC+BOGLOW+BO4LED+MSBK",
        "Union Audio units look orange (core #fdb031, edge #f9592c), MasterSounds pictures yellow amber (#fbd84f to #ffa41e)",
    ),
    green=(
        "#bcdc34",
        "0 to -25",
        "HERO+BOLEDS+BO4UA+MS4SEC",
        "yellow green on this unit (#c4d05a to #e0e36c on the three-quarter picture); the MasterSounds pictures show a pure green (#54d14a)",
    ),
)
for c, (hexc, where, lit_src, seen) in LED_COL.items():
    P.part(
        f"led_{c}",
        f"Level LED, {c}",
        "led",
        dict(dia=flat(3.15, "lens", 0.1), h=est(0.05, "flat top level with the faceplate", 0.15)),
        dims=dict(
            opening_dia=flat(3.65, "hole in the faceplate", 0.15),
            inner_ring_dia=flat(1.95, "a ring shows inside the lens", 0.15),
            body_length_below=est(5.0, "usual flat-top 3 mm LED", 1.0),
        ),
        look=dict(type="led", style="lens", shape="round", light=hexc, lit=False, off_color="#6b6c6e"),
        material="milky epoxy, flat top",
        colour="#6b6c6e",
        finish="satin",
        light=dict(
            colour=hexc,
            where="the whole lens, brighter in the middle",
            off="milky grey #6b6c6e" + ("; a faint green tint under strong light" if c == "green" else ""),
        ),
        detail=[f"Used for {where} dB.", "Lit colour: " + seen + ".", "When off all LEDs look nearly the same: milky grey."],
        standard="similar: led_3mm with a flat top",
        refs=[(k, "lit") for k in lit_src.split("+")] + [("FLAT", "off, from above"), ("LEDPDF", "3 mm LED")],
        build=["Flat round lens level with the plate, thin dark gap round it."],
        unknown=["lit colour on a Union Audio unit: no picture shows this one lit there"] if c in ("red", "orange") else [],
    )

# ---- meters ----------------------------------------------------------------------------------------------------------------
# The dial lies 7.55 mm below the faceplate: found by laying it flat from seven solved pictures, they agree only at this depth. The
# straight-on picture sees it from a point 1217 mm above (107.3, 291.9), so every reading on it is moved to its true place here.
VC, SEEN_FROM, D_DIAL, D_NEEDLE, D_MASK = (149.97, 30.55), (107.3, 291.9, 1217.0), 7.55, 6.05, 3.1
r2 = lambda x, y, d=D_DIAL: [
    round(SEEN_FROM[i] + (v - SEEN_FROM[i]) * (1 + d / SEEN_FROM[2]) - VC[i], 2) for i, v in ((0, x), (1, y))
]
DIAL = dict(
    origin="centre of the window, x right, y toward the player, mm; read on the black unit, left meter, and corrected for the depth of the dial",
    card=dict(top_edge_y=-17.0, mask_edge_y=r2(0, 34.14, D_MASK)[1], color="#d6d1a6", color_lit="#e5e585"),
    scale_arc=dict(
        centre=[-0.12, 20.17],
        r=25.87,
        points=[r2(140.5, 28.17), r2(144.8, 27.0), r2(149.67, 26.5), r2(153.14, 26.78)],
        line_mm=0.25,
        color="#1a1a1a",
    ),
    red_band=dict(points=[r2(154.1, 26.7), r2(157.3, 27.4), r2(160.3, 28.5)], line_mm=0.75, color="#d8402c"),
    ticks=[
        dict(at=n, outer=r2(*a), inner=r2(*b), color="#d8402c" if red else "#1a1a1a", line_mm=0.3 if n else 0.2)
        for n, a, b, red in [
            ("stop", (138.28, 26.97), (139.53, 28.67), 0),
            ("20", (139.53, 26.5), (140.5, 28.17), 0),
            ("10", (142.8, 25.39), (143.47, 27.19), 0),
            ("7", (145.36, 24.92), (145.83, 26.64), 0),
            (None, (146.7, 24.78), (147.08, 26.5), 0),
            ("5", (147.94, 24.69), (148.17, 26.5), 0),
            (None, (149.28, 24.64), (149.36, 26.44), 0),
            ("3", (150.44, 24.61), (150.36, 26.44), 0),
            (None, (151.6, 24.64), (151.47, 26.5), 0),
            (None, (152.9, 24.78), (152.64, 26.64), 0),
            ("0", (154.53, 25.1), (154.1, 26.78), 1),
            (None, (155.58, 25.3), (155.2, 26.4), 1),
            (None, (156.9, 25.67), (156.47, 26.72), 1),
            (None, (158.2, 26.1), (157.7, 27.1), 1),
            (None, (159.2, 26.4), (158.6, 27.5), 1),
            (None, (160.1, 26.8), (159.6, 27.8), 1),
            ("3", (161.2, 27.33), (160.36, 28.72), 1),
        ]
    ],
    numbers=[
        dict(text=t, centre=r2(x, y), height_mm=1.35, color="#d8402c" if red else "#1a1a1a")
        for t, x, y, red in [
            ("-", 136.7, 26.9, 0),
            ("20", 138.7, 24.75, 0),
            ("10", 142.3, 23.8, 0),
            ("7", 145.4, 23.25, 0),
            ("5", 147.75, 22.95, 0),
            ("3", 150.55, 22.95, 0),
            ("0", 154.85, 23.5, 1),
            ("3", 159.0, 24.5, 1),
            ("+", 162.8, 27.2, 1),
        ]
    ],
    lettering="wide sans serif numbers, each 1.35 mm wide and 1.35 mm high; the zeros have a slash; numbers on one scale stand upright, not along the arc",
    dots=dict(
        points=[
            [-9.7, -3.0],
            [-8.65, -3.45],
            [-7.12, -3.91],
            [-5.69, -4.25],
            [-3.86, -4.6],
            [-2.25, -4.76],
            [-0.8, -4.86],
            [0.66, -4.82],
            [1.87, -4.78],
            [2.86, -4.64],
            [4.24, -4.43],
        ],
        dot_mm=0.25,
        color="#6a6640",
        what="marks of the percent scale, 0 to 100 in tens",
    ),
    percent=[
        dict(text=t, centre=r2(x, y), height_mm=0.9)
        for t, x, y in [
            ("0", 140.6, 30.1),
            ("20", 143.2, 29.15),
            ("40", 146.1, 28.45),
            ("60", 148.8, 28.3),
            ("80", 151.5, 28.35),
            ("100%", 155.1, 28.75),
        ]
    ],
    word=dict(text="VU", centre=r2(149.7, 31.65), w=4.0, height_mm=1.45, color="#1a1a1a"),
    brand_zone=dict(rect=[-7.0, 0.9, 7.0, 2.1], note="tiny maker name of the meter, half hidden by the mask: leave blank"),
)
deep = lambda v, how=None, tol=0.25: photo(
    v, "SIGTOP+" + SIX + "+FLAT", how, tol
)  # depths below the faceplate: the pictures only agree at one depth
LIFT = "Depths are as seen through the window. A clear front 1.2 mm thick lifts what lies behind it by about 0.4 mm: for a render with real refraction set dial, needle and mask 0.4 mm lower."
P.part(
    "vu_window",
    "VU meter window: clear round housing",
    "lens",
    dict(
        dia=flat(36.2, "outer edge of the clear housing", 0.25),
        h=deep(7.55, "from the front of the window down to the dial", 0.3),
    ),
    dims=dict(
        inner_dia=flat(34.0, "inside of the clear wall", 0.3),
        wall=flat(1.1, "clear wall round the dial", 0.2),
        front_above_faceplate=flat(0.0, "front face level with the faceplate", 0.3),
        edge_r=photo(0.4, "MSVU", "bright rounded front edge", 0.2),
        front_thickness=est(1.2, "usual moulded window", 0.4),
    ),
    profile=dict(
        kind="revolve",
        what="a cup upside down: wall and front; the thickness of the front is an estimate",
        rz=[[17.0, 0], [18.1, 0], [18.1, 7.15], [17.98, 7.43], [17.7, 7.55], [0, 7.55], [0, 6.35], [17.0, 6.35], [17.0, 0]],
        base="level of the dial, 7.55 mm below the faceplate",
        c="photo",
        src="FLAT+MSVU+" + SIX,
        tol=0.3,
    ),
    look=dict(type="led_meter", style="analogue vu, clear round window"),
    material="clear acrylic",
    colour="#d8dade",
    finish="polished, strong reflections on the round edge",
    detail=[
        "A clear cup stands in the round hole of the faceplate, its front level with the plate; its wall shows as a bright ring.",
        "Behind it, from the front: the dark mask 3.1 mm, the needle 6.05 mm, the dial 7.55 mm below the faceplate.",
        LIFT,
        "Below the plate the meter body is wider than the window: the dial card reaches at least 19 mm from the centre.",
        "The signature edition adds a silver ring round the window.",
    ],
    standard="similar: TR-35 round VU meter (33.9 mm round part, 35 x 35 mm body)",
    refs=[
        ("MSVU", "window edge and dial close"),
        ("FLAT", "both windows from above"),
        ("SIGR", "depth of dial and mask, close"),
        ("BONEDO", "says 36 mm"),
        ("VUTYPE", "a similar meter with its body"),
    ],
    build=["Clear cup 36.2 mm outside, 34 mm inside, rounded front edge."],
    unknown=["maker of the meter", "depth of the body", "true thickness of the front"],
)
P.part(
    "vu_dial",
    "VU meter dial",
    "display",
    dict(dia=flat(34.0, "the part that shows inside the clear wall", 0.3), h=est(0.3, "printed card", 0.2)),
    dims=dict(
        opening_dia=flat(36.6, "hole in the faceplate for the clear housing", 0.3),
        below_faceplate=deep(7.55, "face of the dial under the top of the faceplate", 0.3),
        card_top_edge_from_centre=deep(17.0, "straight upper edge; behind it the dark inside shows", 0.3),
        card_w=est(38.0, "wider than the window: its upper corners show 19 mm from the centre", 2.0),
        mask_line_from_centre=deep(2.93, "lower edge of the visible field, black unit; 4.2 on the signature edition", 0.2),
    ),
    look=dict(type="display", style="analogue vu round", accent="#d8402c", screen_color="#d6d1a6"),
    printed=DIAL,
    material="printed card, lit from behind or from the edge",
    colour="#d6d1a6",
    finish="matt pale yellow, black and red print",
    light=dict(
        colour="#e5e585",
        where="the whole pale field, brighter in the middle; turns red when the level passes 0 to +3 VU (guide): then the middle is a pale pink white #fef5e6 to #f7c9cb and the rim of the window deep red",
        off="pale yellow grey #d6d1a6",
    ),
    detail=[
        "Pale upper field with the VU scale, everything in front of the mask line is covered by the dark mask (piece vu_mask).",
        "All ticks, numbers and the arc are listed under printed, measured from the window centre on the left meter; in the right window the whole dial sits 0.34 mm further left and 0.15 mm further back.",
        "MasterSounds pictures show a warmer, more orange light. The signature edition has another print: slanted numbers and the maker badge instead of VU.",
    ],
    refs=[
        ("FLAT", "dial from above, off"),
        ("THON", "dial lit"),
        ("THOFF", "dial not lit"),
        ("MSVU", "dial close, lit"),
        ("SIGR", "depth of the dial"),
        ("VUREAL", "both dials lit, needles at rest"),
        ("BOMETER", "both dials lit red"),
        ("GXF", "how the light changes"),
    ],
    build=[
        "Pale card about 38 mm wide, 7.55 mm below the plate, cut straight 17.0 mm behind the window centre; it runs on below the mask.",
        "Draw arc, ticks and numbers from the list.",
        "Light it evenly from the upper edge.",
    ],
    unknown=["true outline of the card"],
)
P.part(
    "vu_mask",
    "VU meter mask",
    "other",
    dict(
        w=deep(33.5, "chord of the window at the mask line", 0.3),
        d=deep(14.07, "from the mask line to the inside of the clear wall", 0.3),
        h=est(2.5, "covers the needle bearing and leaves room for the needle below it", 0.8),
    ),
    dims=dict(
        round_edge_r=flat(17.0, "follows the inside of the clear housing", 0.2),
        mask_line_from_centre=deep(2.93, "straight rear edge, black unit; 4.2 on the signature edition", 0.2),
        top_below_faceplate=deep(3.1, "upper face", 0.2),
    ),
    look=dict(type="mask"),
    material="dark plastic",
    colour="#545254",
    finish="satin dark grey; looks black when the dial is lit",
    detail=["A circle segment: straight rear edge, round front edge."],
    refs=[
        ("FLAT", "dark lower part of both meters"),
        ("THON", "black against the lit dial"),
        ("MSVU", "mask close"),
        ("SIGR", "height of the mask above the dial"),
    ],
    build=["Circle segment, radius 17 mm, cut along the mask line."],
)
P.part(
    "vu_needle",
    "VU meter needle",
    "other",
    dict(
        w=flat(0.5, "orange-red line", 0.15), d=flat(22.1, "from the hidden pivot to the tip", 0.8), h=est(0.2, "thin strip", 0.1)
    ),
    dims=dict(
        visible_length=flat(12.35, "at rest, from the mask line to the tip", 0.3),
        below_faceplate=deep(6.05, "1.5 mm above the dial", 0.3),
        pivot_from_centre_y=flat(
            10.1,
            "where the line of the needle at rest crosses the middle line of the scale, hidden by the mask; the scale ticks aim at 11 to 12",
            1.5,
        ),
        pivot_from_centre_x=flat(-0.12, "middle of the scale arc; -0.46 in the right window", 0.2),
        rest_angle_deg=flat(-35.3, CLOCK + "; -37.2 in the right window", 1.0),
        full_angle_deg=est(36, "mirror image of the rest angle, end of the red band", 3),
    ),
    look=dict(type="needle"),
    material="thin metal or plastic",
    colour="#d9542f",
    finish="matt orange-red",
    detail=["At rest it points to the stop left of 20."],
    motion=dict(kind="rotate", axis="z", range_deg=est(72, "from rest to the end of the red band", 4)),
    refs=[("FLAT", "at rest"), ("THON", "near the middle"), ("MSVU", "close"), ("SIGR", "height above the dial")],
    build=["Thin strip turning round the pivot."],
)

# ---- crossfader ------------------------------------------------------------------------------------------------------------
P.part(
    "crossfader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=fit(10.9, "foot of the cap, along the travel", 0.2),
            d=fit(20.1, "foot of the cap, front to rear", 0.2),
            h=fit(16.95, "top of the cap above the faceplate", 0.2),
            color="#17171a",
            finish="satin",
            shape="fin",
            line=True,
            line_color="#9e2f31",
        )
    ),
    dims=dict(
        underside_above_faceplate=fit(3.0, "gap under the cap", 0.25),
        top_w=fit(6.0, "flat top, edges rounded 0.5", 0.2),
        top_d=fit(19.1, "top, front to rear", 0.2),
        stripe_w=flat(1.2, "coloured line along the middle of the top, over both ends and down", 0.2),
        stripe_groove_w=flat(0.3, "thin dark line on both sides of it", 0.15),
    ),
    profile=dict(
        kind="outlines",
        what="wide = seen from the front (x from the middle), narrow = seen from the side (y from the middle), z above the faceplate",
        wide=[[-5.45, 3], [5.45, 3], [3.3, 16.45], [2.8, 16.95], [-2.8, 16.95], [-3.3, 16.45]],
        narrow=[[-10.05, 3], [10.05, 3], [9.65, 16.6], [9.3, 16.95], [-9.3, 16.95], [-9.65, 16.6]],
        c="photo",
        src=SIX,
        tol=0.2,
    ),
    look=dict(type="crossfader"),
    material="black plastic",
    colour="#17171a",
    finish="satin black, red line (white on MasterSounds units, on the signature edition and on the unit bonedo tested in 2026)",
    detail=[
        "All four sides are flat and lean inward.",
        "The line is set into the middle, crosses the top from front to rear and runs down both ends.",
        "Its red looks dark (#812b2c) on the maker pictures and brighter (#be4c4b) on the shop photo with flash.",
    ],
    motion=dict(
        kind="slide", axis="x", travel_mm=pub(41, "INNO", "the drawn slot is 52 mm long and leaves about 41 for the cap stem")
    ),
    mount="pushed on an 8 mm wide stem",
    refs=[
        ("SIGF2", "side outline"),
        ("SIGR2", "end outline"),
        ("SIGTOP2", "cap at an angle"),
        ("FLAT", "red line, from above"),
        ("MSXF", "MasterSounds cap with a white line, close"),
        ("MS4ANG", "cap at an angle, close"),
        ("THON", "red line close, 3000 px"),
        ("BOLEDS", "Union Audio cap with a white line"),
        ("E4F", "same cap on the elara.4 mk2"),
    ],
    build=["Body = overlap of the two outlines.", "Round all edges 0.5 mm.", "Inlay the line."],
    unknown=["underside of the cap"],
)
P.part(
    "crossfader_stem",
    "Crossfader stem with its sliding board",
    "lever",
    dict(w=pub(8.0, "INNO", "stem width"), d=est(1.2, "usual fader stem", 0.3), h=est(8.0, "from the slot into the cap", 2)),
    dims=dict(
        board_w=flat(22.4, "small dark board that slides with the stem, seen in the slot", 0.8),
        copper_ring_from_middle=flat(8.1, "each side", 0.3),
        brass_dot_from_middle=flat(10.45, "each side", 0.3),
        copper_ring_dia=flat(1.7, "ring round a small hole", 0.2),
        brass_dot_w=flat(1.1, "", 0.2),
    ),
    look=dict(type="stem"),
    material="steel stem, dark circuit board",
    colour="#8b8b8d",
    finish="bare metal",
    detail=[
        "Shows in the 3 mm gap between the cap and the faceplate.",
        "In the slot, left and right of the cap: a small copper ring and a brass dot on a dark board. They move with the cap (compared on two pictures).",
    ],
    refs=[
        ("INNO", "stem size"),
        ("SIGF2", "gap under the cap"),
        ("FLAT", "board, rings and dots in the slot"),
        ("SIGTOP", "the same with the cap at the right"),
        ("MSXF", "stem in the slot"),
    ],
    build=["Flat strip through the slot into the cap, small board across it just below the faceplate."],
)
P.part(
    "crossfader_unit",
    "Crossfader (Innofader) under the faceplate",
    "fader_slot",
    dict(w=pub(77.5, "INNO", "length"), d=pub(13.0, "INNO", "thickness"), h=pub(45.0, "INNO", "without the stem")),
    dims=dict(mounting_screw_pitch=pub(65.0, "INNO", "M3"), visible_strip="dark grey floor with fine lines along the travel"),
    look=dict(type="fader_body"),
    material="black plastic and circuit board",
    colour="#1e1c1d",
    finish="satin",
    detail=["Hidden apart from the strip that shows through the slot."],
    standard="crossfader_innofader",
    refs=[("INNO", "sizes"), ("FLAT", "the strip in the slot"), ("BONEUA", "says Innofader")],
    build=["Dark box under the slot."],
)

# ---- front socket ----------------------------------------------------------------------------------------------------------
P.part(
    "phones_jack",
    "Phones socket, 6.35 mm, with hex nut",
    "socket",
    dict(
        dia=photo(14.5, "SIGF2+HERO", "nut, across the corners", 0.3),
        protrude=photo(7.6, "HERO", "mouth of the socket in front of the wall; 6.46 on the signature edition", 0.2),
    ),
    dims=dict(
        nut_across_flats=photo(12.6, "SIGF2", "nut", 0.2),
        nut_h=photo(2.4, "SIGF2+HERO", "nut", 0.2),
        nut_front_from_wall=photo(3.0, "HERO", "front face of the nut", 0.2),
        washer_dia=photo(14.2, "HERO", "round washer or flange between nut and wall", 0.4),
        washer_h=photo(0.6, "HERO", "thin", 0.2),
        nut_turned_deg=photo(
            -18,
            "HERO",
            "seen from the front, from the position with corners at 3 and 9 o'clock; it is what the last turn of the spanner left, -10 on the signature edition",
            3,
        ),
        barrel_dia=photo(9.0, "SIGF2", "threaded barrel", 0.3),
        mouth_rim_dia=photo(8.2, "HERO+SIGF2", "smooth end ring", 0.3),
        bore_dia=photo(6.7, "HERO+SIGF2", "plug hole", 0.2),
        nut_published_across_flats=tp(12.7, "JACKNUT"),
    ),
    profile=dict(
        kind="revolve",
        what="outline through two corners of the nut, axis = plug axis, heights count outward from the front wall",
        rz=[
            [7.1, 0],
            [7.1, 0.6],
            [7.25, 0.6],
            [7.25, 2.5],
            [6.4, 3.0],
            [4.5, 3.0],
            [4.5, 6.4],
            [4.1, 6.55],
            [4.1, 7.45],
            [3.95, 7.6],
            [3.35, 7.6],
            [3.35, 0.5],
            [0, 0.5],
        ],
        base="front wall",
        c="photo",
        src="HERO+SIGF2",
        tol=0.25,
    ),
    look=dict(type="socket", style="jack_6_35_hex"),
    material="nickel plated brass",
    colour="#b9b5ad",
    finish="bright nickel, slightly warm",
    detail=[
        "Hex nut, 2.4 mm thick, front corners chamfered, on a thin round washer; the fine 3/8-32 thread shows on the barrel for 3 mm, then a smooth ring.",
        "How far it stands out differs from unit to unit: 7.6 mm on the black unit, 6.5 on the signature edition.",
        "Later units and the signature edition have a 3.5 mm socket above it (piece phones_jack_35).",
    ],
    standard="jack_6_35_enclosed_switchcraft_hidjax",
    refs=[
        ("HERO", "on the black unit"),
        ("SIGF2", "socket close"),
        ("BO26F", "both sockets of a 2026 unit close"),
        ("THOFF", "from above, it stands out at the front"),
        ("HIDJAX", "data sheet of the type"),
        ("JACKNUT", "the nut"),
        ("GXF", "what it is for"),
    ],
    build=[
        "Washer 14.2 mm, 0.6 thick.",
        "Hexagon 12.6 mm across flats, 2.4 thick, front corners chamfered.",
        "Barrel with fine thread (pitch 0.8 mm), end ring, dark bore.",
    ],
)

P.part(
    "phones_jack_35",
    "Second phones socket, 3.5 mm (later units and signature edition)",
    "socket",
    dict(
        dia=photo(6.4, "BO26F+SIGF2", "bright ring", 0.2),
        protrude=photo(0.9, "SIGF2", "ring in front of the wall, from its shift against the wall", 0.3),
    ),
    dims=dict(bore_dia=photo(3.5, "BO26F", "plug hole", 0.2)),
    profile=dict(
        kind="revolve",
        what="heights count outward from the front wall",
        rz=[[3.2, 0], [3.2, 0.7], [3.0, 0.9], [1.95, 0.9], [1.75, 0.7], [1.75, 0], [0, 0]],
        base="front wall",
        c="photo",
        src="BO26F+SIGF2",
        tol=0.3,
    ),
    look=dict(type="socket", style="jack_3_5"),
    material="nickel plated brass",
    colour="#b9b5ad",
    finish="bright nickel, flat ring",
    detail=[
        "Not on the measured unit (maker pictures of 2024). Black units have it since 2025 at the latest (photo of a tester), the signature edition has it too.",
        "A plain round ring, no nut; it is held from behind.",
    ],
    refs=[
        ("BO26F", "close, from the front"),
        ("SIGF2", "from low down: how far it stands out"),
        ("MAGREAL", "on a black unit of 2025"),
        ("BONEUA", "names both sockets"),
    ],
    build=["Ring 6.4 / 3.5 mm, 0.9 mm out, dark bore."],
)

# ---- rear pieces -----------------------------------------------------------------------------------------------------------
P.part(
    "xlr_male",
    "XLR male socket (Master Out)",
    "socket",
    dict(dia=rd(22.0, "round black collar", 0.15), protrude=drw(1.17, "LEFX", "collar in front of the panel", 0.5)),
    dims=dict(
        collar_inner_dia=rd(18.0, "step inside the collar", 0.3),
        bore_dia=photo(16.8, "SIGREAR", "dark cavity", 0.4),
        pin_count=rd(3, "drawn", 0),
        pin_dia=rd(2.35, "gold pins", 0.1),
        pin_circle_r=rd(4.05, "pins at the top, the bottom and the right, seen from behind", 0.1),
        key_notch_w=photo(4.4, "SIGREAR", "window in the left wall of the cavity, height", 0.4),
        key_notch_d=photo(2.6, "SIGREAR", "window in the left wall of the cavity, as seen", 0.6),
        cavity_depth=photo(13.8, "SIGREAR", "from the shift of the floor against the collar", 2),
        pin_tip_behind_panel=photo(1.6, "SIGREAR", "from the shift of the pins", 1),
        screw_dx=rd(9.9, "screw to centre, both ways", 0.1),
    ),
    profile=dict(
        kind="revolve",
        what="collar and cavity, heights count outward from the panel",
        rz=[[11.0, 0], [11.0, 0.95], [10.8, 1.17], [9.1, 1.17], [9.0, 0.6], [8.6, 0.4], [8.5, 0.0], [0, 0.0]],
        base="rear panel",
        c="drw",
        src="LEFX+REARD",
        tol=0.5,
    ),
    look=dict(type="socket", style="xlr_male"),
    material="black plastic housing, gold plated pins",
    colour="#2b2b2d",
    finish="satin black; pins gold #c8a25c",
    detail=[
        "Turned 90 degrees: the key notch points left (seen from behind), pins at the top, the bottom and the right.",
        "A second small notch sits at the upper left of the cavity.",
        "Screwed on with two small Pozidriv pan heads (xlr_screw), upper right and lower left.",
    ],
    standard="xlr_male_pcb_neutrik_a",
    refs=[
        ("REARD", "collar, pins, screws"),
        ("SIGREAR", "socket close"),
        ("REAR", "on the black unit"),
        ("XLRD", "data sheet of the type"),
        ("E4R", "same socket on the elara.4 mk2"),
    ],
    build=[
        "Collar ring, dark round cavity 13 mm deep, floor with moulded marks.",
        "Three gold pins 2.35 mm with round tips, ending 2.8 mm behind the front of the collar.",
        "Notch at the left.",
    ],
    unknown=["exact pin tip depth"],
)
P.part(
    "rca",
    "RCA (phono) socket, gold",
    "socket",
    dict(dia=rd(8.3, "gold shell", 0.1), protrude=photo(6.55, "REAR+SIGREAR", "shell in front of the panel; 7.04 is drawn", 0.4)),
    dims=dict(
        recess_dia=rd(10.2, "hole in the panel", 0.2),
        collar_dia=photo(9.95, "SIGREAR", "black collar of the socket body in that hole", 0.15),
        insulator_dia=rd(6.0, "black insulator", 0.1),
        bore_dia=rd(3.3, "contact hole", 0.1),
        shell_edge_r=est(0.8, "rounded front edge of the shell", 0.3),
        collar_h=est(0.4, "the collar stands slightly proud", 0.3),
    ),
    profile=dict(
        kind="revolve",
        what="gold shell, heights count outward from the panel",
        rz=[[4.15, 0], [4.15, 5.75], [3.95, 6.25], [3.5, 6.55], [3.15, 6.45], [3.0, 5.9], [1.65, 5.9], [1.65, 5.5], [0, 5.5]],
        base="rear panel",
        c="drw",
        src="REARD+REAR",
        tol=0.4,
    ),
    look=dict(type="socket", style="rca_gold_black"),
    material="gold plated shell, black plastic insulator and collar",
    colour="#c8a25c shell, #232324 insulator",
    finish="polished gold (light #edc988, dark #54442c)",
    detail=[
        "All ten are the same: gold shell with a black middle, no colour coding for left and right.",
        "A black collar 10.2 mm wide shows round the foot of the shell.",
    ],
    standard="rca_jack_pcb_single_kycon_klpx",
    refs=[
        ("REARD", "circles of all ten"),
        ("REAR", "on the black unit"),
        ("SIGREAR", "close"),
        ("RCAJ", "data sheet of the type"),
        ("E4R", "same sockets on the elara.4 mk2"),
    ],
    build=["Revolve the shell, add the black insulator with the contact hole, black collar ring round the foot."],
)
P.part(
    "jack_rear",
    "6.35 mm jack socket, black collar, gold bush",
    "socket",
    dict(
        dia=rd(10.39, "black collar", 0.1),
        protrude=photo(2.0, "REAR+SIGREAR", "collar in front of the panel; 2.55 is drawn", 0.4),
    ),
    dims=dict(
        recess_dia=rd(10.6, "round hole in the panel", 0.15),
        bush_dia=rd(9.01, "gold bush inside the collar", 0.1),
        mouth_step_dia=rd(7.91, "step in the gold bush", 0.15),
        bore_dia=rd(6.43, "plug hole", 0.1),
    ),
    profile=dict(
        kind="revolve",
        what="collar and bush, heights count outward from the panel",
        rz=[[5.2, 0], [5.2, 1.75], [5.0, 2.0], [4.55, 2.0], [4.5, 1.9], [3.95, 1.75], [3.22, 1.2], [3.2, 0.1], [0, 0.1]],
        base="rear panel",
        c="drw",
        src="REARD+REAR",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_6_35 gold"),
    material="black plastic collar, gold plated bush",
    colour="#2c2c2e collar, #b89452 bush",
    finish="satin black collar, polished gold bush",
    detail=[
        "No nut: a black collar with a gold bush inside; gold contact springs show in the hole.",
        "The two Aux Return sockets are drawn 1 mm further out than the others.",
    ],
    refs=[
        ("REARD", "circles of all six"),
        ("SIGREAR", "close: gold bush and springs"),
        ("REAR", "on the black unit"),
        ("E4R", "same sockets on the elara.4 mk2"),
    ],
    build=[
        "Black ring 10.4 / 9.0 mm with a rounded edge.",
        "Gold bush with two steps down to 6.43 mm, dark inside, a gold spring on one side.",
    ],
    unknown=["maker and part number"],
)
P.part(
    "power_switch",
    "Power rocker switch",
    "switch",
    dict(
        w=rd(15.0, "frame", 0.15),
        d=rd(21.1, "frame, height on the wall", 0.15),
        hgt=rd(21.1, "frame, height on the wall", 0.15),
        protrude=drw(4.41, "LEFX", "raised end of the rocker", 0.4),
    ),
    dims=dict(
        frame_h=drw(0.88, "LEFX", "frame in front of the panel", 0.3),
        frame_bevel=photo(0.5, "SIGREAR", "sloped edge of the frame", 0.2),
        rocker_w=rd(9.8, "in the middle", 0.15),
        rocker_w_ends=rd(7.9, "at both ends: the sides are slightly bowed", 0.3),
        rocker_l=rd(15.36, "height on the wall", 0.2),
        crease_from_centre=photo(4.3, "SIGREAR", "bend line above the O mark", 0.5),
        mark_o_from_centre=photo(1.8, "SIGREAR", "white ring, 3.1 x 2.7 mm outside, above the centre", 0.4),
        mark_bar_from_centre=photo(-5.8, "SIGREAR", "white bar 3.1 x 0.6 mm, below the centre", 0.5),
        mark_line_w=photo(0.5, "SIGREAR", "white marks", 0.15),
    ),
    profile=dict(
        kind="outlines",
        what="wide = seen from above (x from the middle), narrow = seen from the side (up from the middle); heights count outward from the panel; O pressed (off)",
        wide=[
            [-7.5, 0],
            [7.5, 0],
            [7.5, 0.6],
            [7.2, 0.88],
            [4.9, 0.88],
            [4.9, 4.41],
            [-4.9, 4.41],
            [-4.9, 0.88],
            [-7.2, 0.88],
            [-7.5, 0.6],
        ],
        narrow=[
            [-10.55, 0],
            [10.55, 0],
            [10.55, 0.6],
            [10.25, 0.88],
            [7.7, 0.88],
            [4.3, 1.5],
            [-7.2, 4.41],
            [-7.66, 4.1],
            [-7.66, 0.88],
            [-10.25, 0.88],
            [-10.55, 0.6],
        ],
        c="drw",
        src="REARD+LEFX",
        tol=0.4,
    ),
    look=dict(type="switch", style="power_rocker", position=0, positions=["O", "-"]),
    material="black nylon",
    colour="#19191b",
    finish="satin, fine grain; white O and bar",
    detail=[
        "The pictures show it off: the O end is pressed in, the bar end stands out 4.4 mm.",
        "Printed Power above, On below.",
    ],
    motion=dict(kind="rocker", axis="x", positions=["O", "-"], angle_deg=est(14, "from the drawn stand-out", 4)),
    standard="rocker_13x19",
    refs=[
        ("REARD", "frame and rocker"),
        ("SIGREAR", "close"),
        ("REAR", "on the black unit"),
        ("ROCKER", "data sheet of the type"),
        ("GREAR", "rear panel text"),
    ],
    build=[
        "Frame 15 x 21.1 mm with sloped edges.",
        "Rocker with bowed sides, bent along the crease, raised at the bar end.",
        "White ring and bar.",
    ],
)
P.part(
    "dc_socket",
    "DC power inlet",
    "socket",
    dict(
        w=photo(11.1, "REAR+SIGREAR", "square face; 11.4 is drawn", 0.15),
        d=photo(9.05, "REAR+SIGREAR", "face, height on the wall; 9.35 is drawn", 0.15),
        hgt=photo(9.05, "REAR+SIGREAR", "face, height on the wall; 9.35 is drawn", 0.15),
        protrude=est(0.0, "face about level with the panel", 0.4),
    ),
    dims=dict(
        recess_w=photo(
            11.8,
            "REAR+SIGREAR",
            "hole in the panel; its middle lies 0.2 mm beside the middle of the face, so the dark gap is wider on one side",
            0.2,
        ),
        recess_h=photo(9.7, "REAR+SIGREAR", "hole in the panel", 0.2),
        bore_dia=photo(5.7, "SIGREAR+REAR", "round opening; the drawn circle of 6.5 lies between it and the notches", 0.2),
        lock_notch_outer_dia=photo(6.9, "SIGREAR", "two notches for a plug that locks by turning", 0.3),
        lock_notches_deg="275 to 333 and 98 to 153, clock angle seen from behind",
        bore_centre_from_middle_x=rd(1.05, "toward the left seen from behind", 0.15),
        bore_centre_from_middle_z=rd(0.0, "", 0.1),
        pin_dia=rd(2.5, "centre pin", 0.2),
        bore_depth=est(9.0, "usual 5.5 mm DC plug", 1.5),
    ),
    look=dict(type="socket", style="dc"),
    material="black plastic, metal pin",
    colour="#2a2a2c",
    finish="satin",
    detail=[
        "Plain square face in a square hole; the round opening has a notch at the upper left and one at the lower right, for a plug that locks by turning.",
        "Printed next to it: DC-18V 25W MAX; above it the polarity sign (plus in the middle).",
    ],
    standard="dc_jack_pcb_5_5x2_5",
    refs=[("REARD", "face and opening"), ("SIGREAR", "close"), ("REAR", "on the black unit"), ("DCJ", "data sheet of the type")],
    build=["Square block level with the panel, round bore 5.7 mm, 9 mm deep, two lock notches, pin 2.4 mm."],
    unknown=["2.1 or 2.5 mm plug"],
)
P.part(
    "ground_post",
    "Earth post, knurled",
    "terminal",
    dict(dia=rd(12.06, "knurled head", 0.1), protrude=drw(7.55, "LEFX", "outer face of the head", 0.4)),
    dims=dict(
        head_h=drw(2.65, "LEFX", "head", 0.2),
        neck_dia=drw(6.0, "LEFX", "neck", 0.2),
        neck_h=drw(4.9, "LEFX", "panel to head", 0.4),
        knurl_pitch=photo(0.55, "SIGREAR", "fine straight knurl", 0.15),
        edge_bevel=photo(0.4, "SIGREAR", "front edge", 0.15),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.0, 0], [3.0, 4.9], [5.83, 4.9], [6.03, 5.1], [6.03, 7.2], [5.68, 7.55], [0, 7.55]],
        base="rear panel",
        c="drw",
        src="LEFX+REARD",
        tol=0.3,
    ),
    look=dict(type="terminal", style="ground"),
    material="nickel plated brass or steel",
    colour="#c4c2bf",
    finish="turned face with fine circles, straight knurl",
    detail=["Flat thumb screw; the cable fork goes behind the head."],
    motion=dict(kind="unscrew", axis="y"),
    standard="ground_terminal_knurled_din464_m4 (here M3 size)",
    refs=[
        ("REARD", "circle"),
        ("LEFX", "side"),
        ("SIGREAR", "close: turned face and knurl"),
        ("REAR", "on the black unit"),
        ("GNDSCREW", "sizes of the type"),
    ],
    build=["Revolve the profile, straight knurl round the head."],
)
P.part(
    "key_insert",
    "Insert On key",
    "button",
    dict(dia=rd(5.05, "black cap", 0.1), protrude=drw(4.33, "LEFX", "out", 0.4)),
    dims=dict(recess_dia=rd(6.0, "hole in the panel", 0.15), dish_depth=est(0.2, "shading of the top", 0.1)),
    profile=dict(
        kind="revolve",
        rz=[[2.52, 0], [2.52, 4.1], [2.35, 4.33], [2.05, 4.3], [1.9, 4.13], [0, 4.13]],
        base="rear panel",
        c="drw",
        src="LEFX+REARD",
        tol=0.4,
    ),
    look=dict(type="button", style="unlit", shape="round", cap_color="#29292b", hole_dia=6.0),
    material="black plastic",
    colour="#29292b",
    finish="satin black, not lit",
    detail=["Same cap as the Pre key on the top."],
    motion=dict(kind="press", axis="y", travel_mm=est(2.5, "latching switch", 1.0), latching=True),
    refs=[("REARD", "circle"), ("SIGREAR", "close"), ("REAR", "on the black unit"), ("GREAR", "what it does")],
    build=["Revolve the profile."],
    unknown=["height when pressed"],
)
# seen from the side [up from the middle, out of the wall]: two jaws with lips, the lead is pushed in between them
CLIP = [
    [-4.9, 0],
    [4.9, 0],
    [4.4, 7.3],
    [2.3, 9.85],
    [2.05, 10.07],
    [1.5, 10.07],
    [1.42, 9.6],
    [1.85, 9.1],
    [1.85, 6.0],
    [-2.35, 6.0],
    [-2.35, 9.1],
    [-1.92, 9.6],
    [-2.0, 10.07],
    [-2.55, 10.07],
    [-2.8, 9.85],
    [-3.95, 7.3],
    [-4.9, 0],
]
P.part(
    "cable_clip",
    "Cable clip (strain relief for the power lead)",
    "other",
    dict(
        w=photo(4.1, "REAR+SIGREAR", "width; 4.1 is drawn too", 0.2),
        d=photo(9.8, "REAR+SIGREAR", "height on the wall; 10.8 is drawn", 0.2),
        hgt=photo(9.8, "REAR+SIGREAR", "height on the wall; 10.8 is drawn", 0.2),
        protrude=drw(10.07, "LEFX", "lips of the jaws", 0.4),
    ),
    dims=dict(
        jaw_outer_end_h=drw(7.29, "LEFX", "line in the outline seen from above, taken as the outer end of the sloping jaw", 0.6),
        gap_between_lips=photo(3.4, "REAR+SIGREAR", "the lead goes in here", 0.2),
        lip_w=photo(0.55, "REAR+SIGREAR", "bright rounded edge of each jaw", 0.15),
        gap_middle_below_clip_middle=photo(0.25, "REAR+SIGREAR", "the upper jaw is a little longer than the lower one", 0.15),
        floor_h=photo(6.0, "REAR+SIGREAR", "the floor between the jaws lies 3 to 5 mm behind the lips", 1.5),
        lean_deg=photo(
            2.9,
            "REAR",
            "clockwise seen from behind; mounted by hand: 3.7 the other way on the signature edition, 90 degrees turned on the four.valve",
            1.0,
        ),
    ),
    profile=dict(
        kind="outlines",
        what="wide = seen from above, narrow = seen from the side (up from the middle); heights count outward from the panel",
        wide=[[-2.05, 0], [2.05, 0], [2.05, 10.07], [-2.05, 10.07]],
        narrow=CLIP,
        c="photo",
        src="REAR+SIGREAR+LEFX",
        tol=0.6,
    ),
    look=dict(type="cord_hook", style="cord_hook"),
    material="milky nylon",
    colour="#e4e6e8",
    finish="translucent white, satin",
    detail=[
        "Two jaws with rounded lips stand on a common foot; the lead is pushed in between them and held by friction.",
        "The outer side of each jaw leans inward (about 1 mm over its height), then its front slopes up to the lip.",
        "A fine ridge runs across the floor between the jaws.",
    ],
    refs=[
        ("REAR", "on the black unit"),
        ("SIGREAR", "close"),
        ("REARD", "drawn outline"),
        ("E4R", "rear of the elara.4 mk2, clip leaning"),
    ],
    build=["Extrude the side outline 4.1 mm wide, round the edges 0.2 mm."],
    unknown=["inside of the channel", "how it is fixed (rivet or screw behind it)"],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(
        w=rd(27.4, "white label", 0.2),
        d=rd(6.57, "height on the wall", 0.2),
        hgt=rd(6.57, "height on the wall", 0.2),
        protrude=est(0.05, "sticker", 0.05),
    ),
    look=dict(type="label", color="#eceef0"),
    material="printed sticker",
    colour="#eceef0",
    finish="satin white",
    detail=["Carries a bar code or number; leave it blank or use an invented number."],
    refs=[("REARD", "place"), ("SIGREAR", "on the signature edition"), ("REAR", "on the black unit")],
    build=["Thin white rectangle."],
)


# ---- exact shapes ------------------------------------------------------------------------------------------------------------
# Every piece as a body, in the words of the kit's SHAPES.md (profile.solids). Sizes are the ones of the pieces above; the rz outlines stay for
# reading. On the walls: x = to the right as the viewer in front of that wall sees it, y = down, z = out of the wall.
def shape(id, *solids, **more):
    q = P.parts[id]
    q["profile"] = dict(q["profile"] or dict(kind="solids", c="photo", src="FLAT", tol=0.3), solids=list(solids), **more)


polar = lambda r, a: [
    round(r * math.sin(math.radians(a)), 3),
    round(-r * math.cos(math.radians(a)), 3),
]  # clock angle, 0 = rear edge (on a wall: up)
circle = lambda r, x=0.0, y=0.0, n=32: [
    [round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]
hexagon = lambda flats: [
    [
        round(flats / math.sqrt(3) * math.cos(math.radians(60 * i)), 3),
        round(flats / math.sqrt(3) * math.sin(math.radians(60 * i)), 3),
    ]
    for i in range(6)
]
torx = [
    [
        round((1.2 + 0.2 * math.cos(math.radians(45 * i))) * math.cos(math.radians(7.5 * i)), 3),
        round((1.2 + 0.2 * math.cos(math.radians(45 * i))) * math.sin(math.radians(7.5 * i)), 3),
    ]
    for i in range(48)
]  # T10: 2.8 over the points, about 2.0 in the valleys
ring_of = lambda r0, r1, z0, z1: [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]


def sunk(pts, by):
    """the same outline, moved inward by that much (used for the inlaid lines)"""
    out = []
    for i, p in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        u = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
        out.append([round(p[0] - by * (b[1] - a[1]) / u, 3), round(p[1] + by * (b[0] - a[0]) / u, 3)])
    return out


# knobs: turned body, seven scoops cut with a leaning cylinder, white line down the middle of one crest (it points to the rear at 0 degrees)
def knob_shape(id, base_z, top_z):
    q = P.parts[id]
    d = {k: float(v) for k, v in q["dims"].items() if isinstance(v, (int, float, Num))}
    rz, h, R = q["profile"]["rz"], float(q["size"]["h"]), d["scoop_cutter_r"]
    lean = (d["scoop_axis_from_centre_top"] - d["scoop_axis_from_centre_base"]) / (top_z - base_z)
    foot = d["scoop_axis_from_centre_base"] + (d["scoop_ends_at_z"] - base_z) * lean
    scoops = []
    for i in range(7):
        u, v = polar(1.0, 360 / 7 * (i + 0.5))
        scoops.append(
            dict(
                cyl=[2 * R, round(h + 3 - d["scoop_ends_at_z"], 2)],
                at=[round(foot * u, 3), round(foot * v, 3), d["scoop_ends_at_z"]],
                axis=[round(lean * u, 4), round(lean * v, 4), 1.0],
                cut=True,
            )
        )
    wide = max(range(len(rz)), key=lambda i: rz[i][0])
    crest = rz[wide:-2]  # from the edge of the skirt to the rim of the disc, without the seat of the disc
    line_ = sunk(crest, -0.02) + sunk(crest, 0.4)[::-1]
    shape(id, dict(rz=[[0, rz[0][1]]] + rz), *scoops, dict(pts=line_, d=d["pointer_w"], turn=-90, colour="#e9e9ea"))
    q["dims"].update(
        scoop_axis_base_z=fit(base_z, "height of scoop_axis_from_centre_base", 0.3),
        scoop_axis_top_z=fit(top_z, "height of scoop_axis_from_centre_top", 0.3),
    )


knob_shape("knob_small", 5.85, 14.24)
knob_shape("knob_medium", 5.25, 16.17)
knob_shape("knob_large", 5.4, 17.96)
shape("pot_nut", dict(xy=hexagon(12.0), h=2.0), dict(rz=ring_of(3.0, 4.4, 0.0, 4.5)))

# foot: rubber body with its recess, screw head in the middle
shape(
    "foot",
    dict(rz=P.parts["foot"]["profile"]["rz"]),
    dict(rz=[[0, 4.0], [1.8, 4.15], [3.0, 4.5], [3.7, 5.0], [3.85, 5.5], [0, 5.5]], colour="#050506"),
)

# screws
shape(
    "plate_screw",
    dict(rz=[[0, 0], [1.5, 0], [2.62, 1.45], [2.65, 1.65], [0, 1.65]]),
    dict(xy=torx, h=2, at=[0, 0, 0.82], cut=True),
)
cross_ = [
    p
    for k in range(4)
    for p in [
        (round(u * c - v * s_, 3), round(u * s_ + v * c, 3))
        for c, s_ in [((1, 0), (0, 1), (-1, 0), (0, -1))[k]]
        for u, v in ((1.4, -0.32), (1.4, 0.32), (0.83, 0.41), (0.67, 0.67), (0.41, 0.83))
    ]
]
tick_ = lambda a: [
    [round(r * math.cos(a) - t * math.sin(a), 3), round(r * math.sin(a) + t * math.cos(a), 3)]
    for r, t in ((1.1, -0.05), (1.7, -0.05), (1.7, 0.05), (1.1, 0.05))
]
shape(
    "xlr_screw",
    dict(
        rz=[
            [0, 0],
            [2.3, 0],
            [2.375, 0.12],
            [2.375, 0.65],
            [2.28, 1.0],
            [2.05, 1.33],
            [1.7, 1.6],
            [1.4, 1.74],
            [0.8, 1.86],
            [0, 1.9],
        ]
    ),
    dict(xy=[list(p) for p in cross_], h=2, at=[0, 0, 0.7], cut=True),
    *[dict(xy=tick_(math.radians(45 + 90 * k)), h=1, at=[0, 0, 1.58], cut=True) for k in range(4)],
)
shape(
    "panel_screw",
    dict(rz=[[0, 0], [2.8, 0], [2.8, 1.26], [2.45, 1.62], [1.9, 1.9], [1.4, 2.05], [0, 2.09]]),
    dict(xy=torx, h=2, at=[0, 0, 0.95], cut=True),
)

# case: base with the lower folds, front wall, its lower and upper fold; every part stands beside the next one, nothing overlaps
arc = lambda cu, cv, r, a0, a1, n=6: arc_pts(cu, cv, r, a0, a1, n)
strip = lambda outer, inner: outer + inner[::-1]  # a folded strip: outer line there, inner line back
low = [
    [x - Wf / 2, z]
    for x, z in arc(2.4, Zf + 2.4, 2.4, 180, 270)
    + arc(Wf - 2.4, Zf + 2.4, 2.4, -90, 0)
    + arc(Wf - 2.4, Zf + 2.4, T, 0, -90)
    + arc(2.4, Zf + 2.4, T, 270, 180)
]
fy = lambda pts: [[round(y - Df / 2, 3), round(z, 3)] for y, z in pts]  # y from the middle of the case
low_front = fy(strip(arc(Df - 2.4, Zf + 2.4, 2.4, -90, 0), arc(Df - 2.4, Zf + 2.4, T, -90, 0)))
up_front = fy(strip(arc(Df - 2.4, ZW - 2.4, 2.4, 0, 90) + [[270.5, ZW]], arc(Df - 2.4, ZW - 2.4, T, 0, 90) + [[270.5, ZW - T]]))
shape(
    "case",
    dict(pts=[[round(x, 3), round(z, 3)] for x, z in low], d=YE, at=[0, round(YE / 2 - Df / 2, 2), 0]),
    dict(pts=[[round(x - Wf / 2, 3), z] for x, z in front_sheet], d=T, at=[0, round(Df / 2 - T / 2, 2), 0]),
    dict(cyl=[9.6, 6], at=[round(192.95 - Wf / 2, 2), Df / 2 - 3, 39.3], axis=[0, 1, 0], cut=True),
    dict(pts=low_front, d=Wf - 4.7, turn=90),
    dict(pts=up_front, d=207.9, at=[0.15, 0, 0], turn=90),
)
P.parts["case"]["profile"]["base"] = "the desk"

# side wall as one looks at the left wall: x toward the player from the middle of the wall (y 139.8), y down from 47.05 above the desk, outer face at height 0
WY, WZ = YE / 2, 47.05
wy, wz = lambda y: round(y - WY, 3), lambda z: round(WZ - z, 3)
wall = [
    [wy(y), wz(z)]
    for y, z in (
        (0, 10.4),
        (YE, 10.4),
        (YE, 81.3),
        (SLOT_Y + 0.5, 81.3),
        (SLOT_Y + 0.5, 81.05),
        (SLOT_Y - 0.5, 81.05),
        (SLOT_Y - 0.5, ZW),
        (0, ZW),
    )
]
SIDE_SCREWS = [(6.2, 68.7), (6.2, 22.8)]
vents_ = [circle(1.5, wy(y0 + (y1 - y0) * k / (n - 1)), wz(Hf + z), 20) for z, n, y0, y1 in SIDE_ROWS for k in range(n)]
fold = [
    [round(WZ - z, 3), round(-x, 3)]
    for x, z in strip(arc(2.4, ZW - 2.4, 2.4, 180, 90) + [[10.5, ZW]], arc(2.4, ZW - 2.4, T, 180, 90) + [[10.5, ZW - T]])
]
shape(
    "case_side",
    dict(xy=wall, holes=vents_ + [circle(2.8, wy(y), wz(z)) for y, z in SIDE_SCREWS], h=T, at=[0, 0, -T]),
    dict(pts=fold, d=round(YE - SLOT_Y - 0.5, 2), at=[wy((SLOT_Y + 0.5 + YE) / 2), 0, 0], turn=90),
    base="outer face of the wall",
)

# rear panel with its holes: x and y from the middle of the panel
hole_at = lambda x, y, r: circle(r, round(x - 115.0, 2), round(y - 39.0, 2))
rear_holes = [hole_at(x, y, 11.2) for x, y in ((30.96, 29.48), (30.96, 59.48))] + [
    hole_at(x, y, 5.3)
    for x, y in ((85.9, 21.98), (85.9, 36.98), (145.9, 49.99), (145.9, 64.98), (205.89, 49.99), (205.89, 64.98))
]
rear_holes += [
    hole_at(x, y, 5.1)
    for x, y in [(71.95, 62.68), (85.95, 62.68)]
    + [(x0 + dx, y) for x0 in (131.94, 191.94) for dx in (0, 14.0) for y in (21.99, 35.98)]
] + [hole_at(87.4, 47.48, 3.0)]
square = lambda x, y, w, h: [
    [round(x + a * w / 2 - 115.0, 2), round(y + b * h / 2 - 39.0, 2)] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))
]
rear_holes += [square(112.75, 26.0, 13.2, 19.3), square(113.75, 62.95, 11.8, 9.7)]
a, b = 225.6 / 2, 73.6 / 2
c_, e_ = 2.06, 1.75  # width of the corner cuts; outer radius of the folds
face_ = [
    [-a + c_, -b + e_],
    [a - c_, -b + e_],
    [a - c_, -b + 5.4],
    [a - e_, -b + 5.4],
    [a - e_, b - 5.4],
    [a - c_, b - 5.4],
    [a - c_, b - e_],
    [c_ - a, b - e_],
    [c_ - a, b - 5.4],
    [e_ - a, b - 5.4],
    [e_ - a, 5.4 - b],
    [c_ - a, 5.4 - b],
]
edge_ = lambda half: strip(
    [
        [round(half - e_ + e_ * math.sin(math.radians(15 * i)), 3), round(T - e_ + e_ * math.cos(math.radians(15 * i)), 3)]
        for i in range(7)
    ]
    + [[half, T - 11.0]],
    [
        [
            round(half - e_ + (e_ - T) * math.sin(math.radians(15 * i)), 3),
            round(T - e_ + (e_ - T) * math.cos(math.radians(15 * i)), 3),
        ]
        for i in range(7)
    ]
    + [[half - T, T - 11.0]],
)
back = lambda pts: [[-u, v] for u, v in pts[::-1]]
shape(
    "rear_panel",
    dict(xy=[[round(u, 3), round(v, 3)] for u, v in face_], holes=rear_holes, h=T),
    dict(pts=edge_(a), d=2 * b - 10.8),
    dict(pts=back(edge_(a)), d=2 * b - 10.8),
    dict(pts=edge_(b), d=2 * a - 2 * c_, turn=90),
    dict(pts=back(edge_(b)), d=2 * a - 2 * c_, turn=90),
)

# vents: perforated sheet, the middle of one hole is the middle of the piece
mesh_holes = [
    circle(1.025, round(2.765 * (i + (k % 2) / 2), 3), round(2.396 * k, 3), 20)
    for k in range(-7, 8)
    for i in range(-6, 6)
    if abs(2.765 * (i + (k % 2) / 2)) < 15.8
]
shape("vent_mesh", dict(xy=[[-17, -19], [17, -19], [17, 19], [-17, 19]], holes=mesh_holes, h=1.0))

# keys
shape("key_pre", dict(rz=[[0, -3], [2.35, -3]] + P.parts["key_pre"]["profile"]["rz"][1:]))
shape(
    "key_riaa",
    dict(rz=[[0, -1], [3.0, -1]] + P.parts["key_riaa"]["profile"]["rz"][1:], colour="#e8343f", glow=0.5, alpha=0.75),
    dict(cyl=[2.4, 4.6], at=[0, 0, 0], colour="#ffd9cf", glow=1.0),
)
shape("key_split", dict(rz=[[0, -1], [3.0, -1]] + P.parts["key_split"]["profile"]["rz"][1:]))
shape(
    "cue_key",
    dict(rz=[[5.95, 0], [8.95, 0], [8.95, 0.35], [7.0, 1.6], [5.95, 1.6], [5.95, 0]], colour="#2a2a2c", metal=True),
    dict(rz=[[0, 0], [4.65, 0], [4.65, 1.6], [4.6, 2.65], [4.5, 2.75], [0, 2.75]], colour="#2a2a2b", metal=True),
)
shape("cue_ring", dict(rz=ring_of(4.65, 5.95, 0.0, 0.5), colour="#ff5a3c", glow=1.0))

# toggle: bush level with the plate, notch at the right, dark inside, lever with a round tip (middle position)
shape(
    "toggle",
    dict(rz=ring_of(1.95, 3.05, -2.0, 0.05)),
    dict(box=[0.8, 0.75, 4], at=[2.9, 0, -2.0], cut=True),
    dict(cyl=[3.9, 0.3], at=[0, 0, -2.0], colour="#0a0a0b"),
    dict(rz=[[0, -1.7], [1.3, -1.7], [1.3, 5.8], [1.2, 6.3], [0.92, 6.72], [0.5, 7.0], [0, 7.1]]),
)

# meters: x right, y toward the player from the middle of the window
seg = math.degrees(math.acos(2.93 / 17.0))
shape(
    "vu_window",
    dict(rz=[[17.0, 0], [18.1, 0], [18.1, 7.15], [17.98, 7.43], [17.7, 7.55], [17.0, 7.55], [17.0, 0]], alpha=0.45),
    dict(cyl=[34.0, 1.2], at=[0, 0, 6.35], alpha=0.06),
)
shape("vu_dial", dict(xy=[[-19, -17.0], [19, -17.0], [19, 17.0], [-19, 17.0]], h=0.3, colour="#e5e585", glow=0.45))
shape(
    "vu_mask",
    dict(
        xy=[[u, round(v - 2.93 - 14.07 / 2, 3)] for u, v in (polar(17.0, 180 - seg + 2 * seg * i / 24) for i in range(25))], h=2.5
    ),
)

# crossfader cap: both outlines together, edges rounded, line let in over the top and both ends
shape(
    "crossfader_cap",
    dict(
        pts=[[-5.45, 3], [5.45, 3], [3.22, 16.95], [-3.22, 16.95]],
        d=30,
        within=dict(pts=[[-10.05, 3], [10.05, 3], [9.64, 16.95], [-9.64, 16.95]], d=20, turn=90),
        round=0.5,
    ),
    dict(
        pts=[
            [-10.07, 3.0],
            [-9.68, 16.4],
            [-9.2, 16.97],
            [9.2, 16.97],
            [9.68, 16.4],
            [10.07, 3.0],
            [9.7, 3.0],
            [9.3, 16.2],
            [9.05, 16.55],
            [-9.05, 16.55],
            [-9.3, 16.2],
            [-9.7, 3.0],
        ],
        d=1.2,
        turn=90,
        colour="#9e2f31",
    ),
)
shape(
    "crossfader_stem",
    dict(box=[8.0, 1.2, 8.0]),
    dict(box=[22.4, 2.7, 0.8], at=[0, 0, 0.0], colour="#19191a"),
    *[dict(rz=ring_of(0.5, 0.85, 0.0, 0.1), at=[x, -0.2, 0.8], colour="#c98a66", metal=True) for x in (-8.1, 8.1)],
    *[dict(cyl=[1.1, 0.1], at=[x, 0.35, 0.8], colour="#d8b95c", metal=True) for x in (-10.45, 10.45)],
)

# front socket: washer, hexagon as the spanner left it, thread, smooth end ring, dark bore
thread = [[4.5 - 0.3 * (i % 2), round(3.0 + 0.4 * i, 2)] for i in range(9)]
shape(
    "phones_jack",
    dict(rz=ring_of(4.45, 7.1, 0.0, 0.6)),
    dict(
        xy=hexagon(12.6),
        h=2.4,
        at=[0, 0, 0.6],
        turn=-18,
        within=dict(rz=[[0, 0.6], [7.3, 0.6], [7.3, 2.45], [6.35, 3.0], [0, 3.0]]),
    ),
    dict(cyl=[8.9, 10], at=[0, 0, -6.4], cut=True),
    dict(rz=[[3.35, -6.4], [4.5, -6.4]] + thread + [[4.1, 6.55], [4.1, 7.45], [3.95, 7.6], [3.35, 7.6], [3.35, -6.4]]),
    dict(cyl=[6.7, 0.3], at=[0, 0, -6.4], colour="#050505"),
)

# rear sockets
pin = [[0, 0], [1.175, 0], [1.175, 11.3], [0.95, 11.9], [0.5, 12.2], [0, 12.25]]
shape(
    "xlr_male",
    dict(
        rz=[
            [8.4, -13.8],
            [11.0, -13.8],
            [11.0, 0.95],
            [10.8, 1.17],
            [9.1, 1.17],
            [9.0, 0.6],
            [8.6, 0.4],
            [8.4, 0.0],
            [8.4, -13.8],
        ]
    ),
    dict(box=[2.6, 4.4, 10.5], at=[-8.9, 0, -13.4], cut=True),
    dict(cyl=[1.9, 12.0], at=[-5.8, -6.0, -12.0], cut=True),
    dict(cyl=[16.9, 0.5], at=[0, 0, -13.8], colour="#1c1c1e"),
    *[dict(rz=pin, at=[x, y, -13.8], colour="#c8a25c", metal=True) for x, y in ((0, -4.05), (0, 4.05), (4.05, 0))],
)
shape(
    "rca",
    dict(rz=[[3.0, -2.0], [5.0, -2.0], [5.0, 0.15], [4.85, 0.4], [4.6, 0.5], [3.0, 0.5], [3.0, -2.0]], colour="#232324"),
    dict(
        rz=[[3.0, 0], [4.15, 0], [4.15, 5.75], [3.95, 6.25], [3.5, 6.55], [3.15, 6.45], [3.0, 5.9], [3.0, 0]],
        colour="#c8a25c",
        metal=True,
    ),
    dict(rz=[[1.65, -2.0], [3.02, -2.0], [3.02, 5.8], [2.0, 5.85], [1.65, 5.5], [1.65, -2.0]], colour="#2a2a2c"),
    dict(cyl=[3.4, 0.2], at=[0, 0, -2.0], colour="#050505"),
)
shape(
    "jack_rear",
    dict(rz=[[4.5, -4.0], [5.2, -4.0], [5.2, 1.75], [5.0, 2.0], [4.55, 2.0], [4.5, 1.9], [4.5, -4.0]], colour="#2c2c2e"),
    dict(rz=[[3.22, -8.0], [4.5, -8.0], [4.5, 1.9], [3.95, 1.75], [3.22, 1.2], [3.22, -8.0]], colour="#b89452", metal=True),
    dict(cyl=[6.5, 0.3], at=[0, 0, -8.0], colour="#050505"),
    dict(box=[0.5, 1.7, 6.0], r=0.2, at=[2.7, 0, -7.6], colour="#b89452", metal=True),
)
bow = lambda g: [
    [round(u * (1 - g / 5.0), 3), round(v * (1 - g / 7.65), 3)]
    for u, v in (
        [-4.2, -7.65],
        [4.2, -7.65],
        [4.5, -7.0],
        [4.9, -2.5],
        [5.0, 0],
        [4.95, 2.5],
        [4.6, 7.0],
        [4.3, 7.65],
        [-4.3, 7.65],
        [-4.6, 7.0],
        [-4.95, 2.5],
        [-5.0, 0],
        [-4.9, -2.5],
        [-4.5, -7.0],
    )
]
lean = [0, -0.245, 0.97]  # the long face of the rocker leans 14 degrees
shape(
    "power_switch",
    dict(inset=[[0, 0], [0, 0.38], [0.5, 0.88]], w=15.0, d=21.1, r=0.6),
    dict(xy=bow(0), h=6, at=[0, 0, -3], cut=True),
    dict(
        pts=[[7.5, -4], [7.5, 0.3], [4.3, 1.5], [-7.2, 4.41], [-7.5, 4.1], [-7.5, -4]],
        d=12,
        turn=-90,
        within=dict(xy=bow(0.12), h=12, at=[0, 0, -4]),
    ),
    dict(rz=ring_of(1.05, 1.6, 0.0, 0.05), at=[0, -1.75, 2.15], axis=lean, colour="#e9ecef"),
    dict(box=[3.2, 0.62, 0.05], at=[0, 5.9, 4.08], axis=lean, colour="#e9ecef"),
)
sector = lambda r, a0, a1: [[0, 0]] + [polar(r, a0 + (a1 - a0) * i / 8) for i in range(9)]
shape(
    "dc_socket",
    dict(box=[11.1, 9.05, 10.0], at=[0, 0, -10.0]),
    dict(cyl=[5.7, 12], at=[-1.05, 0, -8.7], cut=True),
    dict(xy=sector(3.45, 275, 333), h=5, at=[-1.05, 0, -2.2], cut=True),
    dict(xy=sector(3.45, 98, 153), h=5, at=[-1.05, 0, -2.2], cut=True),
    dict(rz=[[0, 0], [1.2, 0], [1.2, 6.9], [0.85, 7.6], [0, 7.9]], at=[-1.05, 0, -8.7], colour="#bdb09a", metal=True),
)
teeth = [polar(6.03 - 0.17 * (i % 2), 360 * (i + 0.5 * (j - 0.5)) / 138) for i in range(138) for j in (0, 1)]
shape(
    "ground_post",
    dict(cyl=[6.0, 5.0]),
    dict(
        xy=teeth,
        h=2.65,
        at=[0, 0, 4.9],
        within=dict(rz=[[0, 4.9], [5.83, 4.9], [6.1, 5.15], [6.1, 7.2], [5.68, 7.55], [0, 7.55]]),
    ),
)
shape(
    "phones_jack_35",
    dict(rz=ring_of(1.75, 3.0, -5.0, 0.9)),
    dict(rz=[[3.0, 0], [3.2, 0], [3.2, 0.7], [3.0, 0.9], [3.0, 0]]),
    dict(cyl=[3.6, 0.3], at=[0, 0, -5.0], colour="#050505"),
)
shape("key_insert", dict(rz=[[0, -3], [2.52, -3]] + P.parts["key_insert"]["profile"]["rz"][1:]))
shape("cable_clip", dict(pts=CLIP, d=4.1, turn=-90, round=0.2, alpha=0.85), dict(box=[2.9, 0.4, 0.25], at=[0, 0, 6.0]))
shape("serial_label", dict(box=[27.4, 6.57, 0.05]))

# ---- places: case ----------------------------------------------------------------------------------------------------------
cx, cy = Wf / 2, Df / 2
P.place("case", "body", cx, cy, 0.0, note="the outline counts its heights from the desk")
P.place("top_cover", "faceplate", cx, cy, drw(ZT, "REARD", "underside of the faceplate", 0.5))
P.place(
    "rear_panel",
    "rear_panel",
    cx,
    photo(
        0.2 + T,
        "REAR+SIGREAR",
        "inner side of the 1.2 mm panel; its outer face lies 0.2 mm behind the rear edge of the faceplate",
        0.4,
    ),
    rd(47.0, "centre of the panel", 0.3),
    parent="body",
    note="x and z are the centre of the panel on the rear wall",
    face="rear",
)
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{('rear_left', 'rear_right', 'front_left', 'front_right')[i]}",
        rd(x, "seen from behind", 0.4) if i < 2 else est(x, "in line with the rear foot", 3),
        (
            photo(
                y,
                "REAR+SIGREAR+E6DIM",
                "from the size of the foot on two pictures (+-4); the elara.6 drawing has them 25.0 mm from both edges",
                2,
            )
            if i < 2
            else est(
                y,
                "25 mm from the front edge, as the maker draws it on the elara.6; no picture shows the front feet of this mixer",
                3,
            )
        ),
        0.0,
        parent="body",
    )
for i, (x, y) in enumerate(
    [(6, 41), (6, 141), (6, 241), (224, 41), (224, 141), (224, 241), (45, 6), (185, 6), (45, 276), (185, 276)]
):
    P.place(
        "plate_screw",
        f"plate_screw_{i + 1}",
        (
            top(float(x), "screw centre", 0.1)
            if x != 45
            else flat(float(x), "screw centre; the drawing shows it 10 mm further left", 0.15)
        ),
        top(float(y), "screw centre", 0.1),
        Hf - 1.65,
        parent="faceplate",
        face="top",
        note="flush: the head ends level with the faceplate",
    )
for i, x in enumerate((144.2, 209.1)):
    P.place(
        "plate_screw",
        f"crossfader_screw_{i + 1}",
        flat(x, "screw centre", 0.15),
        flat(251.6, "screw centre", 0.15),
        Hf - 1.65,
        parent="faceplate",
        face="top",
        note="holds the crossfader; flush",
    )
for i, (x, y) in enumerate(
    [(40.86, 19.58), (21.06, 39.38), (40.86, 49.58), (21.06, 69.37), (138.95, 28.98), (198.94, 28.98), (78.96, 53.68)]
):
    if i < 4:  # turned as on the black unit
        P.place(
            "xlr_screw",
            f"rear_screw_{i + 1}",
            rd(xb(x), "screw centre; 0.1 to 0.3 mm beside it on the photos", 0.3),
            0.0,
            rd(Hf - y, "screw centre; 0.2 to 0.4 mm higher on the black unit", 0.4),
            parent="rear_panel",
            face="rear",
            rot=(28, 5, 80, 15)[i],
            note="XLR socket",
        )
    else:
        P.place(
            "panel_screw",
            f"rear_screw_{i + 1}",
            rd(xb(x), "screw centre", 0.15),
            0.0,
            rd(Hf - y, "screw centre", 0.3),
            parent="rear_panel",
            face="rear",
            note="rear panel",
        )
for side, x in (("left", 0.0), ("right", Wf)):
    P.place(
        "case_side",
        f"case_{side}",
        x,
        photo(round(WY, 2), WALLS, "middle of the wall", 0.4),
        photo(WZ, WALLS, "middle of the wall", 0.4),
        parent="body",
        face=side,
        mirror=side == "right" or None,
        note="outer face level with the edge of the faceplate",
    )
    for i, (y, z) in enumerate(SIDE_SCREWS):
        P.place(
            "plate_screw",
            f"{side}_screw_{i + 1}",
            1.65 if side == "left" else Wf - 1.65,
            photo(y, WALLS, "screw centre", 0.5),
            photo(z, WALLS, "screw centre", 0.6),
            parent=f"case_{side}",
            face=side,
            note="flush with the wall; holds the folded side of the rear panel",
        )

# ---- places: top -----------------------------------------------------------------------------------------------------------
POSE = read("turns.json")  # pointer angles read on the two straight pictures of the black unit
hero = lambda k: round(((POSE[k]["tvf"][0] + 90 + 180) % 360) - 180, 1)
DX2, DY2 = 60.04, 0.04
KNOBS = dict(small="knob_small", medium="knob_medium", large="knob_large")


def put_knob(kind, id, x, y, section, name, pose, label=None, **kw):
    P.put(KNOBS[kind], id, (x, y), section, name, rot_deg=hero(pose), label=label, scale=dict(dots=0), **kw)
    disc_z = dict(small=14.93, medium=16.97, large=18.7)[kind] - 0.5
    P.place(KNOBS[kind] + "_disc", id + ".disc", x, y, Hf + disc_z, parent=id, face="top")
    if kind == "small":
        P.place("pot_nut", id + ".nut", x, y, Hf, parent="faceplate", face="top")


for ch, word in ((1, "one"), (2, "two")):
    c, dx, dy = f"ch{ch}", (ch - 1) * DX2, (ch - 1) * DY2
    kx = top(30.0 + (ch - 1) * 60, "knob column", 0.15)
    put_knob(
        "small",
        f"{c}.aux",
        kx,
        top(19.6, "ring centre", 0.15),
        c,
        f"Aux send, channel {ch}",
        f"aux{ch}",
        "Aux",
        manual_ref="guide p.10",
    )
    P.put(
        "key_pre",
        f"{c}.pre",
        (flat(23.9 if ch == 1 else 83.9, "key centre", 0.2), flat(33.3, "key centre", 0.2)),
        c,
        f"Aux pre / post fader, channel {ch}",
        label="pre",
        manual_ref="guide p.10",
    )
    put_knob(
        "small",
        f"{c}.trim",
        kx,
        top(47.6, "ring centre", 0.15),
        c,
        f"Trim, channel {ch}",
        f"trim{ch}",
        "Trim",
        manual_ref="guide p.10",
    )
    P.put(
        "key_riaa",
        f"{c}.input",
        (flat(23.14 if ch == 1 else 83.09, "hole centre", 0.15), flat(61.1, "hole centre", 0.15)),
        c,
        f"Input select RIAA / Line, channel {ch}",
        label="RIAA",
        sublabel="Line",
        z_base=Hf - 3.0,
        pose="pressed and lit (Line), as on the three-quarter picture; out it stands 3 mm higher",
        manual_ref="guide p.10",
    )
    for nm, y, l, p_ in (("eq_high", 79.6, "H", "eqh"), ("eq_mid", 107.6, "M", "eqm"), ("eq_low", 135.6, "L", "eql")):
        put_knob(
            "small",
            f"{c}.{nm}",
            kx,
            top(y, "ring centre", 0.15),
            c,
            f"EQ {nm[3:]}, channel {ch}",
            f"{p_}{ch}",
            l,
            group_label="EQ",
            manual_ref="guide p.11",
        )
    put_knob(
        "small",
        f"{c}.hpf",
        kx,
        top(163.6, "ring centre", 0.15),
        c,
        f"High pass filter, channel {ch}",
        f"hpf{ch}",
        "HPF",
        manual_ref="guide p.11",
    )
    P.put(
        "toggle",
        f"{c}.xf_assign",
        (flat(23.94 if ch == 1 else 83.9, "bush centre", 0.15), flat(193.1 if ch == 1 else 193.0, "bush centre", 0.15)),
        c,
        f"Crossfader assign X / off / Y, channel {ch}",
        side_labels=["X", "Y"],
        manual_ref="guide p.12",
    )
    P.put(
        "cue_key",
        f"{c}.cue",
        (flat(43.8 + (ch - 1) * 60, "bezel centre", 0.15), flat(203.5, "bezel centre", 0.15)),
        c,
        f"Cue, channel {ch}",
        label="Cue",
        manual_ref="guide p.12",
    )
    P.place("cue_ring", f"{c}.cue.ring", 43.8 + (ch - 1) * 60, 203.5, Hf + 1.0, parent=f"{c}.cue", face="top")
    for i, (lab, col) in enumerate(
        zip(["PK", "+9", "+6", "+3", "0", "-3", "-6", "-9", "-12", "-25"], ["red", "orange", "amber", "amber"] + ["green"] * 6)
    ):
        P.put(
            f"led_{col}",
            f"{c}.level_{('pk', 'p9', 'p6', 'p3', '0', 'm3', 'm6', 'm9', 'm12', 'm25')[i]}",
            (
                flat(22.54 if ch == 1 else 82.58, "LED column", 0.1),
                flat(round(200.02 + 5.081 * i, 2), "LED row, 5.081 mm apart", 0.1),
            ),
            c,
            f"Level LED {lab} dB, channel {ch}",
            side_label=lab,
            pose="lit on the three-quarter picture" if ch == 1 and col == "green" else "off on the three-quarter picture",
        )
    put_knob(
        "large",
        f"{c}.fader",
        flat(43.6 if ch == 1 else 103.63, "shaft hole and knob centre", 0.2),
        flat(250.45 if ch == 1 else 250.4, "shaft hole and knob centre", 0.2),
        c,
        f"Channel fader (rotary), channel {ch}",
        f"f{ch}",
        None,
        manual_ref="guide p.12",
    )
for nm, y, l in (("high", 81.8, "High"), ("mid", 120.7, "Mid"), ("low", 159.7, "Low")):
    put_knob(
        "medium",
        f"isolator.{nm}",
        top(150.0, "ring centre", 0.15),
        top(y, "ring centre", 0.15),
        "isolator",
        f"Isolator {nm}",
        {"high": "isoh", "mid": "isom", "low": "isol"}[nm],
        l,
        group_label="Isolator",
        manual_ref="guide p.15",
    )
for nm, y, l, p_ in (
    ("master", 81.7, "Master", "master"),
    ("booth", 120.7, "Booth", "booth"),
    ("phones", 159.7, "Phones", "phones"),
    ("add_mix", 198.6, "Add Mix", "addmix"),
):
    put_knob(
        "small",
        f"master.{nm}",
        top(199.1, "ring centre", 0.15),
        top(y, "ring centre", 0.15),
        "master",
        {
            "master": "Master level",
            "booth": "Booth level",
            "phones": "Headphone level",
            "add_mix": "Cue / master mix in the headphones",
        }[nm],
        p_,
        l,
        manual_ref="guide p.13",
    )
P.put(
    "key_split",
    "master.split",
    (flat(192.03, "hole centre", 0.15), flat(141.63, "hole centre", 0.15)),
    "master",
    "Split cue",
    side_label="Split",
    manual_ref="guide p.13",
)
put_knob(
    "small",
    "crossfader.contour",
    top(150.0, "ring centre", 0.15),
    top(198.6, "ring centre", 0.15),
    "crossfader",
    "Crossfader contour",
    "xfc",
    None,
    side_labels=["X Fade", "Contour"],
    manual_ref="guide p.14",
)
SLOT = dict(
    y=flat(251.55, "slot centre", 0.15),
    x0=flat(150.5, "slot end", 0.2),
    x1=flat(202.65, "slot end", 0.2),
    w=flat(3.0, "slot width; 3.1 on the bare plate", 0.15),
)
P.put(
    "crossfader_cap",
    "crossfader.fader",
    (flat(176.7, "middle of the slot; the three-quarter picture shows it there", 0.3), flat(251.3, "cap centre", 0.3)),
    "crossfader",
    "Crossfader",
    slot=SLOT,
    orientation_travel="x",
    manual_ref="guide p.14",
)
P.place(
    "crossfader_stem",
    "crossfader.stem",
    176.7,
    251.55,
    Hf - 3.0,
    parent="crossfader.fader",
    face="top",
    note="est: starts inside the slot, ends inside the cap",
)
P.place(
    "crossfader_unit",
    "crossfader.unit",
    176.65,
    251.6,
    Hf - 3.2 - 45.0,
    parent="body",
    face="top",
    note="hangs under the faceplate; only a strip shows in the slot",
)
for nm, x, l, px, turn in (
    ("left", 149.97, "LEFT", -0.12, 1.3),
    ("right", 199.1, "RIGHT", -0.46, 1.8),
):  # needles as on the three-quarter picture
    y = 30.55
    P.put(
        "vu_dial",
        f"meters.{nm}",
        (flat(x, "window centre", 0.2), flat(y, "window centre", 0.2)),
        "meters",
        f"VU meter {nm}",
        label=l,
        z_base=round(Hf - D_DIAL - 0.3, 2),
        needle_deg=turn,
        dial_offset_mm=[0.0, 0.0] if nm == "left" else [-0.34, -0.15],
        manual_ref="guide p.14",
    )
    P.place("vu_window", f"meters.{nm}.window", x, y, round(Hf - D_DIAL, 2), parent=f"meters.{nm}", face="top")
    P.place(
        "vu_mask",
        f"meters.{nm}.mask",
        x,
        round(y + 2.93 + 14.07 / 2, 2),
        round(Hf - D_MASK - 2.5, 2),
        parent=f"meters.{nm}",
        face="top",
    )
    a = math.radians(turn)
    P.place(
        "vu_needle",
        f"meters.{nm}.needle",
        round(x + px + 11.05 * math.sin(a), 2),
        round(y + 10.1 - 11.05 * math.cos(a), 2),
        round(Hf - D_NEEDLE - 0.2, 2),
        rot=turn,
        parent=f"meters.{nm}",
        face="top",
        note="middle of the needle; it turns round a pivot 10.1 mm in front of the window centre",
    )
for g in (0, 1):
    for i, (x, (y0, y1)) in enumerate(zip(VENT_X, VENT_Y)):
        gx = round(x + g * 60.05, 2)
        P.put(
            "vent_slot",
            f"vents.{'left' if g == 0 else 'right'}_{i + 1}",
            (flat(gx, "slot centre", 0.1), flat(round((y0 + y1) / 2, 2), "slot centre", 0.15)),
            "vents",
            f"Valve vent {'left' if g == 0 else 'right'}, slot {i + 1}",
            d=flat(round(y1 - y0, 2), "slot length", 0.2),
            slot=dict(x=gx, y0=y0, y1=y1, w=2.1, end_r=1.05),
            z_base=Hf - 3.25,
        )
    P.place(
        "vent_mesh",
        f"vents.{'left' if g == 0 else 'right'}_mesh",
        flat((60.6, 121.44)[g], "a hole of the sheet", 0.1),
        flat((177.36, 177.14)[g], "a hole of the sheet", 0.1),
        Hf - 3.1,
        parent="faceplate",
        face="top",
        note="the point is the middle of one hole",
    )

# ---- places: front and rear -------------------------------------------------------------------------------------------------
P.place(
    "phones_jack_35",
    "front.phones_35",
    photo(189.5, "BO26F+SIGF2", "ring centre", 0.4),
    Df,
    photo(57.6, "BO26F+SIGF2", "ring centre above the desk", 0.7),
    parent="body",
    face="front",
    shown=False,
    note="only on later units and on the signature edition; the measured unit has a plain wall here",
)
P.put(
    "phones_jack",
    "front.phones",
    (
        photo(192.95, "HERO", "socket centre; 192.5 on the signature edition", 0.3),
        photo(39.3, "HERO+SIGF2", "socket centre above the desk", 0.3),
    ),
    "front",
    "Headphones, 6.35 mm",
    face="front",
)
Z = lambda y: rd(round(Hf - y, 2), "centre", 0.3)
X = lambda v: rd(round(xb(v), 2), "centre", 0.15)
for nm, y in (("l", 29.48), ("r", 59.48)):
    P.put(
        "xlr_male",
        f"rear.master_{nm}",
        (X(30.96), Z(y)),
        "rear",
        f"Master Out {nm.upper()}",
        face="rear",
        label="Master Out",
        sublabel=nm.upper(),
    )
for nm, y in (("l", 21.98), ("r", 36.98)):
    P.put(
        "jack_rear",
        f"rear.aux_return_{nm}",
        (X(85.9), Z(y)),
        "rear",
        f"Aux Return / Insert {nm.upper()}",
        face="rear",
        label="Aux Return / Insert",
        sublabel=nm.upper(),
        protrude=drw(3.0, "LEFX", "drawn 1 mm further out than the others", 0.6),
    )
for nm, y in (("l", 49.99), ("r", 64.98)):
    P.put(
        "jack_rear",
        f"rear.booth_{nm}",
        (X(145.9), Z(y)),
        "rear",
        f"Booth out {nm.upper()}",
        face="rear",
        label="Booth out",
        sublabel=nm.upper(),
    )
    P.put(
        "jack_rear",
        f"rear.aux_out_{nm}",
        (X(205.89), Z(y)),
        "rear",
        f"Aux out {nm.upper()}",
        face="rear",
        label="Aux out",
        sublabel=nm.upper(),
    )
for nm, x in (("l", 71.95), ("r", 85.95)):
    P.put(
        "rca",
        f"rear.record_{nm}",
        (X(x), Z(62.68)),
        "rear",
        f"Record Out {nm.upper()}",
        face="rear",
        label="Record Out",
        sublabel=nm.upper(),
    )
for ch, word, xl in ((2, "two", 131.94), (1, "one", 191.94)):
    for kind, y in (("RIAA", 21.99), ("Line", 35.98)):
        for nm, x in (("l", xl), ("r", xl + 14.0)):
            P.put(
                "rca",
                f"rear.ch{ch}_{kind.lower()}_{nm}",
                (X(x), Z(y)),
                "rear",
                f"Channel {word} {kind} {nm.upper()}",
                face="rear",
                label=word,
                sublabel=kind,
            )
P.put(
    "ground_post",
    "rear.ground",
    (
        photo(163.15, "REAR+SIGREAR", "centre of the nut, the same on both units; the drawing has it at 164.55", 0.3),
        photo(56.6, "REAR+SIGREAR", "centre of the nut", 0.3),
    ),
    "rear",
    "Earth post",
    face="rear",
)
P.put("key_insert", "rear.insert_on", (X(87.4), Z(47.48)), "rear", "Insert On", face="rear", label="Insert On")
P.put("power_switch", "rear.power", (X(112.75), Z(26.0)), "rear", "Power", face="rear", label="Power", sublabel="On")
P.put(
    "dc_socket",
    "rear.dc",
    (photo(116.45, "REAR+SIGREAR", "middle of the face", 0.2), photo(23.0, "REAR+SIGREAR", "middle of the face", 0.2)),
    "rear",
    "DC inlet, 18 V",
    face="rear",
    label="DC-18V",
    sublabel="25W MAX",
)
P.put(
    "cable_clip",
    "rear.cable_clip",
    (X(101.2), photo(36.0, "REAR+SIGREAR", "middle of the clip", 0.2)),
    "rear",
    "Cable clip",
    face="rear",
    rot_deg=2.9,
)
P.put("serial_label", "rear.serial", (X(174.97), Z(70.08)), "rear", "Serial number", face="rear", label="Serial Number")

# ---- printing: top ----------------------------------------------------------------------------------------------------------
WHITE = "#e2e6e9"
WD = read("words.json")  # every word twice: tight box on the drawing, box on the black unit's picture (both mm on the faceplate)
SHIFT = dict(
    auxinf1=(0.2, -0.15),
    pre1=(0.2, -0.15),
    trim101=(0.2, -0.15),
    xl1=(0.15, -0.23),
    yr1=(0.15, -0.23),
    six_h=(0.18, 0.65),
    six_m=(0.18, 0.74),
    six_l=(0.18, 0.78),
    contour=(0.11, 0.43),
    x=(-0.5, -0.42),
)
FIXED = dict(
    eq1=(10.65, 67.8, 17.35, 72.65), hpf1=(10.35, 153.65, 20.0, 157.45)
)  # the drawing cuts these two words; read on the picture


def word(k, dx=0.0, dy=0.0):
    """size of the letters from the drawing, place from the black unit's picture"""
    if k in FIXED:
        a = FIXED[k]
        return box(a[0] + dx, a[1] + dy, a[2] + dx, a[3] + dy, "FLAT", "photo", 0.25, "word on the picture")
    a, b = WD[k]["draw"], WD[k]["photo"]
    mx, my = SHIFT.get(k) or (((b[0] + b[2]) - (a[0] + a[2])) / 2, ((b[1] + b[3]) - (a[1] + a[3])) / 2)
    return box(
        round(a[0] + mx + dx, 2),
        round(a[1] + my + dy, 2),
        round(a[2] + mx + dx, 2),
        round(a[3] + my + dy, 2),
        "TOP+FLAT",
        "drw",
        0.2,
        "word",
    )


line = lambda pts, w, what, src="TOP+FLAT", face="top": P.print(
    "printed_line",
    [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
    src,
    face=face,
    points=[[round(p[0], 2), round(p[1], 2)] for p in pts],
    line_mm=w,
    color=WHITE,
    what=what,
)
corner = lambda x, y, r, a0, a1, n=4: [
    (x + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), y - r * math.cos(math.radians(a0 + (a1 - a0) * i / n)))
    for i in range(n + 1)
]
block = lambda x, y, deg, long, wide, what: line(
    [
        (x - long / 2 * math.cos(math.radians(deg)), y - long / 2 * math.sin(math.radians(deg))),
        (x + long / 2 * math.cos(math.radians(deg)), y + long / 2 * math.sin(math.radians(deg))),
    ],
    wide,
    what,
)
around = lambda x, y, r: [round(x - r, 2), round(y - r, 2), round(x + r, 2), round(y + r, 2)]


def ring(x, y, r, arcs, w, what):
    P.print(
        "printed_arc",
        around(x, y, r + w / 2),
        "TOP+FLAT",
        centre=[round(x, 2), round(y, 2)],
        r_outer=round(r + w / 2, 3),
        arcs=[dict(a0=a, a1=b, w0=w, w1=w) for a, b in arcs],
        color=WHITE,
        angles=CLOCK,
        what=what,
    )


def dot(x, y, dia, what, open_line=None):
    if open_line:
        r = (dia - open_line) / 2
        P.print(
            "printed_arc",
            around(x, y, dia / 2),
            "TOP+FLAT",
            centre=[round(x, 2), round(y, 2)],
            r_outer=dia / 2,
            arcs=[dict(a0=0, a1=360, w0=open_line, w1=open_line)],
            color=WHITE,
            what=what,
        )
    else:
        P.print(
            "printed_dots",
            around(x, y, dia / 2),
            "TOP+FLAT",
            points=[[round(x, 2), round(y, 2)]],
            dot_mm=dia,
            color=WHITE,
            what=what,
        )


# centres of the printed rings, fitted on the black unit's picture (0.02 mm): the print sits 0.2 mm right of the holes and is stretched a little
RING_R, RING_W = 11.3, 0.64
RINGS = dict(
    trim1=(30.19, 47.50),
    h1=(30.19, 79.55),
    m1=(30.17, 107.65),
    l1=(30.17, 135.75),
    hpf1=(30.15, 163.95),
    trim2=(90.22, 47.54),
    h2=(90.19, 79.61),
    m2=(90.18, 107.71),
    l2=(90.17, 135.80),
    hpf2=(90.18, 163.99),
    master=(199.26, 81.47),
    booth=(199.24, 120.55),
    phones=(199.21, 159.97),
    addmix=(199.25, 199.11),
    contour=(150.19, 199.15),
)


def small_ring(k, left_open=False, right_open=False, what="scale ring"):
    x, y = RINGS[k]
    ring(x, y, RING_R, [(-143.9 + 4.5 * left_open, 143.5 - 4.5 * right_open)], RING_W, what + ", open at the front")
    for s, o in ((-6.64, left_open), (6.77, right_open)):
        dot(x + s, y + 9.1, 1.8 if o else 1.7, "end " + ("ring" if o else "dot") + " of the scale", 0.48 if o else None)


for ch, dx, dy in ((1, 0.0, 0.0), (2, DX2, DY2)):
    w1 = "one" if ch == 1 else "two"
    P.print(
        "printed_fill",
        [21.35 + dx, 1.05, 39.2 + dx, 7.6],
        "FLAT",
        color=WHITE,
        corner_r=0.3,
        what=f"white box behind the word {w1}",
    )
    P.text(w1, word("one" if ch == 1 else "two"), color="#121213", style="bold")
    for k, t in (
        ("aux1", "Aux"),
        ("auxinf1", "∞"),
        ("aux101", "+10"),
        ("pre1", "pre"),
        ("trim1", "Trim"),
        ("trim101", "+10"),
        ("riaa1", "RIAA"),
        ("line1", "Line"),
        ("eq1", "EQ"),
        ("h1", "H"),
        ("m1", "M"),
        ("l1", "L"),
        ("hpf1", "HPF"),
        ("xl1", "X"),
        ("yr1", "Y"),
        ("cue1", "Cue"),
    ):
        P.text(t, word(k, dx, dy), color=WHITE, style="bold")
    for i, t in enumerate(["PK", "+9", "+6", "+3", "0", "-3", "-6", "-9", "-12", "-25"]):
        P.text(t, word(f"led1_{i}", dx, dy), color=WHITE, style="bold")
    kx = 30.0 + (ch - 1) * 60
    # aux: no ring, a bracket that ends in an arc round the pre key
    bx, by = 60.07 * (ch - 1), 0.07 * (ch - 1)
    line(
        [
            (18.8 + bx, 19.28 + by),
            *corner(15.29 + bx, 20.18 + by, 0.9, 0, -90),
            *corner(15.29 + bx, 31.93 + by, 0.9, -90, -180),
            (19.9 + bx, 32.83 + by),
        ],
        RING_W,
        "bracket from Aux to the arc of the pre key, corners rounded",
    )
    ring(24.04 + bx, 32.84 + by, 4.03, [(209, 331)], 0.6, "arc on the left side of the pre key")
    small_ring(f"trim{ch}", what="Trim scale ring")
    for k in "hml":
        rx, ry = RINGS[f"{k}{ch}"]
        ring(rx, ry, RING_R, [(5, 355)], RING_W, "EQ scale ring, a small gap at the middle position")
        line(
            [(rx - 2.6, ry - 11.15), (rx - 1.25, ry - 13.32), (rx + 1.25, ry - 13.32), (rx + 2.6, ry - 11.15)],
            RING_W,
            "roof over the gap: middle mark of the EQ ring",
        )
    small_ring(f"hpf{ch}", right_open=True, what="HPF scale ring")
    line([(6.75 + dx, 59.47 + dy), (11.1 + dx, 59.47 + dy)], 0.5, "icon: key out, ground line", "FLAT")
    line(
        [
            (7.75 + dx, 59.47 + dy),
            *corner(8.4 + dx, 58.1 + dy, 0.65, -90, 0),
            *corner(9.52 + dx, 58.1 + dy, 0.65, 0, 90),
            (10.17 + dx, 59.47 + dy),
        ],
        0.52,
        "icon: key out, key",
        "FLAT",
    )
    line([(6.65 + dx, 64.76 + dy), (11.05 + dx, 64.76 + dy)], 0.5, "icon: key pressed, ground line", "FLAT")
    line(
        [
            (7.72 + dx, 64.76 + dy),
            *corner(8.27 + dx, 64.35 + dy, 0.55, -90, 0),
            *corner(9.57 + dx, 64.35 + dy, 0.55, 0, 90),
            (10.12 + dx, 64.76 + dy),
        ],
        0.52,
        "icon: key pressed, key",
        "FLAT",
    )
    for t, x0, x1 in (("◀", 17.85, 19.45), ("▶", 28.35, 29.9)):
        P.print(
            "printed_text",
            [round(x0 + dx, 2), 191.45, round(x1 + dx, 2), 194.0],
            "FLAT",
            text=t,
            size_mm=2.55,
            color=WHITE,
            what="solid triangle beside the toggle",
        )
    # fader scale: circle, angles and size of the squares fitted on the black unit's picture
    fx, fy = (43.8, 250.38) if ch == 1 else (103.78, 250.4)
    for i in range(20):
        t = 120.81 + 14.865 * i
        qx, qy = fx + 18.32 * math.cos(math.radians(t)), fy + 18.32 * math.sin(math.radians(t))
        block(qx, qy, t, 1.65, 1.65, "fader scale square 1.65 x 1.65, turned with the radius")
    qx, qy = (53.32, 266.98) if ch == 1 else (113.31, 267.0)
    block(qx, qy, 59.9, 3.25, 2.79, "large mark 3.25 x 2.79, long side along the radius: fader fully up")
for k, t in (
    ("left", "LEFT"),
    ("right", "RIGHT"),
    ("isolator", "Isolator"),
    ("high", "High"),
    ("mid", "Mid"),
    ("low", "Low"),
    ("inf_h", "∞"),
    ("six_h", "+6"),
    ("inf_m", "∞"),
    ("six_m", "+6"),
    ("inf_l", "∞"),
    ("six_l", "+6"),
    ("master", "Master"),
    ("booth", "Booth"),
    ("split", "Split"),
    ("phones", "Phones"),
    ("xfade", "X Fade"),
    ("contour", "Contour"),
    ("addmix", "Add Mix"),
    ("x", "X"),
    ("y", "Y"),
):
    P.text(t, word(k), color=WHITE, style="bold")
for x, y, oy in ((150.2, 82.42, 66.63), (150.18, 121.5, 105.7), (150.15, 160.4, 144.62)):
    ring(
        x,
        y,
        15.53,
        [(9, 150)]
        + [
            (round(a + 90, 1), round(b + 90, 1))
            for a, b in (
                (120, 131.5),
                (136.5, 148),
                (153, 164),
                (169, 180.5),
                (185.5, 197),
                (201.5, 213),
                (218, 229),
                (234, 245.5),
                (250.5, 259.5),
            )
        ],
        1.18,
        "isolator scale: nine dashes (cut) and a solid band (boost)",
    )
    dot(x, oy, 2.96, "open ring at the middle position", 0.72)
line(
    [(139.4, 60.96), *corner(121.97, 62.76, 1.8, 0, -90), (120.17, 159.6)],
    RING_W,
    "bracket from the word Isolator down to the vents",
)
dot(120.15, 159.7, 2.05, "end of the bracket")
line([(180.77, 66.3), (180.71, 174.0)], RING_W, "divider between isolator and master")
dot(180.78, 65.31, 2.46, "upper end of the divider", 0.69)
dot(180.7, 175.0, 2.46, "lower end of the divider", 0.69)
for k in ("master", "booth", "phones", "addmix"):
    small_ring(k, what="scale ring")
small_ring("contour", what="Contour scale ring")
line([(137.81, 207.55), (139.91, 209.65)], 0.68, "icon: soft crossfader curve (a plain cross), first bar", "FLAT")
line([(137.81, 209.65), (139.91, 207.55)], 0.68, "icon: soft crossfader curve (a plain cross), second bar", "FLAT")
line([(160.12, 207.8), (164.12, 207.8)], 0.7, "icon: sharp crossfader curve, top bar", "FLAT")
line([(161.25, 208.05), (160.56, 209.4)], 0.66, "icon: sharp crossfader curve, left foot", "FLAT")
line([(162.98, 208.05), (163.6, 209.4)], 0.66, "icon: sharp crossfader curve, right foot", "FLAT")
for i in range(18):
    x, h0, h1 = 150.8 + 3.034 * i, 1.27 + 0.1658 * i, 4.19 - 0.1738 * i
    P.print(
        "printed_fill",
        [round(x - 0.65, 2), round(248.01 - h0, 2), round(x + 0.65, 2), 248.01],
        "TOP+FLAT",
        color=WHITE,
        corner_r=0.1,
        what="crossfader scale, rear row: grows toward Y",
    )
    P.print(
        "printed_fill",
        [round(x - 0.65, 2), 254.92, round(x + 0.65, 2), round(254.92 + h1, 2)],
        "TOP+FLAT",
        color=WHITE,
        corner_r=0.1,
        what="crossfader scale, front row: grows toward X",
    )
P.brand([145.8, 219.4, 206.5, 237.7], "FLAT", "product name and maker name")
P.brand(
    [208.7, 265.5, 227.5, 280.0],
    "FLAT",
    "maker badge: white rounded square with cut-out letters; draw at most an empty white square, corner radius 2",
)

# ---- printing: meter dials (level = the face of the dial, 7.55 mm below the faceplate) --------------------------------------------------
for x0, y0 in ((149.97, 30.55), (199.1 - 0.34, 30.55 - 0.15)):
    on = lambda q: [round(x0 + q[0], 2), round(y0 + q[1], 2)]
    dial = dict(level=-7.55, src="FLAT")

    def dline(pts, w, colour, what):
        q = [on(v) for v in pts]
        P.print(
            "printed_line",
            [min(v[0] for v in q), min(v[1] for v in q), max(v[0] for v in q), max(v[1] for v in q)],
            points=q,
            line_mm=w,
            color=colour,
            what=what,
            **dial,
        )

    def dword(t, centre, tall, wide, colour, what):
        u, v = on(centre)
        P.print(
            "printed_text",
            [round(u - wide / 2, 2), round(v - tall / 2, 2), round(u + wide / 2, 2), round(v + tall / 2, 2)],
            text=t,
            size_mm=tall,
            color=colour,
            what=what,
            **dial,
        )

    s = DIAL["scale_arc"]
    dline(s["points"], s["line_mm"], s["color"], "dial: black arc")
    dline(DIAL["red_band"]["points"], DIAL["red_band"]["line_mm"], DIAL["red_band"]["color"], "dial: red band from 0 to +3")
    for t in DIAL["ticks"]:
        dline([t["outer"], t["inner"]], t["line_mm"], t["color"], "dial: tick" + (f" {t['at']}" if t["at"] else ""))
    for t in DIAL["numbers"]:
        dword(
            t["text"],
            t["centre"],
            0.3 if t["text"] == "-" else t["height_mm"],
            1.3 * len(t["text"]),
            t["color"],
            "dial: VU scale",
        )
    for t in DIAL["percent"]:
        dword(t["text"], t["centre"], t["height_mm"], 0.62 * len(t["text"]), "#6a6640", "dial: percent scale")
    dword("VU", DIAL["word"]["centre"], DIAL["word"]["height_mm"], DIAL["word"]["w"], DIAL["word"]["color"], "dial: the word VU")
    P.print(
        "printed_dots",
        [round(x0 - 9.9, 2), round(y0 - 5.1, 2), round(x0 + 4.4, 2), round(y0 - 2.8, 2)],
        points=[on(v) for v in DIAL["dots"]["points"]],
        dot_mm=0.25,
        color=DIAL["dots"]["color"],
        what="dial: marks of the percent scale",
        **dial,
    )

# ---- printing: rear (x as on the top, z above the desk) ------------------------------------------------------------------------
RW = read("rearwords.json")  # tight boxes from behind: x from the viewer's left, y down from the top face
rbox = lambda a: box(
    round(xb(a[2]), 2),
    round(Hf - a[3], 2),
    round(xb(a[0]), 2),
    round(Hf - a[1], 2),
    "REARD",
    "drw",
    0.2,
    "word on the rear drawing",
)
rrect = lambda a: [round(xb(a[2]), 2), round(Hf - a[3], 2), round(xb(a[0]), 2), round(Hf - a[1], 2)]
REAR_WORDS = [
    ("master", "Master Out"),
    ("L1", "L"),
    ("R1", "R"),
    ("auxret", "Aux Return / Insert"),
    ("L2", "L"),
    ("R2", "R"),
    ("L3", "L"),
    ("R3", "R"),
    ("recout", "Record Out"),
    ("power", "Power"),
    ("on", "On"),
    ("two", "two"),
    ("one", "one"),
    ("L4", "L"),
    ("R4", "R"),
    ("L5", "L"),
    ("R5", "R"),
    ("L6", "L"),
    ("R6", "R"),
    ("L7", "L"),
    ("R7", "R"),
    ("serial", "Serial Number"),
    ("insert", "Insert On"),
    ("booth.0", "Booth"),
    ("booth.1", "out"),
    ("aux.0", "Aux"),
    ("aux.1", "out"),
    ("dc18.0", "DC-18V"),
    ("dc18.1", "25W MAX"),
    ("only.0", "Only use the power supply shipped with the mixer."),
    ("only.1", "Using any other supply could cause poor operation or damage."),
    ("fcc1.0", "This device complies with part"),
    ("fcc1.1", "15 of the fcc rules. Operation"),
    ("fcc1.2", "is subject to the following"),
    ("fcc1.3", "two conditions:"),
    ("fcc2.0", "(1) This device may not cause"),
    ("fcc2.1", "harmful interference,"),
    ("and_", "and"),
    ("fcc3.0", "(2) This device must accept any"),
    ("fcc3.1", "interference received,"),
    ("fcc3.2", "including interference that"),
    ("fcc3.3", "may cause undesired"),
    ("fcc3.4", "operation."),
    ("fcc3.5", "CAN ICES-3 (B) / NMB-3 (B)"),
]
for k, t in REAR_WORDS:
    P.text(t, rbox(RW[k]), face="rear", color=WHITE, style="bold")
for k, t in (("riaa", "RIAA"), ("line", "Line"), ("riaa2", "RIAA"), ("line2", "Line")):
    r = rrect(RW[k])
    P.print(
        "printed_text",
        r,
        "REARD",
        face="rear",
        text=t,
        size_mm=round(r[2] - r[0], 2),
        rotate=90,
        color=WHITE,
        style="bold",
        what="turned: reads from the bottom to the top",
    )
# white bars that link left and right: [centre from behind x, y from the top, lies along the row or not]; the ends are hollow round the sockets
for bx, by, flat_lying in (
    (138.95, 21.96, 1),
    (198.93, 21.96, 1),
    (138.95, 35.97, 1),
    (198.93, 35.97, 1),
    (85.9, 29.45, 0),
    (145.92, 57.41, 0),
    (205.86, 57.43, 0),
    (78.97, 62.64, 1),
):
    hollow = [
        [round(7.05 - math.sqrt(5.68**2 - v * v), 3), v] for v in (2.85, 2.4, 1.8, 1.2, 0.6, 0.0, -0.6, -1.2, -1.8, -2.4, -2.85)
    ]
    q = hollow + [[-u, v] for u, v in reversed(hollow)]
    q = [[round(xb(bx + (u if flat_lying else v)), 2), round(Hf - (by + (v if flat_lying else u)), 2)] for u, v in q]
    a, b = (2.14, 2.85) if flat_lying else (2.85, 2.14)
    P.print(
        "printed_fill",
        rrect([bx - a, by - b, bx + a, by + b]),
        "REARD+REAR",
        face="rear",
        color=WHITE,
        corner_r=0.05,
        outline=q,
        concave_ends_r=5.68,
        what="white bar that links left and right: 5.7 wide, 4.28 long; its two ends are hollow (radius 5.68 round the middle of the socket), so a dark gap of 0.5 mm stays round the collar",
    )
P.print(
    "printed_frame",
    rrect([156.57, 13.22, 184.77, 54.97]),
    "REARD+REAR+SIGREAR",
    face="rear",
    line_mm=0.45,
    corner_r=3.0,
    color=WHITE,
    what="frame round the FCC text; the rectangle is the middle of the line",
)


def rline(pts, w, what, src="SIGREAR"):
    line([(xb(x), Hf - y) for x, y in pts], w, what, src, "rear")


def rtext(t, r, src="SIGREAR", **kw):
    q = rrect(r)
    P.print("printed_text", q, src, face="rear", text=t, size_mm=round(q[3] - q[1], 2), color=WHITE, style="bold", **kw)


# signal-flow icons beside the insert key and the aux return sockets, read on the signature edition's rear picture (+- 0.3 mm)
for (x0, y0, x1, y1), tip in (
    ((68.2, 18.6, 69.65, 21.95), (69.0, 22.1, 23.75)),
    ((65.7, 47.0, 67.1, 49.85), (66.55, 50.25, 51.85)),
):
    P.print(
        "printed_frame",
        rrect([x0, y0, x1, y1]),
        "SIGREAR",
        face="rear",
        line_mm=0.35,
        corner_r=0.1,
        color=WHITE,
        what="icon: key",
    )
    rline(
        [(tip[0] - 0.7, tip[1] + 0.2), (tip[0] + 0.7, tip[1] + 0.2), (tip[0], tip[2] - 0.2), (tip[0] - 0.7, tip[1] + 0.2)],
        0.4,
        "icon: arrow down (key out or pressed)",
    )
rline([(76.0, 19.5), (69.9, 19.5)], 0.4, "arrow to N/C")
rline([(74.0, 19.5), (74.0, 21.1)], 0.35, "link between the two arrows")
rline([(76.0, 21.1), (71.2, 21.1)], 0.4, "arrow to SIG+")
rline([(73.25, 47.75), (67.45, 47.75)], 0.4, "arrow to RING = RETURN")
rline([(71.35, 47.75), (71.35, 49.5)], 0.35, "link between the two arrows")
rline([(73.25, 49.5), (68.85, 49.5)], 0.4, "arrow to TIP = SEND")
for t, r in (
    ("N/C", [76.1, 18.9, 78.2, 20.0]),
    ("SIG+", [76.0, 20.75, 78.8, 21.75]),
    ("RETURN", [70.3, 22.2, 77.5, 24.1]),
    ("RING = RETURN", [73.25, 47.2, 82.9, 48.15]),
    ("TIP = SEND", [73.35, 49.0, 80.0, 49.9]),
    ("INSERT", [67.75, 50.4, 73.95, 52.35]),
):
    rtext(t, r)


def rarc(x, y, r, a0, a1, w, what):
    """arc on the rear; angles as the viewer behind the unit sees them: 0 = up, clockwise"""
    P.print(
        "printed_arc",
        rrect([x - r - w / 2, y - r - w / 2, x + r + w / 2, y + r + w / 2]),
        "REARD",
        face="rear",
        centre=[round(xb(x), 2), round(Hf - y, 2)],
        r_outer=round(r + w / 2, 3),
        arcs=[dict(a0=-a1, a1=-a0, w0=w, w1=w)],
        color=WHITE,
        angles="0 = up, counted toward larger x",
        what=what,
    )


# earth sign left of the post
rline([(56.3, 27.33), (56.3, 30.03)], 0.37, "earth sign, stem", "REARD")
for x0, x1, y in ((53.97, 58.63, 30.03), (54.63, 57.95, 30.73), (55.27, 57.35, 31.43)):
    rline([(x0, y), (x1, y)], 0.37, "earth sign, bar", "REARD")
# polarity sign above the DC inlet: minus on the outer ring, plus in the middle
rarc(114.0, 54.25, 2.5, 107, 426, 0.36, "polarity sign, outer ring, open at the right")
rarc(114.0, 54.25, 1.14, 0, 360, 0.25, "polarity sign, inner ring")
for p, q in (
    ((106.7, 54.25), (108.73, 54.25)),
    ((109.43, 54.25), (111.4, 54.25)),
    ((115.2, 54.25), (118.56, 54.25)),
    ((119.25, 54.25), (121.27, 54.25)),
    ((120.27, 53.25), (120.27, 55.25)),
):
    rline([p, q], 0.37, "polarity sign, minus, leads and plus", "REARD")
# crossed-out bin
for p, q in (((4.75, 13.15), (11.93, 20.33)), ((11.93, 13.15), (4.75, 20.33))):
    rline([p, q], 0.2, "crossed-out bin, cross", "REARD")
rline([(6.8, 14.7), (7.15, 19.28), (8.63, 19.28)], 0.16, "crossed-out bin, left side and floor", "REARD")
rline([(9.97, 14.7), (9.6, 18.3)], 0.16, "crossed-out bin, right side", "REARD")
rline([(6.6, 14.6), (10.4, 14.6)], 0.18, "crossed-out bin, rim", "REARD")
rline([(7.08, 14.6), (7.08, 13.76), (7.5, 13.76), (7.5, 14.6)], 0.1, "crossed-out bin, hinge", "REARD")
rline([(7.75, 14.08), (7.75, 13.78), (8.85, 13.78), (8.85, 14.08), (7.75, 14.08)], 0.1, "crossed-out bin, handle", "REARD")
rline([(8.88, 13.87), (9.97, 14.28)], 0.12, "crossed-out bin, lid", "REARD")
rline([(7.75, 16.08), (7.75, 15.76), (8.97, 15.76), (8.97, 16.08), (7.75, 16.08)], 0.1, "crossed-out bin, label", "REARD")
rline([(10.1, 14.75), (10.1, 15.5)], 0.42, "crossed-out bin, lid catch", "REARD")
rline([(7.28, 19.36), (7.28, 19.72), (7.66, 19.72), (7.66, 19.36)], 0.1, "crossed-out bin, foot", "REARD")
for x, y, d in ((10.18, 14.37, 0.8), (9.38, 19.13, 1.56)):
    P.print(
        "printed_dots",
        rrect([x - d / 2, y - d / 2, x + d / 2, y + d / 2]),
        "REARD",
        face="rear",
        points=[[round(xb(x), 2), round(Hf - y, 2)]],
        dot_mm=d,
        color=WHITE,
        what="crossed-out bin, " + ("lid ball" if d < 1 else "wheel"),
    )
P.print(
    "printed_fill",
    rrect([5.55, 20.9, 11.2, 22.33]),
    "REARD",
    face="rear",
    color=WHITE,
    corner_r=0.05,
    what="bar below the crossed-out bin",
)
# altitude sign and steam sign
rarc(8.35, 55.08, 2.98, 0, 360, 0.33, "altitude sign, ring")
for a in ([5.85, 53.4, 7.75, 55.4], [7.15, 52.55, 9.5, 55.4], [8.8, 53.4, 10.75, 55.4]):
    rtext("▲", a, "REARD", what="altitude sign, mountain: solid triangle")
rtext("≤2000m", [5.87, 55.52, 10.68, 56.66], "REARD", what="altitude sign, words")
rarc(8.33, 64.47, 2.96, 0, 360, 0.33, "steam sign, ring")
rline([(6.32, 62.33), (9.27, 65.17)], 0.33, "steam sign, slash", "REARD")
for q in (
    [(7.23, 62.3), (6.93, 62.83), (7.43, 63.58), (7.68, 64.17), (7.5, 64.67), (7.18, 64.92)],
    [(8.43, 62.3), (8.02, 62.75), (8.18, 63.33), (8.6, 63.83), (8.77, 64.25), (8.6, 64.83)],
    [(9.55, 62.3), (9.18, 62.75), (9.35, 63.33), (9.77, 63.92), (9.85, 64.33), (9.52, 64.92)],
):
    rline(q, 0.17, "steam sign, steam", "REARD")
for k in range(9):
    y = 65.28 + 0.26 * k
    u = math.sqrt(max(0.01, 2.96**2 - (y - 64.47) ** 2))
    rline([(8.33 - u, y), (8.33 + u, y)], 0.3, "steam sign, water: the ring is filled below y 65.13", "REARD")
for k, t in (("ukca", "UKCA mark"), ("ce", "CE mark"), ("rcm", "RCM mark")):
    P.brand(rrect(RW[k]), "REARD", "approval mark: " + t, face="rear")
P.brand(
    rrect([222.0, 8.1, 226.3, 73.5]),
    "REAR+REARD",
    "turned maker lines at the right edge: maker name and place of making",
    face="rear",
)

# ---- the versions ----------------------------------------------------------------------------------------------------------------
P.extra["variants"] = [
    dict(
        name="Union Audio two.valve, black",
        measured=True,
        note="this packet: everything above; the maker's pictures of 2024",
        since="2024",
        sources=["HERO", "FLAT", "REAR", "THOFF", "THON", "BRO"],
    ),
    dict(
        name="Union Audio two.valve, black, units of 2025 (Magnetic Magazine photos)",
        sources=["MAGREAL", "VUREAL"],
        measured="looked at, not measured",
        same=["everything else, also the red line on the crossfader cap and the vent holes in the side walls"],
        differs=["A second phones socket, 3.5 mm, above the 6.35 mm one: piece phones_jack_35, x 189.5, 57.6 mm above the desk."],
    ),
    dict(
        name="Union Audio two.valve, black, units of 2026 (bonedo test)",
        sources=["BO26F", "BO26T", "BO26R", "BOLEDS"],
        measured="front wall laid flat from a 2032 px photo, +-0.6 mm",
        same=["faceplate with its hole pattern", "knobs, keys, toggles, LEDs", "rear panel", "case size and folds"],
        differs=[
            "Front wall with three rows of vent holes, 3 mm wide, 5.0 mm apart: 29.4 mm above the desk 19 holes from x 70 to 160; 24.4 mm: 21 holes from x 65 to 165; 19.4 mm: 19 holes from x 70 to 160.",
            "Second phones socket, 3.5 mm (piece phones_jack_35).",
            "White line on the crossfader cap.",
            "Meter dials like the signature edition: pale card, slanted numbers, maker badge, no word VU.",
            "The side walls are not on the pictures of that test; bonedo names vent holes in the front of the two.valve and in both sides of the four.valve.",
        ],
        front_vents=dict(
            rows=[
                dict(
                    z_above_desk=photo(z, "BO26F", "row", 0.6),
                    holes=n,
                    x0=photo(x0, "BO26F", "first hole", 0.6),
                    x1=photo(x1, "BO26F", "last hole", 0.6),
                )
                for z, n, x0, x1 in ((29.4, 19, 70.0, 160.0), (24.4, 21, 65.0, 165.0), (19.4, 19, 70.0, 160.0))
            ],
            hole_dia=photo(3.0, "BO26F", "same tool as the side walls", 0.3),
            pitch=photo(5.0, "BO26F", "", 0.1),
        ),
    ),
    dict(
        name="MasterSounds Two Valve MK2 (2023), black, silver, red; midnight blue with gold print (15 pieces)",
        measured="hole pattern and meters checked on the bare faceplate and on the straight-on pictures: the same within 0.3 mm; side walls, front wall and keys on the photos of a tester",
        sources=["MSBK", "MSSI", "MSMID", "MSPLATE", "MSVU", "MSXF", "MSHPF", "MSBLUE", "BOLEFT", "BORIGHT", "BOFRONT"],
        same=[
            "all three knobs with their discs",
            "cue keys",
            "VU meters",
            "toggles",
            "vents and mesh",
            "hole pattern",
            "case, side vents (108 holes in each wall), feet",
            "plain front wall with one 6.35 mm phones socket",
            "rear panel with its sockets",
        ],
        differs=[
            "Lettering: narrow capitals (AUX, TRIM, HIGH, MID, LOW, MASTER, XFADE OFF, CH 1, CH 2, LEFT (CUE), RIGHT (MIX), MASTER EQ/ISOLATOR, 2 VALVE PROFESSIONAL DJ MIXER) instead of bold round lower case letters. The rear is printed in the same narrow capitals.",
            "Knob scales: short dashes round every knob instead of solid rings with end dots; the high pass scale is a row of growing dots.",
            "Isolator print: up to +12 instead of +6.",
            "Thin divider lines between the sections, red HPF and red MK2 on the black unit.",
            "RIAA / Line keys: opal white caps like the Split key instead of clear ones; out they stand 5.9 mm (7.0 here), pressed they light red all over.",
            "Crossfader cap: white line instead of red.",
            "Bright faceplate screws on the silver unit, black ones on the others.",
            "Headphone sign printed at the front right of the faceplate.",
            "Level LEDs look yellow amber (+3, +6) and pure green (0 to -25) on its pictures, orange and yellow green on those of the Union Audio units; the LED type may be the same.",
            "Faceplate colours: black, silver grey, red, midnight blue with gold print.",
        ],
        riaa_key_out=photo(5.9, "BOLEFT", "opal cap, not pressed, above the faceplate", 0.4),
        knob_caps="identical: black gloss knob, spun aluminium disc, white line",
    ),
    dict(
        name="Union Audio two.valve signature edition",
        measured="used for all side outlines: its pictures are the largest (up to 5311 px)",
        sources=["SIGTOP", "SIGTOP2", "SIGF", "SIGF2", "SIGL", "SIGL2", "SIGR", "SIGR2", "SIGREAR"],
        same=["knobs, keys, toggles, LEDs, screws, crossfader, sockets, case"],
        differs=[
            "Bronze faceplate (#8b663c to #b18652), grey case front (#474548), wooden cheeks, 245 mm wide in all.",
            "Faders sit 4.0 mm further right (47.61 and 107.82, y 250.3) in a silver ring 36 mm wide.",
            "The valve vents are two wide openings per side instead of seven slots.",
            "Silver ring round the meters, white line on the crossfader cap, blue RIAA / Line light, bright screws at the rear.",
            "Extra 3.5 mm phones socket above the 6.35 mm one.",
            "The meter dial has another print: slanted numbers and the maker badge in place of the word VU; the mask line sits 4.2 mm in front of the window centre (2.9 on the black unit).",
        ],
    ),
]
P.extra["poses"] = dict(
    note="pointer angles ("
    + CLOCK
    + ") of every knob on the two maker pictures of the black unit; assembly.json shows the mixer as it stands on the three-quarter picture (switched on, RIAA / Line keys pressed, needles near the middle), so that the build can be laid over it",
    HERO={k: round(((v["tvf"][0] + 270) % 360) - 180, 1) for k, v in POSE.items()},
    FLAT={k: round(((v["tv"][0] + 270) % 360) - 180, 1) for k, v in POSE.items()},
    crossfader_x=dict(HERO=176.6, FLAT=186.1),
    meter_needles=dict(HERO=[1.3, 1.8], FLAT=[-35.3, -37.2], note="left, right; FLAT shows them at rest"),
)

# ---- checks ---------------------------------------------------------------------------------------------------------------------
P.check("depth of the faceplate (drawing scaled on the published width of 230)", 282.0, 283, "SPEC", 0.6)
P.check("faceplate above the desk, against the 84 mm of the reviews", H, 84, "BONEDO", 3)
P.check(
    "overall height with the fader knobs; the guide prints a round 100 mm for the two.valve and the four.valve",
    H + 18.7,
    100,
    "SPEC",
    5,
)
P.check("meter window, against the 36 mm of the review", 36.2, 36, "BONEDO", 1.5)
P.check("distance of the crossfader screws, against the fader maker's drawing", 209.1 - 144.2, 65, "INNO", 0.5)
P.check("small knob, against the same knob type", 19.8, 19.5, "KNOB_F", 2)
P.check("medium knob, against the same knob type", 26.34, 26.8, "KNOB_D", 2)
P.check("large knob, against the same knob type", 32.8, 33, "KNOB_C", 2)
P.check("nut of the phones socket across flats, against the nut of that type", 12.6, 12.7, "JACKNUT", 2)
P.check("power switch frame height, against that switch type", 21.1, 21.0, "ROCKER", 1)
P.check("cue key bezel, against the drawing of that button type", 17.9, 17.97, "CUEDRW", 1)
P.check("XLR collar, against the data sheet drawing", 22.0, 22.0, "XLRD", 1)

# ---- proof and words -------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{WORK}/flat.json"):
    P.flat_file(
        "FLAT",
        "work/flat.json",
        note="Black gloss knobs on a black plate: the search often locks on the bright rim or a reflection inside the knob, so only part of the pieces is judged within 0.5 mm. On the bronze edition the same knobs lie within 0.2 to 0.6 mm. Screws, LEDs, keys, rings and every printed mark were also read one by one: see the overlays.",
    )
for key, f in (("HERO", "hero"), ("FLAT", "flat"), ("REAR", "rear")):
    if os.path.exists(f"{WORK}/cam-{f}.json"):
        P.camera_file(key, f"work/cam-{f}.json")
P.extra["signature_edition_cameras"] = dict(
    note="cameras of the eight big pictures of the signature edition, solved on its own faceplate marks (test error 0.02 to 0.05 mm). All side outlines of knobs and keys were fitted on them. They are not in cameras of references.json because that edition has other fader places, wooden cheeks and another plate: do not lay the black unit over them",
    cameras={
        key: read(f"cam-{f}.json")
        for key, f in (
            ("SIGTOP", "sigtop"),
            ("SIGF", "sigf"),
            ("SIGF2", "sigf2"),
            ("SIGL", "sigl"),
            ("SIGL2", "sigl2"),
            ("SIGR", "sigr"),
            ("SIGR2", "sigr2"),
            ("SIGREAR", "sigrear"),
        )
        if os.path.exists(f"{WORK}/cam-{f}.json")
    },
)
P.gaps = [
    "Bottom picture: none of this mixer found anywhere (maker, shops, reviews, used units). bonedo reports four large feet and vent holes in the underside of the two.valve; their field is not drawn here because no picture shows it. The elara.6 of the same maker is seen from below (E6UNDER): its base is one plain sheet with the same feet, one field of 8 x 13 holes and a label. The front feet are placed as the maker draws them on the elara.6, 25 mm from the front edge.",
    "Inside picture: none found of this mixer.",
    "The maker's pictures are cut out by hand, 0.3 to 0.5 mm inside the real edge: on the black rear photo the 1.2 mm sheet of the side walls shows only 0.8 mm, and on the main picture the thin strip of the left wall is cut away. So the outline of the case and of the feet stands a few pixels outside those pictures; compare inner edges, sockets, print and knobs instead.",
    "Height: drawing and pictures give 86 mm from the desk to the faceplate; reviews print 84 mm (maker's note: without knobs). The guide's 100 mm with knobs is a round figure; the fader knobs reach 104.7 mm here. The feet look 7.0 to 7.6 mm high on the two rear photos (pressed flat a little, and the lowest edge is lost in the shadow), 8.0 is drawn.",
    "Knobs: maker not printed. The same type is sold as SCI RN-99 F, D, C and TE PKES 60, 90, 120; their published heights (11.5, 15.8, 16 mm) are 0.4 to 1.7 mm less than the 12.4, 16.2 and 17.7 mm measured here from skirt to top on six solved pictures.",
    "Lit colours of the PK and +9 LEDs were read on pictures of the four-channel MasterSounds sister; on Union Audio units only 0 to -25, +3 and +6 are seen lit.",
    "Heights of the pressed Pre and Insert keys: no picture. The pressed Split key was measured on one photo only (3.3 +- 0.4 mm).",
    "RCA and jack sockets stand out 0.5 mm less on the photos than in the drawing; the photo value is used.",
    "The light behind the valve vents: colour seen (red), its place below the sheet is not known.",
    "Pages of reverb and eBay turn the tool away; no listing with pictures of the underside was found by search.",
    "The maker's download page mentions a 3D file of the mixer: not used, as agreed.",
]
P.brief = dict(
    summary="A flat black desktop mixer, 230 x 282 mm: a folded sheet case with vent holes in both side walls, a 2 mm fine-grained black faceplate on top, 22 gloss black scooped knobs with spun aluminium discs, two round VU meters and two seven-slot valve vents.",
    start_from="Nothing measured before shares its shapes. The sister mixers (four.valve, orbit LE, radius) use the same knobs, cue key, meters, toggles, sockets, case and rear panel. The elara.4 mk2 shares toggles, LEDs, split key, crossfader cap, plate screws, side vents, sockets, earth post and feet, but has other (knurled) knobs.",
    new_shapes=[
        "Skirted knob with seven scoops, a white line down one crest and a spun aluminium disc, in three sizes (knob_small, knob_medium, knob_large): full outline and scoop geometry are given.",
        "16 mm metal push button with a cone-shaped bezel and a ring light (cue_key, cue_ring).",
        "Round analogue VU meter: clear cup, pale dial with its whole print list, dark mask, needle (vu_*).",
        "Seven-slot vent with a perforated sheet behind it (vent_slot, vent_mesh).",
        "Tall flat-sided crossfader cap with a line over its top (crossfader_cap).",
        "Black jack socket with a gold bush and no nut (jack_rear).",
        "Folded sheet case: tray, side walls with a six-sided field of 108 holes, shallow rear tray with notched corners (case, case_side, rear_panel).",
        "Wide rubber foot with a recess and a screw (foot).",
    ],
)
P.play = [
    "Aux (one / two): sends the channel to an outside effect; Pre key pressed = before the fader, out = after it.",
    "Trim: input gain. RIAA / Line key: out = turntable, pressed and lit = line.",
    "EQ H, M, L: -20 to +6 dB at 2 kHz, 1 kHz, 150 Hz. HPF: high pass filter, 15 Hz to 1.5 kHz.",
    "X / Y toggle: sends the channel to one side of the crossfader; middle = not on the crossfader.",
    "Level LEDs: channel level from -25 to peak.",
    "Cue: sends the channel to the headphones, ring lights red; each press toggles it.",
    "Large knobs: rotary channel faders, fully left = off, fully right = full level.",
    "Isolator High, Mid, Low: cut a band completely or lift it up to +6 dB, on the whole mix.",
    "Master and Booth: output levels. Phones: headphone level. Add Mix: blends cue and master in the headphones. Split: cue on the left ear, master on the right.",
    "Crossfader blends X and Y; X Fade Contour changes its curve from soft to sharp.",
    "VU meters: level of the mix left and right after the isolator; their light turns from yellow to red when it gets too loud (bonedo: from +6 VU).",
]
if __name__ == "__main__":
    OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ok = P.write(OUT)
    sys.exit(0 if ok else 1)
