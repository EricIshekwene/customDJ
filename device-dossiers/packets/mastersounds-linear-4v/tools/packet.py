"""MasterSounds Linear 4V packet.
Run:  /home/user/envs/measure/bin/python tools/packet.py [out folder]      (needs the private raw folder; see sources.json)

Two photo sets carry the numbers: the maker's straight top picture, laid flat on the plate corners that three solved test photos of
one real unit give together (bundle solution, 0.05 to 0.07 mm), and those test photos themselves. Knobs, keys, meters, toggles, vents
and sockets are the ones of the two.valve of the same builder (packet mastersounds-two-valve-mk2): their side outlines are taken over
from there and were checked on this mixer's own photos.
Places: mm on the faceplate, origin rear-left corner, x right, y toward the player. Heights of pieces count from the faceplate."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
import kit as _kit

ID = "mastersounds-linear-4v"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
WORK = f"{P.raw}/work"
read = lambda name: json.load(open(f"{WORK}/{name}"))

# ---- sources: this mixer and its sister with the same panel ------------------------------------------------------------------------
MAN = "manual/MasterSounds_4V_manual_A5_AW.pdf"
P.source("SPEC", MAN, page=11, title="Linear 4V / Radius 4V operation manual p.11: dimensions and data")
P.source("MCH", MAN, page=5, title="Linear 4V / Radius 4V operation manual p.5: front panel controls, picture and text")
P.source("MCH2", MAN, page=6, title="Linear 4V / Radius 4V operation manual p.6-7: fader, isolator, master controls, crossfader")
P.source("MREAR", MAN, page=8, title="Linear 4V / Radius 4V operation manual p.8: rear panel")
BO = "photo/bonedo_"
P.source(
    "TOP",
    "photo/djworx_Linear-4V-overhead-July-18-V2.jpg",
    title="Maker picture, Linear 4V straight from above, switched on, 2048 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "A0",
    BO + "00_Master_Sounds_Linear_4V.jpg",
    title="bonedo test photo: the whole Linear 4V from the front, 2032 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "A1",
    BO + "01_Master_Sounds_Linear_4V.jpg",
    title="bonedo test photo: Linear 4V low from the front, front wall and phones socket",
    tag="photo",
    tol=0.3,
)
P.source(
    "A7",
    BO + "007_Master_Sounds_Linear_4V.jpg",
    title="bonedo test photo: Linear 4V from the front left, faders and knobs from the side",
    tag="photo",
    tol=0.2,
)
P.source(
    "RE",
    BO + "02_Master_Sounds_Linear_4V.jpg",
    title="bonedo test photo: Linear 4V rear panel, straight, 3.65 px per mm",
    tag="photo",
    tol=0.3,
)
P.source(
    "C4",
    BO + "04_Master_Sounds_Linear_4V.jpg",
    title="bonedo test photo: channel knobs close, switched off",
    tag="photo",
    tol=0.2,
)
P.source(
    "C5",
    BO + "05_Master_Sounds_Linear_4V.jpg",
    title="bonedo test photo: faders, vents and isolator close, switched off",
    tag="photo",
    tol=0.2,
)
P.source(
    "C8",
    BO + "08Neu__Master_Sounds_Linear_4V.jpg",
    title="bonedo test photo: isolator, master knobs and meter close; three slots in the right wall",
    tag="photo",
    tol=0.2,
)
P.source("C9", BO + "09_Master_Sounds_Linear_4V.jpg", title="bonedo test photo: both VU meters close, lit", tag="photo", tol=0.2)
P.source("C11", BO + "11_Master_Sounds_Linear_4V.jpg", title="bonedo test photo: both VU meters lit red in the dark")
P.source(
    "BOXED",
    "photo/googleapis_03_Master_Sounds_Linear_4V.jpg",
    title="bonedo test photo: what is in the box: mixer, power supply with leads, manual",
)
P.source("DESK", "photo/googleapis_10_Master_Sounds_Linear_4V.jpg", title="bonedo test photo: Linear 4V in use")
P.source(
    "FM",
    "photo/factmag_mastersounds-radius-4v.jpg",
    title="Radius 4V (sister with the same case) from the front right: right wall with three slots, phones socket",
    tag="photo",
    tol=0.6,
)
P.source("FMTOP", "photo/factmag_masterosunds-linear-4v.jpg", title="The maker's top picture in FACT magazine, 1280 px")
P.source(
    "RS",
    "photo/pcdn_radius4vrear.jpg",
    title="Maker picture, Radius 4V rear panel (the same panel), straight, 5.02 px per mm",
    tag="photo",
    tol=0.25,
)
P.source(
    "PSUA",
    "photo/djworx_Power-Unit-angled-July-18.jpg",
    title="Maker picture: optional heavy power unit, angled (an accessory, not measured)",
)
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/mastersounds-linear-4v-test/",
    title="bonedo review of the Linear 4V",
    kind="page",
)

# ---- sources of the finished sister packet, for the pieces taken over from it (its pictures were not downloaded again)
P.source(
    "M2TOP",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
    page=8,
    title="[two.valve of the same builder] two.valve / four.valve user guide p.8: top view drawing (a picture inside the pdf, 5.10 px per mm)",
    kind="manual",
)
P.source(
    "REARD",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/Orbit_LE_User_Guide_Issue_1.pdf",
    page=8,
    title="[two.valve of the same builder] orbit LE user guide p.8: rear view drawing, the same rear panel as the two.valve (12.19 px per mm)",
    kind="manual",
)
P.source(
    "LEFX",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/Orbit_LE_fx_User_Guide_Issue_1.pdf",
    page=8,
    title="[two.valve of the same builder] orbit LE fx user guide p.8: top view drawing with the rear parts and the same three knob sizes (12.2 px per mm)",
    kind="manual",
)
P.source(
    "GREAR",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
    page=16,
    title="[two.valve of the same builder] two.valve / four.valve user guide p.16: rear panel connections",
    kind="manual",
)
P.source(
    "GCH",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
    page=10,
    title="[two.valve of the same builder] two.valve / four.valve user guide p.10: channel controls (aux, pre, trim, RIAA/Line)",
    kind="manual",
)
P.source(
    "GCUE",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
    page=12,
    title="[two.valve of the same builder] two.valve / four.valve user guide p.12: cue key, X fader switch, channel fader",
    kind="manual",
)
P.source(
    "GXF",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
    page=14,
    title="[two.valve of the same builder] two.valve / four.valve user guide p.14: crossfader, contour, meters, headphones socket",
    kind="manual",
)
P.source(
    "M2FLAT",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/two_valve.png",
    title="[two.valve of the same builder] Maker picture, black two.valve straight from above, 2048 px",
    kind="photo",
)
P.source(
    "M2HERO",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/two-valve_front34.png",
    title="[two.valve of the same builder] Maker picture, black two.valve, three-quarter view from the front left, 2048 px",
    kind="photo",
)
P.source(
    "M2REAR",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/Two-ValveRear.png",
    title="[two.valve of the same builder] Maker picture, black two.valve, rear panel, 2048 px",
    kind="photo",
)
P.source(
    "SIGTOP",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valvetop.png",
    title="[two.valve of the same builder] Maker picture, signature edition from above, 3832 px",
    kind="photo",
)
P.source(
    "SIGTOP2",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valvetop2.png",
    title="[two.valve of the same builder] Maker picture, signature edition, close view of faders, cue keys and crossfader, 4924 px",
    kind="photo",
)
P.source(
    "SIGF",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valvefront.png",
    title="[two.valve of the same builder] Maker picture, signature edition, front view from above, 4124 px",
    kind="photo",
)
P.source(
    "SIGF2",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valvefront2.png",
    title="[two.valve of the same builder] Maker picture, signature edition, low front view, 4391 px",
    kind="photo",
)
P.source(
    "SIGL",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valveleft.png",
    title="[two.valve of the same builder] Maker picture, signature edition from the left, 4686 px",
    kind="photo",
)
P.source(
    "SIGL2",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valveleft2.png",
    title="[two.valve of the same builder] Maker picture, signature edition from the front left, close, 5112 px",
    kind="photo",
)
P.source(
    "SIGR",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valveright.png",
    title="[two.valve of the same builder] Maker picture, signature edition from the right, 4682 px",
    kind="photo",
)
P.source(
    "SIGR2",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valveright2.png",
    title="[two.valve of the same builder] Maker picture, signature edition from the front right, close, 5311 px",
    kind="photo",
)
P.source(
    "SIGREAR",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signature_two.valve_rear.png",
    title="[two.valve of the same builder] Maker picture, signature edition, rear, 3613 px",
    kind="photo",
)
P.source(
    "THOFF",
    url="https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/21636833.jpg",
    title="[two.valve of the same builder] Shop studio photo, black two.valve from above, switched off, 3000 x 3730 px",
    kind="photo",
)
P.source(
    "THON",
    url="https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/21636818.jpg",
    title="[two.valve of the same builder] Shop studio photo, black two.valve from above, switched on, 3000 x 3643 px",
    kind="photo",
)
P.source(
    "THREAR",
    url="https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/21636823.jpg",
    title="[two.valve of the same builder] Shop studio photo, black two.valve, rear, 3000 px: edge of the sheet, folds and corner cuts",
    kind="photo",
)
P.source(
    "BOLEFT",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/MasterSounds_Two_Valve_MK2_DJ-Mixer_Test/00_MasterSounds_Two_Valve_MK2_DJ-Mixer_Test_Review-72780.jpg",
    title="[two.valve of the same builder] bonedo test photo, MasterSounds unit from the front left, 2032 px: left wall, Split key pressed and lit",
    kind="photo",
)
P.source(
    "BORIGHT",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/MasterSounds_Two_Valve_MK2_DJ-Mixer_Test/07_MasterSounds_Two_Valve_MK2_DJ-Mixer_Test_Review-72789-1024x614.jpg",
    title="[two.valve of the same builder] bonedo test photo, MasterSounds unit from the right: the whole right wall",
    kind="photo",
)
P.source(
    "BO26F",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo/2026/11/06_Union_Audio_Two_Valve_Test.jpg",
    title="[two.valve of the same builder] bonedo test photo, Union Audio unit of 2026, 2032 px: front wall with vent holes and two phones sockets",
    kind="photo",
)
P.source(
    "BOGLOW",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo/2026/11/21_Union_Audio_Two_Valve_Test.jpg",
    title="[two.valve of the same builder] bonedo test photo, Union Audio unit: red light behind the valve vents, +6 LED lit orange, toggles left and right",
    kind="photo",
)
P.source(
    "BOLEDS",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo/2026/11/22_Union_Audio_Two_Valve_Test.jpg",
    title="[two.valve of the same builder] bonedo test photo, Union Audio unit: green LEDs lit, cue key off, crossfader cap with white line",
    kind="photo",
)
P.source(
    "BOMETER",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo/2026/11/04_Union_Audio_Two_Valve_Test.jpg",
    title="[two.valve of the same builder] bonedo test photo, Union Audio unit: both meters lit red",
    kind="photo",
)
P.source(
    "MSHPF",
    url="https://cdn.shopify.com/s/files/1/1886/6073/files/Bk_HPF_Detail.jpg",
    title="[two.valve of the same builder] MasterSounds Two Valve MK2, close: high-pass knob from the side, vent slots, toggle",
    kind="photo",
)
P.source(
    "MSXF",
    url="https://cdn.shopify.com/s/files/1/1886/6073/files/Two_valve_MK2_silver_detail.jpg",
    title="[two.valve of the same builder] MasterSounds Two Valve MK2, close: crossfader cap, slot and screws",
    kind="photo",
)
P.source(
    "MSVU",
    url="https://cdn.shopify.com/s/files/1/1886/6073/files/TWOVALVEBLACK_CLOSE_2.jpg",
    title="[two.valve of the same builder] MasterSounds Two Valve MK2, close: both meters lit, window edge, knobs",
    kind="photo",
)
P.source(
    "MSPLATE",
    url="https://cdn.shopify.com/s/files/1/1886/6073/files/two-valve-mk2-red-faceplate-770036.jpg",
    title="[two.valve of the same builder] MasterSounds Two Valve MK2, bare faceplate: every hole",
    kind="photo",
)
P.source(
    "MSWALL",
    url="https://cdn.shopify.com/s/files/1/1886/6073/articles/seriously-warm-and-wonderfully-mellow-musictechcom-choice-award-for-valve-mk2-1565992.jpg",
    title="[two.valve of the same builder] MasterSounds Two Valve MK2, black and blue: left wall with vent holes, front wall",
    kind="photo",
)
P.source(
    "MS4ANG",
    url="https://s11234.pcdn.co/wp-content/uploads/2023/04/r4v-innofader-black-angle.jpg.optimal.jpg",
    title="[two.valve of the same builder] MasterSounds Four Valve MK2 (sister), front corner close: crossfader cap with white line, phones socket, fader knob from the side",
    kind="photo",
)
P.source(
    "KNOBPIC_F",
    url="https://pro.maplin.co.uk/cdn/shop/files/33d21119-ab8d-4c9f-8101-c12a0cd9c876_1200x1200.jpg",
    title="RN-99F knob on its own, close (type of the small knob)",
    kind="photo",
)
P.source(
    "KNOBPIC_D",
    url="https://pro.maplin.co.uk/cdn/shop/files/4df8ad30-f9d5-402c-acfe-69f02fdecada_621007de-214d-4d7e-8765-5e122bbfe086_1200x1200.jpg",
    title="RN-99D knob on its own, close (type of the isolator knob)",
    kind="photo",
)
P.source(
    "CUEDRW",
    url="https://www.sparkfun.com/media/wysiwyg/SPDTLEDRingPushbutton-Dimensions.png",
    title="Drawing with sizes of a 16 mm ring-lit metal push button: bezel 17.97, thread 15.86, 30.98 long",
    kind="photo",
)
P.source(
    "VUREAL",
    url="https://esbcwoy4ns8.exactdn.com/wp-content/uploads/2025/07/IMG_3761.jpg?strip=all&quality=90&webp=85",
    title="Magnetic Magazine, own photo, Union Audio two.valve: both meters lit, needles at rest, 2048 px",
    kind="photo",
)
P.source(
    "E4R",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/elara.4mk2rear2048.png",
    title="elara.4 mk2 (sister mixer), rear, straight: the same sockets",
    kind="photo",
)
P.source(
    "E4F",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/elara.4mk2front12048.png",
    title="elara.4 mk2 (sister mixer), front: the same crossfader cap and phones sockets",
    kind="photo",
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
    "TOGGLE",
    url="https://raw.githubusercontent.com/nophead/NopSCADlib/master/vitamins/toggles.scad",
    title="[two.valve of the same builder] Sizes of miniature toggle switches (bush 6.1 mm, C&K 7000 type)",
    kind="page",
)
P.source(
    "LEDPDF",
    url="https://www.kingbrightusa.com/images/catalog/SPEC/WP710A10ID.pdf",
    title="[two.valve of the same builder] 3 mm LED data sheet",
    kind="page",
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
top = lambda v, how=None, tol=0.2: photo(v, "TOP", how, tol)  # read on the maker's top picture after it was laid flat
rs = lambda v, how=None, tol=0.25: photo(
    v, "RS+RE", how, tol
)  # rear: read on the sharper sister picture, checked on this mixer's own rear photo
rd = lambda v, how=None, tol=0.15: drw(v, "REARD", how, tol)  # maker's drawing of the same rear parts
flat = lambda v, how=None, tol=0.25: photo(v, "M2FLAT", how, tol)
SIX = "SIGF+SIGF2+SIGL+SIGL2+SIGR+SIGR2"  # six solved photos of the two.valve signature edition: the side outlines of the shared pieces
fit = lambda v, how=None, tol=0.15: photo(v, SIX, how, tol)
CAP3 = "A7+A1+A0+C5"  # the solved photos of this mixer that show the fader caps from the side
own = lambda v, how=None, tol=0.3: photo(v, CAP3, how, tol)
xr = lambda v: round(
    350.0 - (175.0 + (v - 175.0) * 0.9965), 2
)  # rear, x counted from the viewer's left -> x on the top (the flat rear picture is 0.35 % too wide)


def box(x0, y0, x1, y1, src="TOP", tag="photo", tol=0.2, name="word box"):
    return _kit.Shape(
        dict(x0=x0, y0=y0, x1=x1, y1=y1, x=(x0 + x1) / 2, y=(y0 + y1) / 2, w=x1 - x0, h=y1 - y0), src, tag, tol, name
    )


# The marks of the top were first read on a flat picture whose front edge lay 0.6 mm too far to the rear (it had been moved to an assumed screw
# pattern). Laid again on the outline of the plate, at half height of the step to the white ground, with straightened edges, they stand further forward by these amounts:
SHIFT = [
    (0, 0.0),
    (6, 0.02),
    (41, 0.03),
    (80, 0.09),
    (120, 0.17),
    (160, 0.29),
    (194, 0.39),
    (220, 0.47),
    (251, 0.56),
    (282, 0.65),
]
RIGHT = [
    (0, 0.24),
    (6, 0.24),
    (41, 0.21),
    (80, 0.17),
    (120, 0.13),
    (160, 0.08),
    (194, 0.05),
    (220, 0.03),
    (251, 0.0),
    (282, 0.0),
]  # added right of the channels: the first picture was turned a little


def table(t, y):
    y = min(max(float(y), 0.0), 282.0)
    (a, p), (b, q) = next((u, v) for u, v in zip(t, t[1:]) if y <= v[0])
    return p + (q - p) * (y - a) / (b - a)


def dy(y, x=0.0):
    return round(table(SHIFT, y) + (table(RIGHT, y) if float(x) > 245 else 0.0), 2)


def yt(y, x=0.0):
    """first reading of a y on the top -> y on the plate outline; tag, source and tolerance stay"""
    v = round(float(y) + dy(y, x), 2)
    return v if not isinstance(y, _kit.Num) else photo(v, y.src, y.how, y.tol) if y.c == "photo" else est(v, y.how, y.tol)


class Top:
    """puts, places and prints on the top face with their y moved by yt()"""

    def put(s, part, id, at, section, name, **kw):
        if "slot" in kw:
            c = dict(kw["slot"])
            step = dy(at[1], at[0]) if "d" in kw else None  # a vent slot keeps its length
            kw["slot"] = {
                k: (round(v + step, 2) if step is not None else yt(v, at[0])) if k in ("y", "y0", "y1") else v
                for k, v in c.items()
            }
        return P.put(part, id, (at[0], yt(at[1], at[0])), section, name, **kw)

    def place(s, part, id, x, y, z=0.0, **kw):
        return P.place(part, id, x, yt(y, x), z, **kw)

    def print(s, kind, rect, src, face="top", **kw):
        if face != "top":
            return P.print(kind, rect, src, face=face, **kw)
        if "points" in kw or "outline" in kw:
            k = "points" if "points" in kw else "outline"
            was = kw[k]
            kw[k] = [[x, yt(y, x)] for x, y in kw[k]]
            a, b = min(q[1] for q in kw[k]) - (min(q[1] for q in was) - rect[1]), max(q[1] for q in kw[k]) + (
                rect[3] - max(q[1] for q in was)
            )
            a, b = round(a, 2), round(b, 2)
        else:
            step = dy(kw["centre"][1] if "centre" in kw else (rect[1] + rect[3]) / 2, (rect[0] + rect[2]) / 2)
            a, b = round(rect[1] + step, 2), round(rect[3] + step, 2)
            if "centre" in kw:
                kw["centre"] = [kw["centre"][0], round(kw["centre"][1] + step, 2)]
        P.print(kind, [rect[0], a, rect[2], b], src, **kw)

    def text(s, text, b, face="top", **kw):
        if face != "top":
            return P.text(text, b, face=face, **kw)
        step = dy((float(b.y0) + float(b.y1)) / 2, b.x)
        d = dict(b.d, y0=round(b.d["y0"] + step, 2), y1=round(b.d["y1"] + step, 2), y=round(b.d["y"] + step, 3))
        P.text(text, _kit.Shape(d, b.src, b.tag, b.tol, b.name), **kw)

    def brand(s, rect, src, what, face="top", **kw):
        if face != "top":
            return P.brand(rect, src, what, face=face, **kw)
        step = dy((rect[1] + rect[3]) / 2, rect[0])
        P.brand([rect[0], round(rect[1] + step, 2), rect[2], round(rect[3] + step, 2)], src, what, **kw)


Q = Top()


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
W = pub(350, "SPEC")
D = pub(282, "SPEC", "the outline on the straight top picture gives 282.0")
PLATE = photo(
    1.7,
    "RS+RE+A1",
    "edge of the faceplate: 1.75 and 1.6 on the sister's rear picture, 1.5 on the own one, 1.65 from the front",
    0.2,
)
CASE = photo(76.3, "RS+RE", "case below the faceplate: top of the plate to the lower edge is 78.0 on both rear pictures", 0.4)
FOOT = photo(5.2, "RE", "foot under the case, corrected for its place behind the rear wall (camera solved on eleven points)", 1.0)
H = PLATE + CASE + FOOT
P.identity = dict(
    brand="MasterSounds",
    model="Linear 4V",
    maker="Union Audio, England, for MasterSounds",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=tp(2018, "BONEDO", "launched with the Radius 4V in summer 2018"),
    status="discontinued; followed by the Four Valve MK2",
    measured_version="black Linear 4V: the maker's top picture and the test unit of bonedo (rear label L4V 0002 B)",
    naming='Show as "in the style of a 4-channel valve club mixer with line faders"; never as the maker\'s product.',
    colours=["black"],
)
FEET = [(25.4, 25.0), (324.6, 25.0), (25.4, 257.0), (324.6, 257.0)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.7, "TOP", "corner of the faceplate", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(80, "SPEC", "printed as 80 mm; it fits the case alone (78.0), not the case on its feet"),
        weight_kg=pub(4.75, "SPEC"),
        packed_mm="460 x 360 x 180",
        packed_weight_kg=pub(6.3, "SPEC"),
    ),
    measured=dict(
        faceplate_mm=PLATE,
        case_mm=CASE,
        overall_height_with_medium_knobs_mm=H + fit(16.97, "top of the isolator knobs"),
        front_socket_stands_out_mm=photo(7.6, "M2HERO", "mouth of the phones socket", 0.3),
        rear_sockets_stand_out_mm=drw(7.55, "LEFX", "earth posts", 0.5),
    ),
    feet=dict(
        count=4,
        diameter_mm=35,
        centres_mm=[list(f) for f in FEET],
        note="count and diameter from the bonedo test (four feet, screwed on, 35 mm); the rear pair is seen from behind; the front pair is on no picture: placed as far from the front edge as the rear pair stands from the rear",
    ),
    engine=dict(
        body_color="#232224",
        face_color="#232224",
        top_color="#1f1e21",
        legend_color="#eceef2",
        legend_dim_color="#eceef2",
        top_roughness=0.62,
        top_metalness=0.0,
        body_roughness=0.55,
        top_plate_mm=1.7,
        top_plate_color="#1f1e21",
    ),
)
P.materials = [
    dict(
        part="faceplate",
        material="metal sheet, 1.7 mm (aluminium on the later MK2; not stated here)",
        finish="black powder coat with a fine grain, white print",
        color="#1f1e21",
        src="TOP+C5",
    ),
    dict(
        part="case",
        material="folded sheet metal, about 1.2 mm",
        finish="fine matt black coat; looks dark grey under a studio lamp",
        color="#232224",
        src="A1+FM",
    ),
    dict(
        part="knobs",
        material="phenolic plastic, high gloss black, spun aluminium inlay",
        finish="gloss",
        color="#0e0e10",
        src="KNOBSCI+C4",
    ),
    dict(
        part="channel fader caps",
        material="soft-touch plastic or rubber",
        finish="matt dark grey, white line",
        color="#3b3b3f",
        src="A7+C5",
    ),
]
P.specs = dict(
    power="external supply, 90 to 265 V AC in; the panel prints DC 18-19V 30W MAX",
    valves="one per channel, four in all",
    weight_kg=pub(4.75, "SPEC"),
    packed="460 x 360 x 180 mm, 6.3 kg",
    eq="100 Hz, 1 kHz, 5 kHz, -20 / +6 dB",
    isolator="crossovers at 350 Hz and 3.5 kHz, off to +12 dB",
    channel_faders="TKD line faders (bonedo, from the maker), 60 mm travel measured",
    crossfader="Penny & Giles",
)
P.io = [
    dict(panel="rear", what="MASTER OUT, XLR male", count=2),
    dict(panel="rear", what="AUX RETURN / INSERT, 6.35 mm", count=2),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm", count=2),
    dict(panel="rear", what="AUX OUT, 6.35 mm", count=2),
    dict(panel="rear", what="PHONO and LINE in for four channels, RCA", count=16),
    dict(panel="rear", what="RECORD OUT, RCA", count=2),
    dict(panel="rear", what="MIC in, XLR female", count=2),
    dict(panel="rear", what="DC inlet, 18-19 V", count=1),
    dict(panel="rear", what="earth posts", count=2),
    dict(panel="front", what="phones, 6.35 mm", count=1),
]

# ---- case pieces -----------------------------------------------------------------------------------------------------------
Wf, Df, Hf, Zf = float(W), float(D), float(H), float(FOOT)
ZT = Hf - float(PLATE)
T, YE = 1.2, Df - 2.4
ZW = round(ZT - 0.3, 2)  # top of the walls, 0.3 mm below the faceplate
ZS = round(Hf - 4.6, 2)  # lower end of the relief slots
SLOT_X, SLOT_Y = (10.3, 339.1), 11.0
SIDE_ROWS = [-15.7, -21.7, -27.8]  # the three long slots, down from the top face
SY0, SY1, SW = 41.2, 107.7, 2.0
u_outside = [[0.0, ZW]] + arc_pts(2.4, Zf + 2.4, 2.4, 180, 270) + arc_pts(Wf - 2.4, Zf + 2.4, 2.4, -90, 0) + [[Wf, ZW]]
u_inside = [[Wf - T, ZW]] + arc_pts(Wf - 2.4, Zf + 2.4, 1.2, 0, -90) + arc_pts(2.4, Zf + 2.4, 1.2, 270, 180) + [[T, ZW]]
CUTW, CUTH = 2.35, 2.7
z1, z2 = round(Zf + CUTH, 2), round(Zf + 2.4, 2)
sl, sr = SLOT_X
front_sheet = (
    [[0.0, z1], [CUTW, z1], [CUTW, z2], [Wf - CUTW, z2], [Wf - CUTW, z1], [Wf, z1]]
    + arc_pts(Wf - 1.4, ZW - 1.4, 1.4, 0, 90)
    + [
        [sr + 0.5, ZW],
        [sr + 0.5, ZS],
        [sr - 0.5, ZS],
        [sr - 0.5, ZW - 2.4],
        [sl + 0.5, ZW - 2.4],
        [sl + 0.5, ZS],
        [sl - 0.5, ZS],
        [sl - 0.5, ZW],
    ]
    + arc_pts(1.4, ZW - 1.4, 1.4, 90, 180)
)
P.part(
    "case",
    "Case tray: base, front wall and folds",
    "chassis",
    dict(w=W, d=D, h=CASE),
    dims=dict(
        sheet=est(T, "same folding as the two.valve case (0.9 to 1.3 measured there)", 0.3),
        lower_edge_outer_r=photo(2.5, "RS", "fold between base and side walls, seen from behind", 0.4),
        lower_edge_inner_r=est(1.3, "outer radius less the sheet", 0.3),
        upper_fold_r=photo(2.4, "A1+BORIGHT", "bright line along the upper edge of the front wall", 0.6),
        upper_fold_depth=est(11.5, "the faceplate screws stand 6 mm from the edge, in the middle of the folded strip", 2),
        gap_under_faceplate=photo(0.3, "A1", "dark line between faceplate and case", 0.2),
        front_corner_joint_w=est(
            1.2, "open dark joint between the end of a side wall and the front wall, seen on the two.valve", 0.5
        ),
        front_lower_corner_cut_w=est(CUTW, "both lower front corners are cut; size from the two.valve", 0.8),
        front_lower_corner_cut_h=photo(2.7, "A1", "lower right front corner: the wall edge ends 2 mm above the lower fold", 0.8),
        relief_slot_w=photo(1.0, "A1", "small slots beside the folds", 0.2),
        relief_slot_h=photo(3.0, "A1", "z -1.5 to -4.5 below the top face", 0.3),
        front_slot_x_left=photo(sl, "A1", "slot centre", 0.3),
        front_slot_x_right=photo(sr, "A1", "slot centre", 0.3),
        inside_w=est(347.6, "350 less two sheets", 0.6),
        inside_d=est(279.4, "from the rear panel to the front wall", 0.8),
        inside_h=est(74.8, "from the base to the folds", 0.6),
        front_socket_hole_dia=est(9.6, "hole for a 9.5 mm threaded bush", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="x from the left edge, z from the desk",
        seen_from_front=front_sheet,
        seen_from_behind=u_outside + u_inside,
        c="photo",
        src="A1+RS+RE",
        tol=0.5,
    ),
    look=dict(type="chassis"),
    material="painted sheet metal (steel or aluminium is not stated)",
    colour="#232224",
    finish="fine matt black coat, smoother than the faceplate",
    detail=[
        "One folded sheet: base, front wall and both side walls. The side walls are listed as a piece of their own (case_side) because of their slots.",
        "The faceplate lies on top and covers the case to its outer edge; a thin dark gap runs round under it.",
        "The upper edge of the front wall is folded inward (r 2.4), so a soft highlight runs along under the faceplate; the fold ends at two small slots, 1 mm wide, near the corners.",
        "The lower front corners are cut: there the wall ends sharp and a little higher.",
        "The front wall is plain: only the phones socket, no printing, no vents.",
        "The rear is open; the rear panel is a folded sheet of its own that closes it.",
    ],
    refs=[
        ("A1", "front wall, gap, slots, cut lower corners"),
        ("FM", "front wall and right wall of the sister with the same case"),
        ("RS", "case outline from behind"),
        ("RE", "the same on this mixer"),
        ("M2HERO", "same folding on the two.valve"),
        ("BORIGHT", "joint between side wall and front wall on the two.valve"),
    ],
    build=[
        "Base 1.2 mm with lower folds r 2.5 outside, 1.3 inside.",
        "Front wall from its outline, 1.2 mm thick, lower and upper fold between the cuts.",
        "Two case_side pieces, the right one mirrored.",
        "Keep the slots, the cut corners and the 0.3 mm dark gap under the faceplate: they make it look real.",
    ],
    unknown=["underside: no picture found; vents or a label there are not known", "metal and true sheet thickness", "inside"],
)
P.part(
    "case_side",
    "Case side wall with three long vent slots (left; the right one is its mirror image)",
    "panel",
    dict(
        w=est(YE, "from the rear edge to the open joint at the front, as on the two.valve", 0.8),
        d=photo(round(ZW - Zf - 2.4, 2), "RS+RE", "from the lower fold to the gap under the faceplate", 0.5),
        hgt=photo(round(ZW - Zf - 2.4, 2), "RS+RE", "from the lower fold to the gap under the faceplate", 0.5),
        h=est(T, "sheet", 0.3),
    ),
    dims=dict(
        vent_slot_count=photo(3, "FM+C8", "counted on both pictures", 0),
        vent_slot_w=photo(SW, "C8", "1.8 to 2.0 on the test photo", 0.3),
        vent_slot_len=photo(round(SY1 - SY0, 1), "FM", "y 41.2 to 107.7", 1.2),
        vent_slot_pitch=photo(6.05, "C8+FM", "slot to slot", 0.3),
        vent_first_below_top=photo(-SIDE_ROWS[0], "C8+FM", "upper slot, centre", 0.6),
        relief_slot_y=est(SLOT_Y, "as on the two.valve", 0.8),
        screw_hole_dia=est(5.6, "countersunk head sits flush in it", 0.4),
        screw_y=est(6.2, "as on the two.valve", 0.8),
    ),
    look=dict(type="panel"),
    material="painted sheet metal, one sheet with the base",
    colour="#232224",
    finish="fine matt black coat",
    detail=[
        "Three straight slots with round ends, 2 mm wide, 66 mm long, 6 mm apart; middle lines 15.7, 21.7 and 27.8 mm below the top face. They lie in the rear half of the wall.",
        "Seen on the right wall: on this mixer's own test photo (part of it) and on the whole right wall of the Radius 4V. The left wall is on no picture; it is drawn as the mirror image, as on every other mixer of this builder.",
        "Two flush countersunk screws near the rear edge hold the folded sides of the rear panel on the two.valve; here they are taken over.",
    ],
    refs=[
        ("FM", "right wall with all three slots"),
        ("C8", "right wall of this mixer, part of the slots"),
        ("BORIGHT", "right wall of the two.valve: screws and joint"),
    ],
    build=[
        "Flat sheet with three slots and two screw holes, open relief slot, upper fold in front of it.",
        "Mirror it for the right side.",
    ],
    unknown=["left wall: no picture", "rear end of the side walls with their screws: no picture of this mixer"],
)
P.part(
    "top_cover",
    "Faceplate (top cover)",
    "plate",
    dict(w=W, d=D, h=PLATE),
    dims=dict(
        corner_r=photo(1.7, "TOP", "corners of the faceplate", 0.4),
        edge_round=photo(0.5, "A1+FM", "upper edge all round; it makes the thin bright line along the edge", 0.3),
        plate_screw_hole_dia=top(5.95, "dark ring round the screw heads", 0.2),
        pot_hole_dia=photo(7.2, "MSPLATE", "holes for the knobs, on the bare plate of the two.valve MK2", 0.3),
        fader_slot_w=top(3.1, "four channel fader slots and the crossfader slot", 0.15),
        fader_slot_len=top(69.7, "y 192.1 to 261.8", 0.3),
    ),
    look=dict(type="plate"),
    material="metal, aluminium on the later version",
    colour="#1f1e21",
    finish="matt black powder coat with a fine grain (grain size about 0.3 mm), white print",
    detail=[
        "Flat plate, no folds, held by twelve black countersunk Torx screws that sit flush.",
        "Every opening is given with its control in assembly.json.",
        "Fader slots have straight ends with small corner radii.",
    ],
    refs=[
        ("TOP", "outline and every opening"),
        ("C5", "finish, printing, slots close"),
        ("A0", "whole plate"),
        ("MCH", "manual: names of all controls"),
    ],
    build=[
        "Flat 1.7 mm plate with 1.7 mm corner radius, upper edge rounded 0.5 mm.",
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
        w=rs(345.6, "opening of the case: 2.2 mm from both edges", 0.4),
        d=rs(73.6, "z 2.2 mm above the lower edge to the faceplate", 0.4),
        hgt=rs(73.6, "2.2 mm above the lower edge to the faceplate", 0.4),
        h=est(T, "same sheet as the case", 0.3),
    ),
    dims=dict(
        corner_cut_w=rs(2.1, "all four corners are notched", 0.4),
        corner_cut_h=rs(4.6, "all four corners are notched", 0.6),
        edge_bend_r=photo(1.75, "SIGREAR+THREAR", "all four edges are folded into the case", 0.4),
        fold_depth=est(11.0, "as on the two.valve", 2),
        sunk=est(0.2, "face behind the rear edge of the faceplate", 0.4),
    ),
    look=dict(type="panel"),
    material="painted sheet metal",
    colour="#29282b",
    finish="black coat with a fine grain, white print",
    detail=[
        "Its face lies flush with the rear edge of the faceplate.",
        "A fine dark joint runs round it; the four corners are cut out, there one looks into the dark case.",
        "Held by five Torx pan screws of its own (panel_screw); the four XLR sockets add eight more.",
        "The parts sit in the pattern of the builder's drawing for the orbit LE and the two.valve, moved and repeated for four channels: places agree with that drawing within 0.4 mm.",
    ],
    refs=[
        ("RS", "sharpest straight picture, sister with the same panel"),
        ("RE", "this mixer's own panel"),
        ("REARD", "drawing of the same parts"),
        ("MREAR", "manual page"),
        ("THREAR", "folds and corner cuts on the two.valve"),
    ],
    build=[
        "Flat sheet with cut corners, all four edges folded 11 mm into the case with a 1.75 mm outer radius.",
        "Cut the holes: RCA 10.2, jacks 10.6, XLR male 22.4, XLR female 22.4 with a bay for the latch, keys 6.0, power switch and DC inlet as their frames.",
        "Print the white words.",
    ],
    unknown=["how deep the folded edges go"],
)
P.part(
    "foot",
    "Rubber foot, screwed on",
    "foot",
    dict(dia=tp(35, "BONEDO", "35 mm; 32 +-2 on the hand-cut rear photo", 2), h=FOOT),
    dims=dict(
        lower_edge_h=photo(1.8, "RE", "height of the sloped lower edge", 0.6),
        lower_edge_w=photo(1.8, "RE", "its width", 0.6),
        screw_recess_dia=est(12.0, "recess for the screw, usual for this kind of foot", 4),
        screw_recess_depth=est(3.0, "usual", 1.5),
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, 3.0], [6.0, 3.0], [6.0, 0.0], [15.7, 0.0], [17.5, 1.8], [17.5, round(Zf, 2)], [0, round(Zf, 2)]],
        base="the desk",
        c="photo",
        src="RE",
        tol=1.0,
    ),
    look=dict(type="foot"),
    material="black rubber",
    colour="#141415",
    finish="matt",
    detail=[
        "Wide and flat with straight sides and a sloped lower edge: so they look on this mixer's own rear photo.",
        "bonedo: four feet, firmly screwed on, 35 mm across.",
        "The Radius 4V on the maker's rear picture stands on other, rounder and higher feet: 38 mm across, about 7.5 mm high, like the two.valve.",
    ],
    refs=[("RE", "both rear feet"), ("BONEDO", "count and diameter"), ("RS", "the other foot type on the sister")],
    build=["Revolve the profile."],
    unknown=["underside of the foot", "its true height: only 4 mm show below the case in the photo, 5.2 after correction"],
)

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
        "Twelve hold the faceplate, two each channel fader, two the crossfader, two sit in each side wall near the rear edge (heads there 5.5 +- 0.5 mm on the photos).",
        "The heads sit flush in countersunk holes; a thin dark ring shows round them.",
        "The flat heads mirror a lamp: on the main picture the two at the front left shine white, the others stay dark.",
        "The silver MasterSounds unit has bright screws.",
    ],
    standard="screw_countersunk_torx_iso14581",
    refs=[
        ("M2FLAT", "from above"),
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
        "Five on the rear, between the phono sockets. The four small screws of the XLR sockets are another kind (xlr_screw)."
    ],
    standard="screw_pan_torx_iso14583",
    refs=[
        ("REARD", "places and diameter"),
        ("M2REAR", "black heads on the black two.valve"),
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
        dia=photo(4.75, "M2REAR+SIGREAR", "head; the same on all eight screws of both units", 0.12),
        h=est(1.9, "usual for a head of this size", 0.4),
    ),
    dims=dict(
        cross_over_arms=photo(2.8, "M2REAR+SIGREAR", "tip to tip", 0.2),
        cross_arm_w=photo(0.65, "M2REAR+SIGREAR", "one arm", 0.15),
        cross_core_dia=photo(1.9, "M2REAR+SIGREAR", "the wide middle between the arms", 0.2),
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
    refs=[("SIGREAR", "all four close, lines between the arms"), ("M2REAR", "on the black two.valve"), ("REARD", "places")],
    build=["Revolve the head, cut the cross 1.2 mm deep, score four thin lines between the arms."],
)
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
        ("M2TOP", "places and lengths"),
        ("M2FLAT", "slots with the mesh behind"),
        ("MSHPF", "slots close, from the side"),
        ("MSPLATE", "slots in the bare plate"),
    ],
    build=["Cut slots with round ends (r 1.05) through the faceplate; the mesh shows through."],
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
            range_deg=drw(296, "M2TOP", "end dots of the printed ring", 5),
            centre_click="EQ knobs have a middle mark; a detent is not stated",
        ),
        mount="set screw on a 6 mm shaft",
        refs=[
            ("SIGL2", "side, scoops and white line close"),
            ("SIGF2", "low front view"),
            ("M2HERO", "on the black two.valve"),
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
    "25 on the mixer: aux, trim and three EQ bands on four channels, Master, Booth, Phones, Contour, Add Mix. On this mixer their discs were triangulated 14.8 to 15.3 mm above the plate.",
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
    refs=[("SIGL2", "side of the key"), ("M2FLAT", "from above"), ("GCH", "what it does"), ("THOFF", "from above, second photo")],
    build=["Revolve the profile."],
    unknown=["height when pressed"],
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
        ("M2FLAT", "from above, off"),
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
    refs=[("SIGTOP2", "lit ring close"), ("M2FLAT", "ring when off"), ("THON", "lit on the black two.valve")],
    build=["Flat ring, 1.3 mm wide, emissive red when cue is on."],
)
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
        ("M2FLAT", "from above, notch on the right"),
        ("TOGGLE", "sizes of the type"),
        ("GCUE", "what it does"),
    ],
    build=[
        "Bush: tube 6.1 / 3.9 mm, level with the plate, with a small notch at the right.",
        "Lever: 2.6 mm rod with a round tip.",
    ],
)
LED_COL = dict(
    red=("#e0263f", "PK, +9 and +6", "TOP", "crimson on the maker's top picture (channel 2 with all ten lit)"),
    orange=("#f0351c", "+3", "TOP", "orange red on the maker's top picture"),
    green=("#b5b40f", "0 to -25", "TOP", "yellow green on the maker's top picture"),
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
        refs=[(k, "lit") for k in lit_src.split("+")] + [("M2FLAT", "off, from above"), ("LEDPDF", "3 mm LED")],
        build=["Flat round lens level with the plate, thin dark gap round it."],
        unknown=["lit colour on a Union Audio unit: no picture shows this one lit there"] if c in ("red", "orange") else [],
    )

# ---- meters ----------------------------------------------------------------------------------------------------------------
# The dial lies 7.55 mm below the faceplate: found by laying it flat from seven solved pictures, they agree only at this depth. The
# straight-on picture sees it from a point 1217 mm above (107.3, 291.9), so every reading on it is moved to its true place here.
# On this mixer the same dial sits 1.44 mm further to the rear in its window (sixteen marks compared, spread 0.08 mm): VC carries that move.
VC, SEEN_FROM, D_DIAL, D_NEEDLE, D_MASK = (150.02, 31.99), (107.3, 291.9, 1217.0), 7.55, 6.05, 3.1
r2 = lambda x, y, d=D_DIAL: [
    round(SEEN_FROM[i] + (v - SEEN_FROM[i]) * (1 + d / SEEN_FROM[2]) - VC[i], 2) for i, v in ((0, x), (1, y))
]
DIAL = dict(
    origin="centre of the window, x right, y toward the player, mm; print read on the black two.valve, moved to its place in this mixer (left meter), corrected for the depth of the dial",
    card=dict(top_edge_y=-17.0, mask_edge_y=3.37, color="#d6d1a6", color_lit="#dcd1b1"),
    scale_arc=dict(
        centre=[-0.17, 18.73],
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
            [-9.75, -4.44],
            [-8.7, -4.89],
            [-7.17, -5.35],
            [-5.74, -5.69],
            [-3.91, -6.04],
            [-2.3, -6.2],
            [-0.85, -6.3],
            [0.61, -6.26],
            [1.82, -6.22],
            [2.81, -6.08],
            [4.19, -5.87],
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
    brand_zone=dict(
        rects=[[-6.1, -16.3, 5.0, -12.1], [-7.9, -0.1, 6.8, 1.6]],
        note="maker script above the scale and builder name with its sign below the word VU: leave blank",
    ),
)
deep = lambda v, how=None, tol=0.25: photo(
    v, "SIGTOP+" + SIX + "+M2FLAT", how, tol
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
        src="M2FLAT+MSVU+" + SIX,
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
        ("M2FLAT", "both windows from above"),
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
        mask_line_from_centre=photo(3.37, "TOP", "lower edge of the visible field; 2.9 on the black two.valve", 0.2),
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
        "All ticks, numbers and the arc are listed under printed, measured from the window centre on the left meter; in the right window the whole dial sits 0.1 mm further left and 0.1 mm further back.",
        "MasterSounds pictures show a warmer, more orange light. The signature edition has another print: slanted numbers and the maker badge instead of VU.",
    ],
    refs=[
        ("M2FLAT", "dial from above, off"),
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
        d=photo(13.63, "TOP", "from the mask line to the inside of the clear wall", 0.3),
        h=est(2.5, "covers the needle bearing and leaves room for the needle below it", 0.8),
    ),
    dims=dict(
        round_edge_r=flat(17.0, "follows the inside of the clear housing", 0.2),
        mask_line_from_centre=photo(3.37, "TOP", "straight rear edge; 2.9 on the black two.valve", 0.2),
        top_below_faceplate=deep(3.1, "upper face", 0.2),
    ),
    look=dict(type="mask"),
    material="dark plastic",
    colour="#545254",
    finish="satin dark grey; looks black when the dial is lit",
    detail=["A circle segment: straight rear edge, round front edge."],
    refs=[
        ("M2FLAT", "dark lower part of both meters"),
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
        pivot_from_centre_y=photo(
            8.66,
            "TOP",
            "1.44 less than on the two.valve, like the whole dial; where the line of the needle at rest crosses the middle line of the scale, hidden by the mask; the scale ticks aim at 11 to 12",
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
    refs=[("M2FLAT", "at rest"), ("THON", "near the middle"), ("MSVU", "close"), ("SIGR", "height above the dial")],
    build=["Thin strip turning round the pivot."],
)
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
            line_color="#f4f4f6",
        )
    ),
    dims=dict(
        underside_above_faceplate=fit(3.0, "gap under the cap", 0.25),
        top_w=fit(6.0, "flat top, edges rounded 0.5", 0.2),
        top_d=fit(19.1, "top, front to rear", 0.2),
        stripe_w=flat(1.2, "white line along the middle of the top, over both ends and down", 0.2),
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
    finish="satin black, white line",
    detail=[
        "All four sides are flat and lean inward.",
        "The line is set into the middle, crosses the top from front to rear and runs down both ends.",
        "Triangulated on this mixer: top edge 16.5 +-0.5 mm above the plate, top 18.0 mm deep between its rounded ends.",
    ],
    motion=dict(
        kind="slide", axis="x", travel_mm=pub(41, "INNO", "the drawn slot is 52 mm long and leaves about 41 for the cap stem")
    ),
    mount="pushed on an 8 mm wide stem",
    refs=[
        ("SIGF2", "side outline"),
        ("SIGR2", "end outline"),
        ("SIGTOP2", "cap at an angle"),
        ("M2FLAT", "the line, from above"),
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
    "phones_jack",
    "Phones socket, 6.35 mm, with hex nut",
    "socket",
    dict(
        dia=photo(14.5, "SIGF2+M2HERO", "nut, across the corners", 0.3),
        protrude=photo(7.6, "M2HERO", "mouth of the socket in front of the wall; 6.46 on the signature edition", 0.2),
    ),
    dims=dict(
        nut_across_flats=photo(12.6, "SIGF2", "nut", 0.2),
        nut_h=photo(2.4, "SIGF2+M2HERO", "nut", 0.2),
        nut_front_from_wall=photo(3.0, "M2HERO", "front face of the nut", 0.2),
        washer_dia=photo(14.2, "M2HERO", "round washer or flange between nut and wall", 0.4),
        washer_h=photo(0.6, "M2HERO", "thin", 0.2),
        nut_turned_deg=photo(
            -18,
            "M2HERO",
            "seen from the front, from the position with corners at 3 and 9 o'clock; it is what the last turn of the spanner left, -10 on the signature edition",
            3,
        ),
        barrel_dia=photo(9.0, "SIGF2", "threaded barrel", 0.3),
        mouth_rim_dia=photo(8.2, "M2HERO+SIGF2", "smooth end ring", 0.3),
        bore_dia=photo(6.7, "M2HERO+SIGF2", "plug hole", 0.2),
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
        src="M2HERO+SIGF2",
        tol=0.25,
    ),
    look=dict(type="socket", style="jack_6_35_hex"),
    material="nickel plated brass",
    colour="#b9b5ad",
    finish="bright nickel, slightly warm",
    detail=[
        "Hex nut, 2.4 mm thick, front corners chamfered, on a thin round washer; the fine 3/8-32 thread shows on the barrel for 3 mm, then a smooth ring.",
        "How far it stands out differs from unit to unit: 7.6 mm on the black two.valve, 6.5 on the signature edition.",
        "Later units and the signature edition have a 3.5 mm socket above it (piece phones_jack_35).",
    ],
    standard="jack_6_35_enclosed_switchcraft_hidjax",
    refs=[
        ("M2HERO", "on the black two.valve"),
        ("SIGF2", "socket close"),
        ("BO26F", "both sockets of a 2026 unit close"),
        ("THOFF", "from above, it stands out at the front"),
        ("HIDJAX", "data sheet of the type"),
        ("GXF", "what it is for"),
    ],
    build=[
        "Washer 14.2 mm, 0.6 thick.",
        "Hexagon 12.6 mm across flats, 2.4 thick, front corners chamfered.",
        "Barrel with fine thread (pitch 0.8 mm), end ring, dark bore.",
    ],
)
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
        ("M2REAR", "on the black two.valve"),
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
    dict(
        dia=rd(8.3, "gold shell", 0.1), protrude=photo(6.55, "M2REAR+SIGREAR", "shell in front of the panel; 7.04 is drawn", 0.4)
    ),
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
        src="REARD+M2REAR",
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
        ("M2REAR", "on the black two.valve"),
        ("SIGREAR", "close"),
        ("RCAJ", "data sheet of the type"),
        ("E4R", "same sockets on the elara.4 mk2"),
    ],
    build=["Revolve the shell, add the black insulator with the contact hole, black collar ring round the foot."],
)
P.part(
    "jack_rear",
    "6.35 mm jack socket, black collar, nickel bush",
    "socket",
    dict(
        dia=rd(10.39, "black collar", 0.1),
        protrude=photo(2.0, "M2REAR+SIGREAR", "collar in front of the panel; 2.55 is drawn", 0.4),
    ),
    dims=dict(
        recess_dia=rd(10.6, "round hole in the panel", 0.15),
        bush_dia=rd(9.01, "nickel bush inside the collar", 0.1),
        mouth_step_dia=rd(7.91, "step in the nickel bush", 0.15),
        bore_dia=rd(6.43, "plug hole", 0.1),
    ),
    profile=dict(
        kind="revolve",
        what="collar and bush, heights count outward from the panel",
        rz=[[5.2, 0], [5.2, 1.75], [5.0, 2.0], [4.55, 2.0], [4.5, 1.9], [3.95, 1.75], [3.22, 1.2], [3.2, 0.1], [0, 0.1]],
        base="rear panel",
        c="drw",
        src="REARD+M2REAR",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_6_35 nickel"),
    material="black plastic collar, nickel plated bush",
    colour="#2c2c2e collar, #c9c5b8 bush",
    finish="satin black collar, polished nickel bush (gold on the two.valve)",
    detail=[
        "No nut: a black collar with a nickel bush inside; contact springs show in the hole.",
        "The two Aux Return sockets are drawn 1 mm further out than the others.",
    ],
    refs=[
        ("RE", "nickel bush on this mixer"),
        ("RS", "the same on the sister"),
        ("REARD", "circles of all six"),
        ("SIGREAR", "close: gold bush there and springs"),
        ("M2REAR", "on the black two.valve"),
        ("E4R", "same sockets on the elara.4 mk2"),
    ],
    build=[
        "Black ring 10.4 / 9.0 mm with a rounded edge.",
        "Nickel bush with two steps down to 6.43 mm, dark inside, a bright spring on one side.",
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
        ("M2REAR", "on the black two.valve"),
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
        w=photo(11.1, "M2REAR+SIGREAR", "square face; 11.4 is drawn", 0.15),
        d=photo(9.05, "M2REAR+SIGREAR", "face, height on the wall; 9.35 is drawn", 0.15),
        hgt=photo(9.05, "M2REAR+SIGREAR", "face, height on the wall; 9.35 is drawn", 0.15),
        protrude=est(0.0, "face about level with the panel", 0.4),
    ),
    dims=dict(
        recess_w=photo(
            11.8,
            "M2REAR+SIGREAR",
            "hole in the panel; its middle lies 0.2 mm beside the middle of the face, so the dark gap is wider on one side",
            0.2,
        ),
        recess_h=photo(9.7, "M2REAR+SIGREAR", "hole in the panel", 0.2),
        bore_dia=photo(5.7, "SIGREAR+M2REAR", "round opening; the drawn circle of 6.5 lies between it and the notches", 0.2),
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
    refs=[
        ("REARD", "face and opening"),
        ("SIGREAR", "close"),
        ("M2REAR", "on the black two.valve"),
        ("DCJ", "data sheet of the type"),
    ],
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
        ("M2REAR", "on the black two.valve"),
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
    refs=[("REARD", "circle"), ("SIGREAR", "close"), ("M2REAR", "on the black two.valve"), ("GREAR", "what it does")],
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
        w=photo(4.1, "M2REAR+SIGREAR", "width; 4.1 is drawn too", 0.2),
        d=photo(9.8, "M2REAR+SIGREAR", "height on the wall; 10.8 is drawn", 0.2),
        hgt=photo(9.8, "M2REAR+SIGREAR", "height on the wall; 10.8 is drawn", 0.2),
        protrude=drw(10.07, "LEFX", "lips of the jaws", 0.4),
    ),
    dims=dict(
        jaw_outer_end_h=drw(7.29, "LEFX", "line in the outline seen from above, taken as the outer end of the sloping jaw", 0.6),
        gap_between_lips=photo(3.4, "M2REAR+SIGREAR", "the lead goes in here", 0.2),
        lip_w=photo(0.55, "M2REAR+SIGREAR", "bright rounded edge of each jaw", 0.15),
        gap_middle_below_clip_middle=photo(0.25, "M2REAR+SIGREAR", "the upper jaw is a little longer than the lower one", 0.15),
        floor_h=photo(6.0, "M2REAR+SIGREAR", "the floor between the jaws lies 3 to 5 mm behind the lips", 1.5),
        lean_deg=photo(
            2.9,
            "M2REAR",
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
        src="M2REAR+SIGREAR+LEFX",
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
        ("M2REAR", "on the black two.valve"),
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
    refs=[("REARD", "place"), ("SIGREAR", "on the signature edition"), ("M2REAR", "on the black two.valve")],
    build=["Thin white rectangle."],
)

# ---- pieces that differ from the two.valve ------------------------------------------------------------------------------------------
P.part(
    "vent_mesh",
    "Perforated sheet under the vent slots",
    "grille",
    dict(
        w=top(26.3, "the part that shows through the slots", 0.4),
        d=top(30.1, "the part that shows through the slots", 0.4),
        h=est(1.0, "usual perforated sheet", 0.4),
    ),
    dims=dict(
        hole_dia=photo(2.0, "C5", "round holes", 0.25),
        hole_pitch=photo(3.5, "C5", "along y and along the slanted rows", 0.12),
        hole_row_pitch=photo(3.03, "C5", "rows of holes, along x; every second row shifted by half a pitch", 0.12),
        top_below_faceplate_top=est(1.8, "lies against the underside of the plate", 0.4),
        whole_w=est(34, "must overlap the slots all round", 6),
        whole_d=est(38, "must overlap the slots all round", 6),
    ),
    look=dict(type="grille"),
    material="perforated steel sheet",
    colour="#29292b",
    finish="satin black",
    detail=[
        "Holes stand in a 60 degree pattern, wider apart than on the two.valve (3.5 against 2.77 mm).",
        "The place of the sheet differs a little from vent to vent.",
        "When the mixer is on, a red LED beside the valve shines up: a few bright red points in the holes (maker's top picture).",
    ],
    refs=[("C5", "holes behind the slots, off"), ("TOP", "red points when on"), ("MCH", "manual: valve slot with a red glow")],
    build=[
        "Flat sheet, round holes 2.0 mm, 3.5 mm apart in a 60 degree pattern.",
        "Lit state: small red lights #e0141e some way below each field.",
    ],
    unknown=["true size of the sheet", "how it is fixed"],
)
P.part(
    "key_riaa",
    "RIAA / Line key",
    "button",
    dict(
        dia=top(6.2, "white cap", 0.25),
        h=photo(
            4.1, "A7+A0+A1", "out (RIAA): the round top edge of two caps fits only at this height on three solved photos", 0.4
        ),
    ),
    dims=dict(
        opening_dia=flat(7.0, "hole in the faceplate", 0.4),
        h_pressed=est(2.7, "pressed (Line): as the pressed Split key, the same kind of key", 0.7),
        edge_r=est(0.4, "rounded top edge", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.1, 0], [3.1, 3.65], [2.95, 3.98], [2.7, 4.1], [0, 4.1]],
        base="top face of the faceplate when out",
        c="photo",
        src="A7+A1+TOP",
        tol=0.4,
    ),
    look=dict(type="button", style="lit_full", shape="round", cap_color="#e4e8ec", light="#f0506a", hole_dia=7.0),
    material="opal white translucent plastic",
    colour="#e4e8ec",
    finish="glossy",
    light=dict(
        colour="#f0506a",
        where="the whole cap when pressed (Line): almost white in the middle (#feeaf6), red at the rim",
        off="opal white #e4e8ec",
    ),
    detail=[
        "Out = RIAA (phono), white, 4.1 mm high: so all four stand on the test photos with the mixer on.",
        "Pressed = Line, lower and lit red: so they are on the maker's picture.",
        "The same kind of key on the MasterSounds two-channel mixer stands 5.9 mm out.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(1.4, "4.1 out, about 2.7 in", 0.8), latching=True),
    refs=[
        ("TOP", "all four lit"),
        ("C4", "all four not lit, close"),
        ("A1", "from the side"),
        ("A7", "from the side, mixer on, keys out"),
        ("MCH", "what it does"),
    ],
    build=["Revolve the profile in opal plastic.", "Lit state: 1.4 mm lower, red glow through the whole cap."],
)
P.part(
    "key_split",
    "Split key",
    "button",
    dict(
        dia=photo(6.1, "C5+TOP", "white cap", 0.2),
        h=photo(2.9, "A1+BOLEFT", "pressed and lit: 2.4 on this mixer, 3.3 on the MasterSounds two-channel mixer", 0.6),
    ),
    dims=dict(
        opening_dia=flat(7.0, "hole in the faceplate", 0.4),
        h_out=fit(5.0, "not pressed", 0.3),
        edge_r=fit(0.4, "rounded top edge", 0.15),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.05, 0], [3.05, 2.5], [2.93, 2.78], [2.65, 2.9], [0, 2.9]],
        base="top face of the faceplate",
        c="photo",
        src="A1+C8",
        tol=0.6,
    ),
    look=dict(type="button", style="lit_full", shape="round", cap_color="#e4e8ec", light="#f0506a", hole_dia=7.0),
    material="opal white translucent plastic",
    colour="#e4e8ec",
    finish="glossy",
    light=dict(colour="#f0506a", where="the whole cap when split cue is on", off="opal white #e4e8ec"),
    detail=["The same key as RIAA / Line. Pressed = split cue on, lit red."],
    motion=dict(kind="press", axis="z", travel_mm=est(2.1, "5.0 out, 2.9 in", 0.8), latching=True),
    refs=[("TOP", "lit"), ("C5", "not lit"), ("C8", "lit, from the side"), ("MCH2", "what it does")],
    build=["Revolve the profile in opal plastic.", "Lit state: red glow through the whole cap."],
)
FCAP = [
    [-12.95, 6.0],
    [-12.75, 8.5],
    [-12.3, 10.6],
    [-11.4, 12.2],
    [-10.1, 13.05],
    [-8.8, 13.2],
    [-8.05, 12.75],
    [-6.3, 11.75],
    [-4.3, 10.65],
    [-2.2, 9.65],
    [-0.9, 9.4],
    [0.9, 9.4],
    [2.2, 9.65],
    [4.3, 10.65],
    [6.3, 11.75],
    [8.05, 12.75],
    [8.8, 13.2],
    [10.1, 13.05],
    [11.4, 12.2],
    [12.3, 10.6],
    [12.75, 8.5],
    [12.95, 6.0],
    [12.6, 4.4],
    [11.6, 3.35],
    [10.2, 3.0],
    [-10.2, 3.0],
    [-11.6, 3.35],
    [-12.6, 4.4],
]
P.part(
    "fader_cap",
    "Channel fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=own(11.0, "across, at the foot", 0.4),
            d=own(25.9, "front to rear, along the travel", 0.3),
            h=own(13.2, "both crests above the faceplate", 0.5),
            color="#3b3b3f",
            finish="matt",
            shape="dished",
            line=True,
            line_color="#f4f4f6",
        )
    ),
    dims=dict(
        underside_above_faceplate=own(3.0, "end of the white line on both sides", 0.6),
        top_w=own(10.3, "across, at the crests", 0.4),
        valley_h=own(9.4, "bottom of the dish, at the white line; triangulated from three photos", 0.4),
        crest_from_middle=own(8.7, "each crest", 0.4),
        facet_edge_1=photo(
            2.2,
            "C5",
            "thin lines across the dish: flat strips, one behind the other; distance from the middle, to both sides",
            0.3,
        ),
        facet_edge_2=photo(4.3, "C5", "the same", 0.3),
        facet_edge_3=photo(6.3, "C5", "the same", 0.3),
        facet_edge_4=photo(8.05, "C5", "the same", 0.3),
        end_lower_r=own(2.6, "rounded lower edge of both ends", 0.8),
        line_w=photo(1.0, "C5+TOP", "white line across the middle, over the edges and down both sides", 0.15),
        side_edge_r=est(0.6, "soft edge between top and sides", 0.3),
    ),
    profile=dict(
        kind="outlines",
        what="narrow = seen from the side (along the travel from the middle, z above the faceplate), wide = seen from the front",
        narrow=FCAP,
        wide=[[-5.5, 3], [5.5, 3], [5.15, 13.2], [-5.15, 13.2]],
        c="photo",
        src=CAP3,
        tol=0.5,
    ),
    look=dict(type="channel_fader"),
    material="soft-touch plastic or rubber over a plastic core",
    colour="#3b3b3f",
    finish="matt, dark grey with a rubbery bloom; catches a broad soft highlight on the crests and light grey dust",
    detail=[
        "A saddle: two rounded crests at the ends, a dish between them, cut in flat strips that catch the light one by one.",
        "A white line lies across the bottom of the dish, bends over both edges and runs down both sides to the foot.",
        "Both ends are high and slightly inclined, with a round lower edge.",
        "The caps look lighter than the plate, about like dark slate.",
    ],
    motion=dict(
        kind="slide",
        axis="y",
        travel_mm=photo(
            60.0,
            "TOP+C5",
            "from 197.8 (up, on the test photos) to 257.6 (down, on the maker's picture); the printed scale has the same length",
            0.6,
        ),
    ),
    mount="pushed on the stem of the fader",
    refs=[
        ("A7", "at an angle, close: crests, dish, side line"),
        ("C5", "from above, close"),
        ("A1", "low from the front"),
        ("A0", "from the front"),
        ("TOP", "at the lower end of the travel"),
    ],
    build=[
        "Extrude the side outline 11 mm wide, draft both sides to 10.3 mm at the crests.",
        "Round the edges 0.6 mm.",
        "Keep the facet edges of the dish visible.",
        "Inlay the white line, 1.0 mm.",
    ],
    unknown=["underside of the cap", "maker of the cap"],
)
P.part(
    "fader_stem",
    "Stem of the channel fader",
    "lever",
    dict(
        w=est(1.2, "thin edge of a bright metal strip, seen under the cap from the front", 0.4),
        d=est(4.0, "along the slot, usual for this kind of fader", 2),
        h=est(8.0, "from the slot into the cap", 2),
    ),
    look=dict(type="stem"),
    material="steel",
    colour="#a5a5a8",
    finish="bare metal",
    detail=["Only a bright glint of it shows in the 3 mm gap between cap and faceplate (low front photo)."],
    refs=[("A1", "glint of the stem under the caps of channel 3")],
    build=["Flat strip through the slot into the cap."],
    unknown=["true width along the travel"],
)
P.part(
    "fader_unit",
    "Channel fader (TKD line fader) under the faceplate",
    "fader_slot",
    dict(
        w=est(12.0, "usual body width", 4),
        d=est(88.0, "a little longer than the 79.7 mm between its two screws", 5),
        h=est(12.0, "usual body height", 5),
    ),
    dims=dict(mounting_screw_pitch=top(79.7, "y 187.3 to 267.0", 0.2)),
    look=dict(type="fader_body"),
    material="metal body, dark inside",
    colour="#141315",
    finish="dark",
    detail=["Hidden: only a dark strip shows through the slot; a brown glint of a circuit board can be seen in it on one photo."],
    refs=[("C5", "strip in the slot"), ("BONEDO", "names TKD faders")],
    build=["Dark box under the slot."],
    unknown=["type number and true size"],
)
P.part(
    "crossfader_stem",
    "Crossfader stem",
    "lever",
    dict(
        w=est(8.0, "along the travel, usual for DJ crossfaders", 2),
        d=est(1.2, "usual", 0.4),
        h=est(8.0, "from the slot into the cap", 2),
    ),
    look=dict(type="stem"),
    material="steel",
    colour="#8b8b8d",
    finish="bare metal",
    detail=["Shows only as a shadow in the gap between the cap and the faceplate."],
    refs=[("A1", "gap under the cap")],
    build=["Flat strip through the slot into the cap."],
    unknown=["true size"],
)
P.part(
    "crossfader_unit",
    "Crossfader (Penny & Giles) under the faceplate",
    "fader_slot",
    dict(w=est(72.0, "longer than the 61.1 mm between its two screws", 8), d=est(16.0, "usual", 5), h=est(20.0, "usual", 8)),
    dims=dict(mounting_screw_pitch=top(61.1, "x 265.9 to 327.0", 0.2)),
    look=dict(type="fader_body"),
    material="metal and plastic",
    colour="#141315",
    finish="dark",
    detail=["Hidden apart from the dark strip in the slot."],
    refs=[("MCH2", "manual: Penny & Giles crossfader"), ("TOP", "slot and screws")],
    build=["Dark box under the slot."],
    unknown=["type number and true size"],
)
P.part(
    "xlr_female",
    "XLR female socket with latch (Mic 1, Mic 2)",
    "socket",
    dict(
        dia=photo(22.2, "RE+RS", "round collar", 0.3),
        protrude=est(1.2, "collar in front of the panel, as on the male socket", 0.6),
    ),
    dims=dict(
        collar_rim_w=photo(0.9, "RE", "bright edge of the collar", 0.25),
        groove_outer_dia=photo(20.2, "RE", "dark ring for the plug shell", 0.4),
        insert_dia=photo(15.3, "RE+RS", "round block with the contacts", 0.3),
        contact_hole_dia=photo(2.7, "RE+RS", "three", 0.25),
        contact_dx=photo(4.0, "RE+RS", "left and right hole from the middle", 0.2),
        contact_dy=photo(4.1, "RE+RS", "lower hole below the middle", 0.2),
        latch_w=photo(10.3, "RE+RS", "oval metal key", 0.3),
        latch_h=photo(5.9, "RE+RS", "oval metal key, height on the wall", 0.3),
        latch_centre_above=photo(13.6, "RE+RS", "middle of the oval above the middle of the socket", 0.4),
        latch_neck_w=photo(4.9, "RE", "below the oval", 0.5),
        latch_protrude=est(4.0, "stands out so that a finger can press it", 2),
        groove_depth=est(12.0, "plug shell goes in", 3),
        screw_dx=photo(9.7, "RS+RE", "screw to centre", 0.3),
        screw_dy=photo(9.9, "RS+RE", "screw to centre", 0.3),
    ),
    profile=dict(kind="solids", c="photo", src="RE+RS", tol=0.6),
    look=dict(type="socket", style="xlr_female"),
    material="black plastic housing, polished metal latch",
    colour="#2b2b2d",
    finish="satin black; insert dark grey #55555a; latch bright metal #dcd9d4",
    detail=[
        "Contacts left, right and below; a small key at the upper left of the insert, a dark opening for the latch above it.",
        "The oval latch carries a raised word: PUSH.",
        "Two short bright wire ends of the latch lie on the collar, left and right below the oval.",
        "Screwed on with two small cross-head screws, upper left and lower right.",
    ],
    standard="xlr_female_pcb_neutrik_a_push",
    refs=[("RS", "close, sharpest"), ("RE", "on this mixer"), ("MREAR", "what it is for"), ("XLRD", "data sheet of the series")],
    build=[
        "Collar ring, dark groove, grey insert with three contact holes.",
        "Oval latch with rounded edges on a narrow neck above, word PUSH raised 0.2 mm.",
        "Two bright wire arms on the collar.",
    ],
    unknown=["how far latch and collar stand out: no picture from the side"],
)
P.part(
    "key_mic",
    "Mic On key (rear)",
    "button",
    dict(
        dia=photo(5.4, "RS+RE", "dark cap", 0.3),
        protrude=drw(4.33, "LEFX", "out; the Insert On key of the same row of parts", 0.6),
    ),
    dims=dict(recess_dia=photo(6.1, "RS", "hole in the panel", 0.25), dish_depth=est(0.2, "shading of the top", 0.1)),
    profile=dict(
        kind="revolve",
        rz=[[2.7, 0], [2.7, 4.1], [2.5, 4.33], [2.2, 4.3], [2.05, 4.13], [0, 4.13]],
        base="rear panel",
        c="photo",
        src="RS+LEFX",
        tol=0.5,
    ),
    look=dict(type="button", style="unlit", shape="round", cap_color="#2c2c2f", hole_dia=6.1),
    material="black plastic",
    colour="#2c2c2f",
    finish="satin black, not lit",
    detail=[
        "Same cap as the Insert On key.",
        "Switches the microphone input of channel 1 or 2 on; the phono input of that channel is then off (print beside the RIAA keys: disables RIAA).",
    ],
    motion=dict(kind="press", axis="y", travel_mm=est(2.5, "latching switch", 1.0), latching=True),
    refs=[("RS", "both keys, close"), ("RE", "on this mixer"), ("MREAR", "what it does")],
    build=["Revolve the profile."],
    unknown=["height when pressed"],
)
P.part(
    "power_supply",
    "External power supply (supplied, stands beside the mixer)",
    "other",
    dict(
        w=est(140.0, "read on the photo of the box contents, scaled on the mixer beside it", 15),
        d=est(63.0, "the same", 12),
        h=est(38.0, "the same", 12),
    ),
    dims=dict(corner_r=est(3.0, "soft edges", 2)),
    look=dict(type="box"),
    material="black plastic",
    colour="#1c1c1e",
    finish="matt, a thin light seam all round",
    detail=[
        "A plain oblong plug-in brick with a mains lead (British plug on the test unit) and a thin lead to the DC inlet.",
        "Not part of the mixer: left off in the normal view.",
    ],
    refs=[("BOXED", "brick with both leads"), ("SPEC", "90 to 265 V AC in")],
    build=["Rounded box, light seam round the middle."],
    unknown=["maker and true size"],
)
for k_, c_ in (("vu_needle", "#4a4232"),):
    P.parts[k_].update(colour=c_, finish="matt, dark brown to black")


# ---- exact shapes ------------------------------------------------------------------------------------------------------------
# Every piece as a body, in the words of the kit's SHAPES.md (profile.solids). Sizes are the ones of the pieces above; the rz outlines stay for
# reading. On the walls: x = to the right as the viewer in front of that wall sees it, y = down, z = out of the wall.
def shape(id, *solids, **more):
    q = P.parts[id]
    q["profile"] = dict(q["profile"] or dict(kind="solids", c="photo", src="M2FLAT", tol=0.3), solids=list(solids), **more)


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
shape("pot_nut", dict(xy=hexagon(12.0), h=2.0), dict(rz=ring_of(3.0, 4.4, 0.0, 4.5)))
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
shape("key_pre", dict(rz=[[0, -3], [2.35, -3]] + P.parts["key_pre"]["profile"]["rz"][1:]))
shape(
    "cue_key",
    dict(rz=[[5.95, 0], [8.95, 0], [8.95, 0.35], [7.0, 1.6], [5.95, 1.6], [5.95, 0]], colour="#2a2a2c", metal=True),
    dict(rz=[[0, 0], [4.65, 0], [4.65, 1.6], [4.6, 2.65], [4.5, 2.75], [0, 2.75]], colour="#2a2a2b", metal=True),
)
shape("cue_ring", dict(rz=ring_of(4.65, 5.95, 0.0, 0.5), colour="#ff5a3c", glow=1.0))
shape(
    "toggle",
    dict(rz=ring_of(1.95, 3.05, -2.0, 0.05)),
    dict(box=[0.8, 0.75, 4], at=[2.9, 0, -2.0], cut=True),
    dict(cyl=[3.9, 0.3], at=[0, 0, -2.0], colour="#0a0a0b"),
    dict(rz=[[0, -1.7], [1.3, -1.7], [1.3, 5.8], [1.2, 6.3], [0.92, 6.72], [0.5, 7.0], [0, 7.1]]),
)
seg = math.degrees(math.acos(3.37 / 17.0))
shape(
    "vu_window",
    dict(rz=[[17.0, 0], [18.1, 0], [18.1, 7.15], [17.98, 7.43], [17.7, 7.55], [17.0, 7.55], [17.0, 0]], alpha=0.45),
    dict(cyl=[34.0, 1.2], at=[0, 0, 6.35], alpha=0.06),
)
shape("vu_dial", dict(xy=[[-19, -17.0], [19, -17.0], [19, 17.0], [-19, 17.0]], h=0.3, colour="#e2cf9c", glow=0.45))
shape(
    "vu_mask",
    dict(
        xy=[[u, round(v - 3.37 - 13.63 / 2, 3)] for u, v in (polar(17.0, 180 - seg + 2 * seg * i / 24) for i in range(25))], h=2.5
    ),
)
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
        colour="#f4f4f6",
    ),
)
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
    dict(rz=[[3.22, -8.0], [4.5, -8.0], [4.5, 1.9], [3.95, 1.75], [3.22, 1.2], [3.22, -8.0]], colour="#c9c5b8", metal=True),
    dict(cyl=[6.5, 0.3], at=[0, 0, -8.0], colour="#050505"),
    dict(box=[0.5, 1.7, 6.0], r=0.2, at=[2.7, 0, -7.6], colour="#c9c5b8", metal=True),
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
shape("key_insert", dict(rz=[[0, -3], [2.52, -3]] + P.parts["key_insert"]["profile"]["rz"][1:]))
shape("cable_clip", dict(pts=CLIP, d=4.1, turn=-90, round=0.2, alpha=0.85), dict(box=[2.9, 0.4, 0.25], at=[0, 0, 6.0]))
shape("serial_label", dict(box=[27.4, 6.57, 0.05]))

for c_ in ("red", "orange"):
    P.parts[f"led_{c_}"]["unknown"] = []
P.parts["crossfader_cap"]["look"]["type"] = "crossfader"
P.parts["vu_dial"]["light"] = dict(
    colour="#dcd1b1",
    where="the whole pale field, warm cream on the maker's top picture and yellow on the test photos (white balance); the test photo in the dark shows it red all over, the sign of too much level",
    off="pale yellow grey #d6d1a6",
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
JACK_X, JACK_Y = 312.8, 46.0  # phones socket: from the left edge, down from the top face
shape(
    "case",
    dict(pts=[[round(x, 3), round(z, 3)] for x, z in low], d=YE, at=[0, round(YE / 2 - Df / 2, 2), 0]),
    dict(pts=[[round(x - Wf / 2, 3), z] for x, z in front_sheet], d=T, at=[0, round(Df / 2 - T / 2, 2), 0]),
    dict(cyl=[9.6, 6], at=[round(JACK_X - Wf / 2, 2), Df / 2 - 3, round(Hf - JACK_Y, 2)], axis=[0, 1, 0], cut=True),
    dict(pts=low_front, d=Wf - 4.7, turn=90),
    dict(pts=up_front, d=round(sr - sl - 1.0, 2), at=[round((sl + sr) / 2 - Wf / 2, 2), 0, 0], turn=90),
)
P.parts["case"]["profile"]["base"] = "the desk"

# side wall as one looks at the left wall: x toward the player from the middle of the wall, y down from its middle, outer face at height 0
Z0_ = round(Zf + 2.4, 2)
WY, WZ = YE / 2, round((ZW + Z0_) / 2, 2)
wy, wz = lambda y: round(y - WY, 3), lambda z: round(WZ - z, 3)
wall = [
    [wy(y), wz(z)]
    for y, z in (
        (0, Z0_),
        (YE, Z0_),
        (YE, ZW - 2.4),
        (SLOT_Y + 0.5, ZW - 2.4),
        (SLOT_Y + 0.5, ZS),
        (SLOT_Y - 0.5, ZS),
        (SLOT_Y - 0.5, ZW),
        (0, ZW),
    )
]
SIDE_SCREWS = [(6.2, round(Hf - 17.4, 2)), (6.2, round(Hf - 63.3, 2))]
r_ = SW / 2
slot_ = lambda y0, y1, z: [
    [wy(y1 - r_ + r_ * math.cos(math.radians(a))), wz(z + r_ * math.sin(math.radians(a)))] for a in range(-90, 91, 20)
] + [[wy(y0 + r_ - r_ * math.cos(math.radians(a))), wz(z - r_ * math.sin(math.radians(a)))] for a in range(-90, 91, 20)]
fold = [
    [round(WZ - z, 3), round(-x, 3)]
    for x, z in strip(arc(2.4, ZW - 2.4, 2.4, 180, 90) + [[10.5, ZW]], arc(2.4, ZW - 2.4, T, 180, 90) + [[10.5, ZW - T]])
]
shape(
    "case_side",
    dict(
        xy=wall,
        holes=[slot_(SY0, SY1, Hf + z) for z in SIDE_ROWS] + [circle(2.8, wy(y), wz(z)) for y, z in SIDE_SCREWS],
        h=T,
        at=[0, 0, -T],
    ),
    dict(pts=fold, d=round(YE - SLOT_Y - 0.5, 2), at=[wy((SLOT_Y + 0.5 + YE) / 2), 0, 0], turn=90),
    base="outer face of the wall",
)

# rear: every place as the viewer behind the unit sees it: x from the left, y down from the top face
RX = dict(ch1=313.1, ch2=252.9, ch3=192.5, ch4=132.3)
XLR_M, XLR_F = [(30.7, 29.5), (30.7, 59.5)], [(259.8, 58.15), (319.85, 58.15)]
JACKS = dict(
    aux_return_l=(85.8, 22.1),
    aux_return_r=(85.8, 37.0),
    booth_l=(146.1, 50.2),
    booth_r=(146.1, 65.2),
    aux_out_l=(206.6, 50.2),
    aux_out_r=(206.6, 65.2),
)
REC, POSTS = [(71.9, 63.0), (85.9, 63.0)], [(169.5, 29.9), (289.8, 29.9)]
KEYS, PWR, DCIN = dict(insert=(87.2, 47.7), mic2=(242.7, 64.2), mic1=(302.9, 64.1)), (112.6, 26.0), (113.6, 63.4)
RCAS = {
    f"{c}_{k}_{n}": (x + dx, y)
    for c, x in RX.items()
    for k, dx in (("phono", 0.0), ("line", 14.1))
    for n, y in (("l", 22.05), ("r", 36.1))
}
PSCREWS = [(78.7, 54.0), (139.1, 28.9), (199.8, 29.0), (259.9, 28.9), (320.0, 28.7)]
XSCREWS = [(40.6, 19.5), (20.8, 39.3), (40.6, 49.5), (20.8, 69.3), (250.1, 48.2), (269.6, 68.3), (310.0, 48.1), (329.7, 67.9)]
Xb = lambda v: round((v - 175.0) * 0.9965 + 175.0, 3)  # the picture is 0.35 % too wide
hole_at = lambda x, y, r: circle(r, round(Xb(x) - 175.0, 2), round(y - 39.0, 2))
square = lambda x, y, w, h: [
    [round(Xb(x) + a * w / 2 - 175.0, 2), round(y + b * h / 2 - 39.0, 2)] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))
]


def latch_hole(x, y):
    """round hole with a bay above it for the latch"""
    r, half, up = 11.2, 5.4, 17.0
    a0 = math.degrees(math.asin(half / r))
    pts = [polar(r, a0 + (360 - 2 * a0) * i / 30) for i in range(31)] + [
        [-half, -up + 1.5],
        [-half + 1.5, -up],
        [half - 1.5, -up],
        [half, -up + 1.5],
    ]
    return [[round(u + Xb(x) - 175.0, 2), round(v + y - 39.0, 2)] for u, v in pts]


rear_holes = (
    [hole_at(*q, 11.2) for q in XLR_M]
    + [latch_hole(*q) for q in XLR_F]
    + [hole_at(*q, 5.3) for q in JACKS.values()]
    + [hole_at(*q, 5.1) for q in REC + list(RCAS.values())]
    + [
        hole_at(*KEYS["insert"], 3.0),
        hole_at(*KEYS["mic1"], 3.05),
        hole_at(*KEYS["mic2"], 3.05),
        square(*PWR, 13.2, 19.3),
        square(*DCIN, 11.8, 9.7),
    ]
)
a, b = 345.6 / 2, 73.6 / 2
c_, e_ = 2.1, 1.75  # width of the corner cuts; outer radius of the folds
k_ = 4.6
face_ = [
    [-a + c_, -b + e_],
    [a - c_, -b + e_],
    [a - c_, -b + k_],
    [a - e_, -b + k_],
    [a - e_, b - k_],
    [a - c_, b - k_],
    [a - c_, b - e_],
    [c_ - a, b - e_],
    [c_ - a, b - k_],
    [e_ - a, b - k_],
    [e_ - a, k_ - b],
    [c_ - a, k_ - b],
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
    dict(pts=edge_(a), d=2 * b - 2 * k_),
    dict(pts=back(edge_(a)), d=2 * b - 2 * k_),
    dict(pts=edge_(b), d=2 * a - 2 * c_, turn=90),
    dict(pts=back(edge_(b)), d=2 * a - 2 * c_, turn=90),
)
shape(
    "foot",
    dict(rz=P.parts["foot"]["profile"]["rz"]),
    dict(rz=[[0, 1.6], [2.4, 1.7], [3.4, 2.1], [3.8, 2.6], [3.8, 3.0], [0, 3.0]], colour="#050506"),
)

# vents: perforated sheet, the middle of one hole is the middle of the piece
mesh_holes = [
    circle(1.0, round(3.03 * k, 3), round(3.5 * (i + (k % 2) / 2), 3), 20)
    for k in range(-5, 6)
    for i in range(-6, 6)
    if abs(3.5 * (i + (k % 2) / 2)) < 17.8
]
shape("vent_mesh", dict(xy=[[-17, -19], [17, -19], [17, 19], [-17, 19]], holes=mesh_holes, h=1.0))

# keys, lit as on the maker's top picture
for id_, r in (("key_riaa", 3.0), ("key_split", 2.95)):
    shape(
        id_,
        dict(rz=[[0, -3], [r, -3]] + P.parts[id_]["profile"]["rz"][1:], colour="#f0506a", glow=0.6, alpha=0.75),
        dict(cyl=[4.6, round(float(P.parts[id_]["size"]["h"]) + 0.05, 2)], at=[0, 0, 0], colour="#feeaf6", glow=1.0),
    )
shape("cue_ring", dict(rz=ring_of(4.65, 5.95, 0.0, 0.5), colour="#dd5c67", glow=1.0))
shape("key_mic", dict(rz=[[0, -3], [2.7, -3]] + P.parts["key_mic"]["profile"]["rz"][1:]))

# channel fader: cap from both outlines, white line over the dish and down both sides
shape(
    "fader_cap",
    dict(pts=FCAP, d=30, turn=90, within=dict(pts=[[-5.5, 2.9], [5.5, 2.9], [5.15, 13.3], [-5.15, 13.3]], d=40), round=0.35),
    dict(
        pts=[
            [-5.53, 3.0],
            [-5.32, 9.2],
            [-5.1, 9.43],
            [5.1, 9.43],
            [5.32, 9.2],
            [5.53, 3.0],
            [5.2, 3.0],
            [5.0, 9.05],
            [-5.0, 9.05],
            [-5.2, 3.0],
        ],
        d=1.0,
        colour="#f4f4f6",
    ),
)
shape("fader_stem", dict(box=[1.2, 4.0, 8.0]))
shape("fader_unit", dict(box=[12.0, 88.0, 12.0]))
shape("crossfader_stem", dict(box=[8.0, 1.2, 8.0]))
shape("crossfader_unit", dict(box=[72.0, 16.0, 20.0]))
shape(
    "power_supply", dict(box=[140.0, 63.0, 38.0], r=3.0), dict(box=[140.2, 63.2, 0.5], r=3.0, at=[0, 0, 18.7], colour="#5a5a5c")
)

# female socket: collar, groove, insert with three contact holes, oval latch above (y runs down)
oval = lambda w, h, n=10: [
    [round(sx * (w / 2 - h / 2) + h / 2 * math.cos(math.radians(a)), 3), round(h / 2 * math.sin(math.radians(a)), 3)]
    for sx, a0 in ((1, -90), (-1, 90))
    for a in [a0 + 180 * i / n for i in range(n + 1)]
]
shape(
    "xlr_female",
    dict(rz=[[10.1, -12.0], [11.0, -12.0], [11.0, 0.95], [10.8, 1.2], [10.1, 1.2], [10.1, -12.0]]),
    dict(box=[10.6, 6.0, 13.0], at=[0, -10.2, -12.0], cut=True),
    dict(cyl=[20.2, 0.4], at=[0, 0, -12.0], colour="#0c0c0d"),
    dict(cyl=[15.3, 11.6], at=[0, 0, -11.6], colour="#55555a"),
    *[dict(cyl=[2.7, 11], at=[x, y, -9.0], cut=True) for x, y in ((-4.0, 0), (4.0, 0), (0, 4.1))],
    dict(box=[4.2, 1.6, 6.0], at=[0, -6.6, -4.0], cut=True),
    dict(
        xy=[[u, round(v - 13.6, 3)] for u, v in oval(10.3, 5.9)], h=1.6, at=[0, 0, 2.4], colour="#dcd9d4", metal=True, round=0.4
    ),
    dict(box=[4.9, 4.4, 1.0], at=[0, -11.2, 1.4], colour="#dcd9d4", metal=True),
    dict(box=[4.9, 1.6, 8.0], at=[0, -13.6, -5.5], colour="#dcd9d4", metal=True),
    *[dict(box=[3.4, 0.7, 0.6], at=[s * 6.6, -8.4, 1.2], turn=s * 33, colour="#dcd9d4", metal=True) for s in (-1, 1)],
)

# ---- places: case ----------------------------------------------------------------------------------------------------------
cx, cy = Wf / 2, Df / 2
P.place("case", "body", cx, cy, 0.0, note="the outline counts its heights from the desk")
P.place("top_cover", "faceplate", cx, cy, photo(ZT, "RS+RE", "underside of the faceplate", 0.6))
P.place(
    "rear_panel",
    "rear_panel",
    cx,
    est(
        0.2 + T,
        "inner side of the 1.2 mm panel; its outer face lies 0.2 mm behind the rear edge of the faceplate, as on the two.valve",
        0.4,
    ),
    rs(round(Hf - 39.0, 2), "centre of the panel", 0.4),
    parent="body",
    note="x and z are the centre of the panel on the rear wall",
    face="rear",
)
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{('rear_left', 'rear_right', 'front_left', 'front_right')[i]}",
        photo(x, "RE", "seen from behind", 1.5) if i < 2 else est(x, "in line with the rear foot", 4),
        (
            photo(y, "RE", "from the size of the foot on the solved rear photo", 5)
            if i < 2
            else est(y, "as far from the front edge as the rear pair from the rear edge; no picture shows the front feet", 6)
        ),
        0.0,
        parent="body",
    )
for i, (x, y) in enumerate(
    [
        (6, 41.05),
        (6, 141.2),
        (6, 241.35),
        (344, 41.05),
        (344, 141.2),
        (344, 241.35),
        (45, 6.05),
        (175, 6.05),
        (305, 6.05),
        (45, 276.35),
        (175, 276.35),
        (305, 276.35),
    ]
):
    P.place(
        "plate_screw",
        f"plate_screw_{i + 1}",
        top(float(x), "screw centre", 0.15),
        top(float(y), "screw centre, row mean on the top picture and on A0", 0.25),
        Hf - 1.65,
        parent="faceplate",
        face="top",
        note="flush: the head ends level with the faceplate",
    )
for k in range(4):
    for nm, y in (("rear", 187.3), ("front", 267.0)):
        P.place(
            "plate_screw",
            f"ch{k + 1}_fader_screw_{nm}",
            top(round(32.45 + 60 * k, 2), "screw centre", 0.15),
            yt(top(y, "screw centre", 0.2)),
            Hf - 1.65,
            parent="faceplate",
            face="top",
            note="holds the channel fader; flush",
        )
for i, x in enumerate((265.9, 327.0)):
    P.place(
        "plate_screw",
        f"crossfader_screw_{i + 1}",
        top(x, "screw centre", 0.15),
        yt(top(251.2, "screw centre", 0.2), x),
        Hf - 1.65,
        parent="faceplate",
        face="top",
        note="holds the crossfader; flush",
    )
Z = lambda y, how="centre", tol=0.3: rs(round(Hf - y, 2), how, tol)
X = lambda v, how="centre", tol=0.4: rs(xr(v), how, tol)
for i, (x, y) in enumerate(XSCREWS):
    P.place(
        "xlr_screw",
        f"xlr_screw_{i + 1}",
        X(x, "screw centre", 0.3),
        0.0,
        Z(y, "screw centre"),
        parent="rear_panel",
        face="rear",
        rot=(28, 5, 80, 15, 40, 62, 10, 75)[i],
        note="XLR socket; its turn is free",
    )
for i, (x, y) in enumerate(PSCREWS):
    P.place(
        "panel_screw",
        f"panel_screw_{i + 1}",
        X(x, "screw centre", 0.3),
        0.0,
        Z(y, "screw centre"),
        parent="rear_panel",
        face="rear",
        note="rear panel",
    )
for side, x in (("left", 0.0), ("right", Wf)):
    P.place(
        "case_side",
        f"case_{side}",
        x,
        est(round(WY, 2), "middle of the wall", 0.8),
        photo(WZ, "RS+RE", "middle of the wall", 0.5),
        parent="body",
        face=side,
        mirror=side == "right" or None,
        note="outer face level with the edge of the faceplate"
        + ("" if side == "right" else "; no picture of this wall: mirror image of the right one"),
    )
    for i, (y, z) in enumerate(SIDE_SCREWS):
        P.place(
            "plate_screw",
            f"{side}_screw_{i + 1}",
            1.65 if side == "left" else Wf - 1.65,
            est(y, "as on the two.valve", 0.8),
            est(z, "as on the two.valve", 1.0),
            parent=f"case_{side}",
            face=side,
            note="flush with the wall; holds the folded side of the rear panel",
        )

# ---- places: top -----------------------------------------------------------------------------------------------------------
KNOBS = dict(small="knob_small", medium="knob_medium")
POSES = {}


def put_knob(kind, id, x, y, section, name, turn, label=None, **kw):
    POSES[id] = turn
    Q.put(KNOBS[kind], id, (x, y), section, name, rot_deg=turn, label=label, scale=dict(dots=0), **kw)
    disc_z = dict(small=14.93, medium=16.97)[kind] - 0.5
    Q.place(KNOBS[kind] + "_disc", id + ".disc", x, y, Hf + disc_z, parent=id, face="top")
    if kind == "small":
        Q.place("pot_nut", id + ".nut", x, y, Hf, parent="faceplate", face="top")


LED_ROWS = list(
    zip(
        ["PK", "+9", "+6", "+3", "0", "-3", "-6", "-9", "-12", "-25"],
        ["red"] * 3 + ["orange"] + ["green"] * 6,
        ("pk", "p9", "p6", "p3", "0", "m3", "m6", "m9", "m12", "m25"),
    )
)
CAP_Y = 257.0
for ch in (1, 2, 3, 4):
    c, dx = f"ch{ch}", (ch - 1) * 60.0
    kx = top(30.0 + dx, "knob column", 0.2)
    put_knob("small", f"{c}.aux", kx, top(19.2, "shaft", 0.3), c, f"Aux send, channel {ch}", -140, "AUX", manual_ref="manual p.5")
    Q.put(
        "key_pre",
        f"{c}.pre",
        (
            photo(
                round(24.0 + 59.93 * (ch - 1), 2),
                "TOP+A0+C4",
                "key centre, corrected for its height on three solved pictures",
                0.25,
            ),
            photo(33.3, "TOP+A0+C4", "key centre", 0.25),
        ),
        c,
        f"Aux pre / post fader, channel {ch}",
        label="PRE",
        manual_ref="manual p.5",
    )
    put_knob(
        "small", f"{c}.trim", kx, top(47.1, "ring centre", 0.2), c, f"Trim, channel {ch}", 0, "TRIM", manual_ref="manual p.5"
    )
    Q.put(
        "key_riaa",
        f"{c}.input",
        (
            photo(
                round(23.25 + 59.88 * (ch - 1), 2),
                "TOP+A0+C4",
                "key centre, corrected for its height on three solved pictures",
                0.25,
            ),
            photo(61.0, "TOP+A0+C4", "key centre", 0.25),
        ),
        c,
        f"Input select RIAA / Line, channel {ch}",
        label="RIAA",
        sublabel="LINE",
        z_base=Hf - 1.4,
        pose="pressed and lit (Line), as on the maker's top picture; out it stands 1.4 mm higher",
        manual_ref="manual p.5",
    )
    for nm, y, l in (("eq_high", 79.6, "HIGH"), ("eq_mid", 107.6, "MID"), ("eq_low", 135.6, "LOW")):
        put_knob(
            "small",
            f"{c}.{nm}",
            kx,
            top(y, "ring centre", 0.2),
            c,
            f"EQ {nm[3:]}, channel {ch}",
            0,
            l,
            group_label="EQ",
            manual_ref="manual p.5",
        )
    Q.put(
        "cue_key",
        f"{c}.cue",
        (top(30.05 + dx, "bezel centre", 0.2), top(161.5, "bezel centre", 0.2)),
        c,
        f"Cue, channel {ch}",
        label="CUE",
        manual_ref="manual p.5",
    )
    Q.place("cue_ring", f"{c}.cue.ring", 30.05 + dx, 161.5, Hf + 1.0, parent=f"{c}.cue", face="top")
    Q.put(
        "toggle",
        f"{c}.xf_assign",
        (top(23.8 + dx, "bush centre", 0.2), top(176.75, "bush centre", 0.2)),
        c,
        f"Crossfader assign X / off / Y, channel {ch}",
        side_labels=["X", "Y"],
        label="XFADE",
        manual_ref="manual p.6",
    )
    lx = (22.4, 82.35, 142.2, 202.2)[ch - 1]
    for i, (lab, col, key) in enumerate(LED_ROWS):
        Q.put(
            f"led_{col}",
            f"{c}.level_{key}",
            (top(lx, "LED column", 0.15), top(round(193.91 + 5.06 * i, 2), "LED row, 5.07 mm apart", 0.2)),
            c,
            f"Level LED {lab} dB, channel {ch}",
            side_label=lab,
            pose="lit on the maker's top picture" if i >= (2, 0, 6, 4)[ch - 1] else "off on the maker's top picture",
        )
    fx = round(32.45 + 59.93 * (ch - 1), 2)
    Q.put(
        "fader_cap",
        f"{c}.fader",
        (top(fx, "middle of the slot", 0.15), top(CAP_Y, "white line of the cap; fully down", 0.3)),
        c,
        f"Channel fader, channel {ch}",
        label=f"CH {ch}",
        slot=dict(
            x=top(fx, "slot centre", 0.15),
            y0=top(192.1, "slot end", 0.2),
            y1=top(261.8, "slot end", 0.2),
            w=top(3.1, "slot width", 0.15),
        ),
        travel_mm=60.0,
        orientation_travel="y",
        manual_ref="manual p.6",
    )
    Q.place(
        "fader_stem",
        f"{c}.fader.stem",
        fx,
        CAP_Y,
        Hf - 1.5,
        parent=f"{c}.fader",
        face="top",
        note="est: starts inside the slot, ends inside the cap",
    )
    Q.place(
        "fader_unit",
        f"{c}.fader.unit",
        fx,
        227.15,
        Hf - 3.2 - 12.0,
        parent="body",
        face="top",
        note="hangs under the faceplate; only a strip shows in the slot",
    )
for nm, y, l in (("high", 81.25, "HIGH"), ("mid", 120.25, "MID"), ("low", 159.25, "LOW")):
    put_knob(
        "medium",
        f"isolator.{nm}",
        top(270.03, "ring centre", 0.2),
        top(y, "ring centre", 0.2),
        "isolator",
        f"Isolator {nm}",
        0,
        l,
        group_label="MASTER EQ/ISOLATOR",
        manual_ref="manual p.6",
    )
for nm, y, l, long in (
    ("master", 81.0, "MASTER", "Master level"),
    ("booth", 120.3, "BOOTH", "Booth level"),
    ("phones", 159.3, "PHONES", "Headphone level"),
    ("add_mix", 198.5, "ADD MIX", "Cue / master mix in the headphones"),
):
    put_knob(
        "small", f"master.{nm}", top(319.1, "shaft", 0.3), top(y, "shaft", 0.3), "master", long, -143, l, manual_ref="manual p.6"
    )
Q.put(
    "key_split",
    "master.split",
    (photo(311.9, "TOP+A0+C5", "key centre", 0.2), photo(141.1, "TOP+A0+C5", "key centre", 0.2)),
    "master",
    "Split cue",
    side_label="SPLIT",
    pose="pressed and lit, as on the maker's top picture; out it stands 2.1 mm higher",
    manual_ref="manual p.6",
)
put_knob(
    "small",
    "crossfader.contour",
    top(269.95, "ring centre", 0.2),
    top(198.1, "ring centre", 0.2),
    "crossfader",
    "Crossfader contour",
    -143,
    None,
    side_labels=["X FADE", "CONTOUR"],
    manual_ref="manual p.7",
)
Q.put(
    "crossfader_cap",
    "crossfader.fader",
    (
        top(294.5, "white line of the cap on the maker's top picture, corrected for its height", 0.4),
        top(251.0, "slot centre", 0.2),
    ),
    "crossfader",
    "Crossfader",
    slot=dict(
        y=top(251.05, "slot centre", 0.15),
        x0=top(270.2, "slot end", 0.2),
        x1=top(322.6, "slot end", 0.2),
        w=top(3.1, "slot width", 0.15),
    ),
    orientation_travel="x",
    manual_ref="manual p.7",
)
Q.place(
    "crossfader_stem",
    "crossfader.stem",
    294.5,
    251.05,
    Hf - 1.5,
    parent="crossfader.fader",
    face="top",
    note="est: starts inside the slot, ends inside the cap",
)
Q.place(
    "crossfader_unit",
    "crossfader.unit",
    296.45,
    251.05,
    Hf - 3.2 - 20.0,
    parent="body",
    face="top",
    note="hangs under the faceplate; only a strip shows in the slot",
)
PIV, NEEDLE = 8.66, 21.4
for nm, x, l, px in (
    ("left", 270.0, "LEFT (CUE)", -0.17),
    ("right", 319.1, "RIGHT (MIX)", -0.27),
):  # needles as on the maker's top picture
    y = 30.05
    Q.put(
        "vu_dial",
        f"meters.{nm}",
        (top(x, "window centre", 0.2), top(y, "window centre", 0.2)),
        "meters",
        f"VU meter {nm}",
        label=l,
        z_base=round(Hf - D_DIAL - 0.3, 2),
        needle_deg=NEEDLE,
        dial_offset_mm=[0.0, 0.0] if nm == "left" else [-0.1, -0.1],
        manual_ref="manual p.6",
    )
    Q.place("vu_window", f"meters.{nm}.window", x, y, round(Hf - D_DIAL, 2), parent=f"meters.{nm}", face="top")
    Q.place(
        "vu_mask",
        f"meters.{nm}.mask",
        x,
        round(y + 3.37 + 13.63 / 2, 2),
        round(Hf - D_MASK - 2.5, 2),
        parent=f"meters.{nm}",
        face="top",
    )
    a = math.radians(NEEDLE)
    Q.place(
        "vu_needle",
        f"meters.{nm}.needle",
        round(x + px + 11.05 * math.sin(a), 2),
        round(y + PIV - 11.05 * math.cos(a), 2),
        round(Hf - D_NEEDLE - 0.2, 2),
        rot=NEEDLE,
        parent=f"meters.{nm}",
        face="top",
        note=f"middle of the needle; it turns round a pivot {PIV} mm in front of the window centre",
    )
VL = [10.2, 20.2, 25.1, 30.1, 25.1, 20.2, 10.2]
for g in range(4):
    vx = 59.95 + 60 * g
    for i, long in enumerate(VL):
        gx = round(vx + 4.02 * (i - 3), 2)
        Q.put(
            "vent_slot",
            f"vents.ch{g + 1}_{i + 1}",
            (top(gx, "slot centre", 0.15), top(176.6, "slot centre", 0.2)),
            "vents",
            f"Valve vent {g + 1}, slot {i + 1}",
            d=top(long, "slot length", 0.2),
            slot=dict(x=gx, y0=round(176.6 - long / 2, 2), y1=round(176.6 + long / 2, 2), w=2.1, end_r=1.05),
            z_base=Hf - 3.25,
        )
    Q.place(
        "vent_mesh",
        f"vents.ch{g + 1}_mesh",
        (
            photo(round(120.1 + 60 * (g - 1), 2), "C5", "middle of one hole", 0.2)
            if g == 1
            else est(round(120.1 + 60 * (g - 1), 2), "as at the second vent; the sheets differ a little from vent to vent", 1.0)
        ),
        photo(173.0, "C5", "middle of one hole", 0.2) if g == 1 else est(173.0, "as at the second vent", 1.5),
        Hf - 3.1,
        parent="faceplate",
        face="top",
        note="the point is the middle of one hole",
    )

# ---- places: front and rear -------------------------------------------------------------------------------------------------
P.put(
    "phones_jack",
    "front.phones",
    (
        photo(JACK_X, "A1", "socket centre; the mouth, 7.6 mm in front, is seen at 312.3", 0.5),
        photo(round(Hf - JACK_Y, 2), "A1", "46 mm below the top face", 0.7),
    ),
    "front",
    "Headphones, 6.35 mm",
    face="front",
    manual_ref="manual p.7",
)
R_ = lambda q: (X(q[0]), Z(q[1]))
for nm, q in zip("lr", XLR_M):
    P.put(
        "xlr_male",
        f"rear.master_{nm}",
        R_(q),
        "rear",
        f"Master Out {nm.upper()}",
        face="rear",
        label="MASTER OUT",
        sublabel=nm.upper(),
        manual_ref="manual p.8",
    )
for id_, q in JACKS.items():
    lab = {"aux_return": "AUX RETURN / INSERT", "booth": "BOOTH OUT", "aux_out": "AUX OUT"}[id_[:-2]]
    P.put(
        "jack_rear",
        f"rear.{id_}",
        R_(q),
        "rear",
        f"{lab.title()} {id_[-1].upper()}",
        face="rear",
        label=lab,
        sublabel=id_[-1].upper(),
        manual_ref="manual p.8",
    )
for nm, q in zip("lr", REC):
    P.put(
        "rca",
        f"rear.record_{nm}",
        R_(q),
        "rear",
        f"Record Out {nm.upper()}",
        face="rear",
        label="RECORD OUT",
        sublabel=nm.upper(),
        manual_ref="manual p.8",
    )
WORDS4 = dict(ch1="ONE", ch2="TWO", ch3="THREE", ch4="FOUR")
for id_, q in RCAS.items():
    c, kind, nm = id_.split("_")
    P.put(
        "rca",
        f"rear.{id_}",
        R_(q),
        "rear",
        f"Channel {c[2]} {kind.title()} in {nm.upper()}",
        face="rear",
        label="CH " + WORDS4[c],
        sublabel=kind.upper(),
        manual_ref="manual p.8",
    )
for i, q in enumerate(POSTS):
    P.put(
        "ground_post",
        f"rear.ground_{i + 1}",
        R_(q),
        "rear",
        "Earth post, channels " + ("3 and 4", "1 and 2")[i],
        face="rear",
        manual_ref="manual p.8",
    )
for ch, q in ((2, XLR_F[0]), (1, XLR_F[1])):
    P.put("xlr_female", f"rear.mic_{ch}", R_(q), "rear", f"Mic {ch} in", face="rear", label=f"MIC {ch}", manual_ref="manual p.8")
    P.put(
        "key_mic",
        f"rear.mic_on_{ch}",
        R_(KEYS[f"mic{ch}"]),
        "rear",
        f"Mic {ch} On",
        face="rear",
        label="MIC ON",
        manual_ref="manual p.8",
    )
P.put(
    "key_insert",
    "rear.insert_on",
    R_(KEYS["insert"]),
    "rear",
    "Insert On",
    face="rear",
    label="INSERT ON",
    manual_ref="manual p.8",
)
P.put("power_switch", "rear.power", R_(PWR), "rear", "Power", face="rear", label="POWER", sublabel="ON", manual_ref="manual p.8")
P.put(
    "dc_socket",
    "rear.dc",
    R_(DCIN),
    "rear",
    "DC inlet, 18 to 19 V",
    face="rear",
    label="DC 18-19V",
    sublabel="30W MAX",
    manual_ref="manual p.8",
)
P.put("cable_clip", "rear.cable_clip", R_((101.1, 50.3)), "rear", "Cable clip", face="rear")
P.put("serial_label", "rear.serial", R_((178.2, 67.9)), "rear", "Serial number", face="rear", label="SERIAL NUMBER")
P.place(
    "power_supply",
    "power_supply",
    est(175.0, "loose piece", 100),
    est(-120.0, "loose piece, behind the mixer", 100),
    0.0,
    shown=False,
    note="supplied with the mixer, stands on its own",
)

# ---- printing: top ----------------------------------------------------------------------------------------------------------
WHITE = "#e8eaee"
WD = read("words.json")  # tight boxes of every word on the flat top picture, mm on the faceplate


def word(k, ch=None):
    """box of a word; a few boxes had caught the end of a ring or lie half under a knob: these are put right here"""
    b = list(WD[f"{k}{ch}" if ch else k])
    if ch == 1 and k in ("hp", "mp", "lp"):
        b = [WD[f"{k}2"][0] - 60, WD[f"{k}2"][1], WD[f"{k}2"][2] - 60, WD[f"{k}2"][3]]
    if k == "trim10":
        b = [round(b[2] - 3.75, 2), round(b[3] - 3.0, 2), b[2], b[3]]
    if k.startswith("R_p12"):
        y = {"h": 98.62, "m": 137.62, "l": 176.62}[k[-1]]
        b = [278.2, round(y - 3.05, 2), b[2], y]
    if k == "R_v4":
        b = [304.9, 231.38, 312.6, 238.5]
    if k == "R_pmax":
        b = [324.1, 166.75, 329.5, 169.62]
    return box(*[round(v, 2) for v in b], "TOP", "photo", 0.2, "word on the flat picture")


line = lambda pts, w, what, src="TOP", face="top": Q.print(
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
around = lambda x, y, r: [round(x - r, 2), round(y - r, 2), round(x + r, 2), round(y + r, 2)]
bar = lambda x0, y0, x1, y1, what: Q.print(
    "printed_fill", [round(v, 2) for v in (x0, y0, x1, y1)], "TOP", color=WHITE, corner_r=0.1, what=what
)
tri = lambda pts, what, src="TOP", face="top": Q.print(
    "printed_icon",
    [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
    src,
    face=face,
    icon="solid triangle",
    outline=[[round(p[0], 2), round(p[1], 2)] for p in pts],
    color=WHITE,
    what=what,
)


def ring(x, y, r, arcs, w, what):
    Q.print(
        "printed_arc",
        around(x, y, r + w / 2),
        "TOP",
        centre=[round(x, 2), round(y, 2)],
        r_outer=round(r + w / 2, 3),
        arcs=[dict(a0=round(a, 2), a1=round(b, 2), w0=w, w1=w) for a, b in arcs],
        color=WHITE,
        angles=CLOCK,
        what=what,
    )


def dots(pts, dia, what, src="TOP", face="top"):
    Q.print(
        "printed_dots",
        [
            round(min(p[0] for p in pts) - dia / 2, 2),
            round(min(p[1] for p in pts) - dia / 2, 2),
            round(max(p[0] for p in pts) + dia / 2, 2),
            round(max(p[1] for p in pts) + dia / 2, 2),
        ],
        src,
        face=face,
        points=[[round(p[0], 2), round(p[1], 2)] for p in pts],
        dot_mm=dia,
        color=WHITE,
        what=what,
    )


T_ = lambda t, k, ch=None: Q.text(t, word(k, ch), color=WHITE, style="narrow bold sans capitals")
half_ring = lambda span: [(-(13.35 + 14.64 * i) - span / 2, -(13.35 + 14.64 * i) + span / 2) for i in range(10)]
LEFT = [15.5, 15.75, 15.75, 16.0, 17.4, 16.5, 16.1, 16.25, 15.25, 14.4]
for ch in (1, 2, 3, 4):
    dx = 60.0 * (ch - 1)
    for k, t in (
        ("aux", "AUX"),
        ("auxinf", "∞"),
        ("aux10", "+10"),
        ("pre", "PRE"),
        ("trim", "TRIM"),
        ("trim0", "0"),
        ("trim10", "+10"),
        ("riaa", "RIAA"),
        ("line", "LINE"),
        ("high", "HIGH"),
        ("h0", "0"),
        ("hm", "-20"),
        ("hp", "+6"),
        ("mid", "MID"),
        ("m0", "0"),
        ("mm", "-20"),
        ("mp", "+6"),
        ("low", "LOW"),
        ("l0", "0"),
        ("lm", "-20"),
        ("lp", "+6"),
        ("cue", "CUE"),
        ("off", "OFF"),
        ("x", "X"),
        ("y", "Y"),
        ("xfade", "XFADE"),
        ("name", f"CH {ch}"),
    ):
        T_(t, k, ch)
    for i, (lab, col, key) in enumerate(LED_ROWS):
        s_ = dx - (0.25 if ch == 4 else 0)
        yc = 193.91 + 5.06 * i
        Q.text(
            lab,
            box(
                round(LEFT[i] + s_, 2),
                round(yc - 1.6, 2),
                round(19.0 + s_, 2),
                round(yc + 1.6, 2),
                "TOP",
                "photo",
                0.2,
                "LED label",
            ),
            color=WHITE,
            style="narrow bold sans capitals",
        )
    line(
        [(25.0 + dx, 6.9), *corner(18.0 + dx, 7.9, 1.0, 0, -90), (17.0 + dx, 29.8)],
        0.45,
        "bracket from the word AUX down to the PRE key",
    )
    if ch < 3:
        mx = dx
        line(
            [(49.2 + mx, 25.5), (49.2 + mx, 60.0), *corner(48.2 + mx, 60.0, 1.0, 90, 180), (30.0 + mx, 61.0)],
            0.45,
            f"line from the MIC {ch} words to the RIAA / LINE key",
        )
        my = -0.45 * (ch - 1)  # the second sign sits a little higher
        tri(
            [(53.0 + mx, 5.0 + my), (54.9 + mx, 8.2 + my), (51.1 + mx, 8.2 + my)],
            f"MIC {ch} sign: arrow head, points to the socket on the rear",
        )
        line(
            [
                (53.0 + mx, 8.2 + my),
                (53.0 + mx, 10.0 + my),
                *corner(54.0 + mx, 10.0 + my, 1.0, -90, -180),
                (57.4 + mx, 11.0 + my),
            ],
            0.45,
            f"MIC {ch} sign: stem of the arrow",
        )
        ring(60.9 + mx, 10.8 + my, 2.5, [(0, 360)], 0.5, f"MIC {ch} sign: outline of the XLR plug")
        dots([(59.9 + mx, 10.2 + my), (61.9 + mx, 10.2 + my), (60.9 + mx, 11.9 + my)], 1.4, f"MIC {ch} sign: three pins")
        for t, b in (
            (f"MIC {ch} I/P SELECT", ((49.25, 16.12, 72.12, 19.38), (109.12, 16.0, 132.88, 19.25))[ch - 1]),
            ("(DISABLES RIAA)", ((49.75, 21.25, 71.5, 24.25), (110.12, 21.25, 132.0, 24.38))[ch - 1]),
        ):
            Q.text(t, box(*b), color=WHITE, style="narrow bold sans capitals")
    for y, what in ((47.1, "TRIM"), (79.6, "HIGH"), (107.6, "MID"), (135.6, "LOW")):
        ring(30.2 + dx, y, 11.22, half_ring(9.6), 0.72, f"{what} scale, left half: ten dashes")
        ring(30.2 + dx, y, 11.22, [(8.0, 151.2)], 0.72, f"{what} scale, right half: solid")
    line([(7.62 + dx, 60.0), (11.62 + dx, 60.0)], 0.45, "sign: key out, ground line")
    line([(8.6 + dx, 60.0), (8.6 + dx, 57.35), (10.65 + dx, 57.35), (10.65 + dx, 60.0)], 0.45, "sign: key out, key")
    line([(7.62 + dx, 64.7), (11.62 + dx, 64.7)], 0.45, "sign: key pressed, ground line")
    line([(8.6 + dx, 64.7), (8.75 + dx, 63.6), (10.5 + dx, 63.6), (10.65 + dx, 64.7)], 0.45, "sign: key pressed, key")
    X0, X1, X2, X3 = WD[f"xl{ch}"][0], WD[f"xl{ch}"][2], WD[f"yl{ch}"][0], WD[f"yl{ch}"][2]
    tri([(X0, 176.7), (X1, 174.9), (X1, 178.5)], "solid triangle beside the toggle, points to X")
    tri([(X3, 176.7), (X2, 174.9), (X2, 178.5)], "solid triangle beside the toggle, points to Y")
    for i in range(21):
        w_, yc = 5.62 - 3.52 * i / 20, 196.94 + 3.015 * i
        bar(40.69 + dx - w_ / 2, yc - 0.55, 40.69 + dx + w_ / 2, yc + 0.55, f"fader scale, bar {i + 1} of 21 from the rear")
for x in (60.0, 120.0, 180.0):
    line([(x, 41.3), (x, 159.0)], 0.5, "divider between two channels, rear part")
    line([(x, 194.1), (x, 262.3)], 0.5, "divider between two channels, front part")
line([(249.0, 60.5), (249.0, 159.0)], 0.5, "divider left of the isolator")
line([(297.03, 80.5), (297.03, 160.5)], 0.5, "divider between isolator and master")
line([(337.1, 60.4), (337.1, 226.1)], 0.5, "line right of the master column")
line([(278.0, 185.5), *corner(255.1, 187.5, 2.0, 0, -90), (253.1, 226.1)], 0.5, "bracket round the crossfader contour")
line(
    [(307.5, 141.0), *corner(305.0, 142.5, 1.5, 0, -90), (303.5, 212.0)],
    0.5,
    "bracket from the SPLIT key down beside PHONES and ADD MIX",
)
line([(305.7, 101.0), (332.7, 101.0)], 0.5, "bar between MASTER and BOOTH")
for k, t in (
    ("R_left", "LEFT"),
    ("R_cue_", "(CUE)"),
    ("R_right", "RIGHT"),
    ("R_mix_", "(MIX)"),
    ("R_high", "HIGH"),
    ("R_i_h0", "0"),
    ("R_inf_h", "∞"),
    ("R_p12_h", "+12"),
    ("R_mid", "MID"),
    ("R_i_m0", "0"),
    ("R_inf_m", "∞"),
    ("R_p12_m", "+12"),
    ("R_low", "LOW"),
    ("R_i_l0", "0"),
    ("R_inf_l", "∞"),
    ("R_p12_l", "+12"),
    ("R_meq", "MASTER EQ/"),
    ("R_iso", "ISOLATOR"),
    ("R_xfade", "X FADE"),
    ("R_contour", "CONTOUR"),
    ("R_master", "MASTER"),
    ("R_minf", "∞"),
    ("R_m10", "+10"),
    ("R_booth", "BOOTH"),
    ("R_binf", "∞"),
    ("R_b10", "+10"),
    ("R_split", "SPLIT"),
    ("R_pinf", "∞"),
    ("R_pmax", "MAX"),
    ("R_phones", "PHONES"),
    ("R_ainf", "∞"),
    ("R_a0", "0"),
    ("R_addmix", "ADD MIX"),
    ("R_x", "X"),
    ("R_y", "Y"),
    ("R_linear", "LINEAR"),
    ("R_v4", "4V"),
):
    T_(t, k)
Q.text("4 VALVE PROFESSIONAL DJ MIXER", box(266.5, 52.88, 322.62, 56.75), color=WHITE, style="narrow bold sans capitals")
for y, nm in ((81.25, "HIGH"), (120.25, "MID"), (159.25, "LOW")):
    ring(270.03, y, 15.2, half_ring(9.0), 0.9, f"isolator {nm} scale, left half: ten dashes (cut)")
    ring(270.03, y, 15.2, [(8.7, 150.8)], 0.9, f"isolator {nm} scale, right half: solid (boost)")
ring(
    269.95,
    198.1,
    11.15,
    [(14.51 * i - 4.9, 14.51 * i + 4.9) for i in range(-10, 11)],
    0.72,
    "crossfader contour scale: 21 dashes",
)
line(
    [(261.8, 61.1), (264.2, 61.1), (265.3, 61.6), (266.1, 62.7), (266.7, 64.6)], 0.45, "HIGH sign: curve that falls to the right"
)
line([(261.8, 100.1), (263.4, 100.1), (265.0, 103.6), (266.4, 100.1), (267.8, 100.1)], 0.45, "MID sign: notch")
line(
    [(261.7, 142.4), (262.5, 140.6), (263.3, 139.6), (264.3, 139.2), (266.5, 139.2)],
    0.45,
    "LOW sign: curve that rises from the left",
)
line([(260.0, 209.2), (263.7, 211.5)], 0.45, "soft crossfader sign, first stroke of the cross")
line([(260.0, 211.5), (263.7, 209.2)], 0.45, "soft crossfader sign, second stroke of the cross")
line([(276.0, 211.5), (276.7, 209.5), (279.1, 209.5), (279.8, 211.5)], 0.45, "sharp crossfader sign")
for i in range(9):
    h0, h1 = 3.9 - 3.3 * i / 8, 0.6 + 3.45 * i / 8
    bar(
        270.8 + 2.9 * i - 0.47,
        246.7 - h0 / 2,
        270.8 + 2.9 * i + 0.47,
        246.7 + h0 / 2,
        "crossfader scale, rear row: grows toward X",
    )
    bar(
        299.2 + 2.88 * i - 0.47,
        255.6 - h1 / 2,
        299.2 + 2.88 * i + 0.47,
        255.6 + h1 / 2,
        "crossfader scale, front row: grows toward Y",
    )
line([(318.1, 273.6), *corner(315.3, 274.6, 1.0, 0, -90), (314.3, 276.0)], 0.45, "headphone sign: arrow stem")
tri([(312.6, 275.9), (316.0, 275.9), (314.3, 279.0)], "headphone sign: arrow head, points to the socket in the front wall")
ring(322.35, 275.6, 2.2, [(-100, 100)], 0.45, "headphone sign: head band")
for x0, x1 in ((319.2, 320.7), (323.9, 325.5)):
    Q.print("printed_fill", [x0, 275.1, x1, 278.0], "TOP", color=WHITE, corner_r=0.5, what="headphone sign: ear cup")
Q.brand([272.5, 213.3, 320.5, 231.3], "TOP", "maker script above the model name")

# ---- printing: meter dials (level = the face of the dial, 7.55 mm below the faceplate) --------------------------------------------------
for x0, y0 in ((270.0, 30.05), (319.0, 29.95)):
    on = lambda q: [round(x0 + q[0], 2), round(y0 + q[1], 2)]
    dial = dict(level=-7.55, src="TOP+M2FLAT")

    def dline(pts, w, colour, what):
        q = [on(v) for v in pts]
        Q.print(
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
        Q.print(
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
    q = [on(v) for v in DIAL["dots"]["points"]]
    Q.print(
        "printed_dots",
        [
            round(min(v[0] for v in q) - 0.13, 2),
            round(min(v[1] for v in q) - 0.13, 2),
            round(max(v[0] for v in q) + 0.13, 2),
            round(max(v[1] for v in q) + 0.13, 2),
        ],
        points=q,
        dot_mm=0.25,
        color=DIAL["dots"]["color"],
        what="dial: marks of the percent scale",
        **dial,
    )
    for r, what in zip(
        DIAL["brand_zone"]["rects"], ("dial: maker script above the scale", "dial: builder name and sign below the word VU")
    ):
        Q.brand([*on(r[:2]), *on(r[2:])], "TOP+C9", what, level=-7.55)

# ---- printing: rear (x as on the top, z above the desk) ------------------------------------------------------------------------
rrect = lambda r: [xr(r[2]), round(Hf - r[3], 2), xr(r[0]), round(Hf - r[1], 2)]


def rtext(t, x0, x1, y0, y1, **kw):
    Q.text(
        t,
        box(*rrect([x0, y0, x1, y1]), "RS+RE", "photo", 0.3, "word on the rear pictures"),
        face="rear",
        color=WHITE,
        style="narrow bold sans capitals",
        **kw,
    )


def rline(pts, w, what, src="RS+RE"):
    line([(xr(x), Hf - y) for x, y in pts], w, what, src, "rear")


def rarc(x, y, r, a0, a1, w, what):
    """arc on the rear; angles as the viewer behind the unit sees them: 0 = up, clockwise"""
    Q.print(
        "printed_arc",
        rrect([x - r - w / 2, y - r - w / 2, x + r + w / 2, y + r + w / 2]),
        "RS",
        face="rear",
        centre=[xr(x), round(Hf - y, 2)],
        r_outer=round(r + w / 2, 3),
        arcs=[dict(a0=-a1, a1=-a0, w0=w, w1=w)],
        color=WHITE,
        angles="0 = up, counted toward larger x",
        what=what,
    )


rtri = lambda pts, what: tri([(xr(x), Hf - y) for x, y in pts], what, "RS", "rear")
for t, *q in [
    ("MASTER OUT", 19.6, 42, 8.2, 12.2),
    ("L", 19.2, 20.9, 17.3, 21.3),
    ("R", 19.3, 21.4, 47.4, 51.4),
    ("AUX RETURN / INSERT", 57.6, 95.8, 8.2, 12.2),
    ("RING = RETURN", 68.9, 85.3, 13.9, 15.7),
    ("TIP = SEND", 68.9, 80.4, 17, 18.7),
    ("INSERT", 59.2, 70, 19.6, 23.0),
    ("N/C", 69, 72.5, 31, 32.9),
    ("SIG+", 69, 73.7, 34.2, 36),
    ("RETURN", 59.4, 71.2, 36.8, 40.1),
    ("L", 92.9, 94.6, 20.3, 24.2),
    ("R", 93, 95, 36, 39.8),
    ("INSERT ON", 66.8, 83.2, 46.3, 49.8),
    ("L", 70.9, 72.7, 53.2, 57.2),
    ("R", 84.9, 87, 53.2, 57.2),
    ("RECORD OUT", 68, 90, 69.9, 73.8),
    ("POWER", 106.4, 119.4, 8.1, 12.1),
    ("ON", 110.3, 115.4, 38.3, 42),
    ("DC 18-19V", 108.7, 119.3, 54, 55.7),
    ("30W MAX", 108.9, 118.5, 56.2, 57.8),
    ("CH FOUR", 131, 146.4, 8.1, 12.1),
    ("PHONO", 127.9, 136.2, 13.2, 15.8),
    ("LINE", 143.6, 148.8, 13.2, 15.8),
    ("L", 153.8, 155.4, 20.1, 24),
    ("R", 153.9, 155.9, 34.2, 38.1),
    ("BOOTH OUT", 125.6, 142.4, 56.2, 59.8),
    ("L", 153.9, 155.5, 48.3, 52.2),
    ("R", 153.9, 155.9, 63.3, 67.2),
    ("CH THREE", 190.9, 207.7, 8.1, 12.1),
    ("PHONO", 188.2, 196.6, 13.2, 15.8),
    ("LINE", 204, 209.2, 13.2, 15.8),
    ("L", 213.2, 214.8, 20, 23.9),
    ("R", 213.2, 215.2, 34, 38),
    ("AUX OUT", 189, 201.7, 56.2, 59.7),
    ("L", 214.2, 215.7, 48.2, 52.1),
    ("R", 214.2, 216.1, 63.2, 67.2),
    ("CH TWO", 252.1, 266.2, 8, 12),
    ("PHONO", 248.6, 256.9, 13, 15.6),
    ("LINE", 264.3, 269.4, 13, 15.6),
    ("L", 273.5, 275.1, 20, 23.8),
    ("R", 273.5, 275.5, 34, 37.9),
    ("MIC 2", 268.5, 279.3, 45.7, 49.7),
    ("MIC 1", 294.7, 304.3, 45.7, 49.7),
    ("MIC ON", 236.6, 249, 68.4, 71.8),
    ("MIC ON", 296.9, 309, 68.4, 71.8),
    ("CH ONE", 313.7, 327, 8, 12),
    ("PHONO", 308.7, 316.9, 13, 15.6),
    ("LINE", 324.2, 329.4, 13, 15.6),
    ("L", 333.3, 335, 19.9, 23.7),
    ("R", 333.4, 335.3, 34, 37.8),
    ("SERIAL NUMBER", 169.5, 186.8, 62.2, 64.1),
]:
    rtext(t, *q)
FCC = [
    "This device complies with",
    "part 15 of the fcc rules.",
    "Operation is subject to the",
    "following two conditions:",
    "(1) This device may not",
    "cause harmful interference,",
    "and:",
    "(2) This device must",
    "accept any interference",
    "received, including",
    "interference that may",
    "cause undesired operation.",
    "CAN ICES-3 (B)/",
    "NMB-3 (B)",
]
for i, (t, x1) in enumerate(
    zip(FCC, [243.6, 240.9, 244.2, 242.3, 241.4, 244.9, 223.4, 238.6, 241.4, 236.9, 239.2, 244.9, 235.3, 229.5])
):
    rtext(t, 219.4, x1, 8.9 + 2.56 * i - 0.85, 8.9 + 2.56 * i + 0.85)
for i, (t, x1) in enumerate(
    zip(
        [
            "Only use the power supply",
            "shipped with the mixer.",
            "Using any other supply",
            "could cause poor",
            "operation or damage.",
        ],
        [244.3, 240.9, 240.9, 235.5, 239.4],
    )
):
    rtext(t, 219.4, x1, 47.55 + 2.57 * i - 0.85, 47.55 + 2.57 * i + 0.85)
for x, runs in (
    (53.0, [(7.8, 73.6)]),
    (101.3, [(8.2, 42.9), (58, 73.7)]),
    (124.4, [(8, 73.7)]),
    (169.5, [(7.8, 22.3)]),
    (218.5, [(7.8, 41.4), (45.2, 65.8)]),
    (245.5, [(7.8, 41.4), (44.7, 59.2)]),
    (289.8, [(7.6, 22)]),
):
    for y0, y1 in runs:
        rline([(x, y0), (x, y1)], 0.5, "divider")
for x0, x1 in ((128.8, 149.2), (189.6, 210), (250, 270.2), (310, 330.2)):
    rline([(x0, 43.3), (x1, 43.3)], 0.5, "bar below the phono sockets")
# white bars that link left and right; the ends are hollow round the sockets
for bx, by, flat_lying in [(x + dx, 29.05, 0) for x in RX.values() for dx in (0, 14.1)] + [
    (85.8, 29.65, 0),
    (146.1, 57.8, 0),
    (206.6, 57.8, 0),
    (78.9, 63.0, 1),
]:
    hollow = [
        [round(7.05 - math.sqrt(5.68**2 - v * v), 3), v] for v in (2.85, 2.4, 1.8, 1.2, 0.6, 0.0, -0.6, -1.2, -1.8, -2.4, -2.85)
    ]
    q = hollow + [[-u, v] for u, v in reversed(hollow)]
    q = [[xr(bx + (u if flat_lying else v)), round(Hf - (by + (v if flat_lying else u)), 2)] for u, v in q]
    a, b = (2.14, 2.85) if flat_lying else (2.85, 2.14)
    Q.print(
        "printed_fill",
        rrect([bx - a, by - b, bx + a, by + b]),
        "RS+REARD",
        face="rear",
        color=WHITE,
        corner_r=0.05,
        outline=q,
        concave_ends_r=5.68,
        what="white bar that links left and right: 5.7 wide, 4.28 long, both ends hollow round the sockets",
    )
for x, _ in POSTS:
    rline([(x, 36.0), (x, 39.5)], 0.45, "earth sign, stem")
    for y, w_ in ((39.8, 6.3), (40.8, 4.4), (41.8, 2.3), (42.8, 1.3)):
        rline([(x - w_ / 2, y), (x + w_ / 2, y)], 0.45, "earth sign, bar")
# signal-flow signs beside the aux return sockets: key out and pressed, with lines to the words
for y0, y1 in ((13.8, 18.9), (31.0, 36.1)):
    Q.print(
        "printed_frame",
        rrect([55.8, y0, 57.9, y1]),
        "RS",
        face="rear",
        line_mm=0.4,
        corner_r=0.1,
        color=WHITE,
        what="sign: plug or key body",
    )
    rtri([(55.4, y1 + 0.6), (58.1, y1 + 0.6), (56.75, y1 + 3.2)], "sign: arrow head down")
for y0, y1 in ((14.7, 17.9), (32.0, 35.4)):
    rline([(59.4, y0 - 0.2), (60.0, y0 + 0.4), (60.7, y0), (68.6, y0)], 0.4, "sign: upper contact with its line to the word")
    rline([(60.9, y1 - 0.2), (61.6, y1 - 0.9), (62.5, y1), (68.6, y1)], 0.4, "sign: lower contact with its line to the word")
    rline([(65.3, y0), (65.3, y1 - 0.6), (64.2, y1 - 0.6)], 0.4, "sign: link between the two lines")
    dots([(xr(65.3), Hf - y0)], 0.9, "sign: joint", "RS", "rear")
# polarity sign below the DC inlet: minus on the outer ring, plus in the middle
rarc(113.8, 72.0, 2.7, 107, 433, 0.45, "polarity sign, outer ring, open at the right")
rarc(113.8, 72.0, 1.15, 0, 360, 0.3, "polarity sign, middle")
for p, q in (
    ((106.4, 72.0), (108.7, 72.0)),
    ((109.2, 72.0), (111.2, 72.0)),
    ((115.2, 72.0), (119.2, 72.0)),
    ((119.8, 72.0), (121.8, 72.0)),
    ((120.8, 71.0), (120.8, 73.0)),
):
    rline([p, q], 0.4, "polarity sign, minus, leads and plus")
# crossed-out bin: strokes of the builder's drawing, 1.142 times as large here
bin_ = lambda x, y: (7.0 + (x - 4.75) * 1.142, 8.4 + (y - 13.15) * 1.142)
for pts, w_, what in [
    ([(4.75, 13.15), (11.93, 20.33)], 0.25, "cross"),
    ([(11.93, 13.15), (4.75, 20.33)], 0.25, "cross"),
    ([(6.8, 14.7), (7.15, 19.28), (8.63, 19.28)], 0.2, "left side and floor"),
    ([(9.97, 14.7), (9.6, 18.3)], 0.2, "right side"),
    ([(6.6, 14.6), (10.4, 14.6)], 0.2, "rim"),
    ([(7.75, 14.08), (7.75, 13.78), (8.85, 13.78), (8.85, 14.08)], 0.12, "handle"),
    ([(8.88, 13.87), (9.97, 14.28)], 0.14, "lid"),
    ([(7.75, 16.08), (7.75, 15.76), (8.97, 15.76), (8.97, 16.08), (7.75, 16.08)], 0.12, "label"),
]:
    rline([bin_(*p) for p in pts], w_, "crossed-out bin, " + what, "RS+REARD")
bx, by = bin_(9.38, 19.13)
dots([(xr(bx), Hf - by)], 1.78, "crossed-out bin, wheel", "RS+REARD", "rear")
Q.print(
    "printed_fill",
    rrect([7.7, 17.1, 14.5, 18.9]),
    "RS",
    face="rear",
    color=WHITE,
    corner_r=0.05,
    what="bar below the crossed-out bin",
)
# altitude sign and steam sign, drawn as in the builder's drawing, larger
rarc(10.65, 54.1, 3.65, 0, 360, 0.4, "altitude sign, ring")
al = lambda x, y: (10.65 + (x - 8.35) * 1.22, 54.1 + (y - 55.08) * 1.22)
for x0, y0, x1, y1 in ([5.95, 53.4, 7.75, 55.4], [7.15, 52.55, 9.5, 55.4], [8.8, 53.4, 10.65, 55.4]):
    rtri([al(x0, y1), al(x1, y1), al((x0 + x1) / 2, y0)], "altitude sign, mountain")
p, q = al(5.95, 55.55), al(10.65, 56.65)
rtext("≤2000m", p[0], q[0], p[1], q[1], what="altitude sign, words")
st = lambda x, y: (10.4 + (x - 8.33) * 1.25, 69.05 + (y - 64.47) * 1.25)
rarc(10.4, 69.05, 3.7, 0, 360, 0.4, "steam sign, ring")
rline([st(6.32, 62.33), st(9.27, 65.17)], 0.4, "steam sign, slash")
for pts in (
    [(7.23, 62.3), (6.93, 62.83), (7.43, 63.58), (7.68, 64.17), (7.5, 64.67), (7.18, 64.92)],
    [(8.43, 62.3), (8.02, 62.75), (8.18, 63.33), (8.6, 63.83), (8.77, 64.25), (8.6, 64.83)],
    [(9.55, 62.3), (9.18, 62.75), (9.35, 63.33), (9.77, 63.92), (9.85, 64.33), (9.52, 64.92)],
):
    rline([st(*p) for p in pts], 0.2, "steam sign, steam")
for k in range(9):
    y = 65.28 + 0.26 * k
    u = math.sqrt(max(0.01, 2.96**2 - (y - 64.47) ** 2))
    rline([st(8.33 - u, y), st(8.33 + u, y)], 0.36, "steam sign, water: the ring is filled below its middle")
Q.brand(rrect([6.9, 23.3, 14.5, 28.6]), "RS", "approval mark: CE mark", face="rear")
Q.brand(rrect([6.0, 35.3, 15.8, 42.7]), "RS", "approval mark: RCM mark", face="rear")
Q.brand(
    rrect([336.6, 8.7, 344.0, 68.4]),
    "RS+RE",
    "turned maker lines at the right edge: builder name, its sign and place of making",
    face="rear",
)

# ---- the versions ----------------------------------------------------------------------------------------------------------------
P.extra["variants"] = [
    dict(
        name="MasterSounds Linear 4V, black (2018)",
        measured=True,
        note="this packet",
        sources=["TOP", "A0", "A1", "A7", "C5", "RE"],
    ),
    dict(
        name="MasterSounds Radius 4V (2018)",
        sources=["FM", "RS", "MCH"],
        measured="not here: a packet of its own (mastersounds-radius-4v); its rear and right wall were used for the shared panel and case",
        same=[
            "case, rear panel, side slots",
            "small knobs, isolator knobs, cue keys, toggles, meters, vents, LEDs",
            "right-hand side of the faceplate",
        ],
        differs=[
            "Rotary channel faders with large knobs in place of the line faders.",
            "Other feet on the maker's pictures: about 38 mm across and 7.5 mm high.",
        ],
    ),
]
P.extra["poses"] = dict(
    note="pointer angles ("
    + CLOCK
    + ") as on the maker's top picture, which assembly.json shows: switched on, line faders down, RIAA / LINE and SPLIT keys pressed, CUE rings lit. The angles of the lower left stops were read to +-5 degrees",
    TOP=POSES,
    fader_y=dict(TOP=yt(257.0), test_photos=yt(197.4)),
    crossfader_x=dict(TOP=294.5, test_photos=274.2),
    meter_needles=dict(TOP=[21.4, 21.4]),
)

# ---- checks ---------------------------------------------------------------------------------------------------------------------
P.check(
    "depth of the faceplate: outline on the straight top picture, edges straightened, scaled on the published width of 350",
    282.0,
    282,
    "SPEC",
    0.6,
)
P.check("height: faceplate and case without the feet, against the printed 80 mm", PLATE + CASE, 80, "SPEC", 3)
P.check("isolator knob, against the 25 mm of the test", 26.34, 25, "BONEDO", 6)
P.check("small knob, against the same knob type", 19.8, 19.5, "KNOB_F", 2)
P.check("medium knob, against the same knob type", 26.34, 26.8, "KNOB_D", 2)
P.check("meter window outside, against the clear housing on the two.valve", 36.0, 36.2, "M2FLAT", 1.5)
P.check("phono sockets, left to right pair, against the builder's drawing", 14.1, 14.0, "REARD", 1.5)
P.check("XLR collar, against the data sheet drawing", 22.2, 22.0, "XLRD", 1.5)

# ---- proof and words -------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{WORK}/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note="Black gloss knobs on a black plate: the search often locks on a reflection inside the knob. Screws, keys, slots, rings and every printed mark were also read one by one: see the overlays.",
    )
for key, f in (("A0", "a0"), ("A7", "a7"), ("A1", "a1"), ("RE", "re")):
    if os.path.exists(f"{WORK}/cam-{f}.json"):
        P.camera_file(key, f"work/cam-{f}.json")
P.gaps = [
    "Places on the top count from the outline of the faceplate, taken on the maker's straight top picture at half height of the step to the white ground, rim included; one lens term straightens the edges. On the test photo A0 the rear, left and right edge fall on that outline within 0.3 mm and the bright front rim lies at y 282.2 to 282.6. The Radius 4V has the same plate: both layouts agree within 0.35 mm in y (Master and Add Mix knob 0.3, Trim 0.3, EQ 0.2, LEDs, toggles, isolator, meters and screws 0.15 or less) and within 0.35 mm in x, only the PRE keys of channels 3 and 4 stand 0.4 and 0.5 mm apart in x. On the two straight pictures themselves the TRIM rings stand 0.2 mm further forward and the EQ rings 0.3 mm further back on the Radius 4V; whether the print or the picture differs is open. Take y places as +-0.35 mm.",
    "Bottom picture: none found anywhere (maker, press, shops, tests), neither of this mixer nor of the Radius 4V. bonedo says four screwed-on feet, 35 mm across. Vents or a label in the base are not known; the front feet are placed as a mirror of the rear pair.",
    "Left side picture: none found. The left wall is drawn as the mirror image of the right one, which this mixer's own test photo shows in part and the sister with the same case in full.",
    "Inside picture: none found. Valves, boards and the bodies of the faders are not measured; the fader stems, the fader bodies and the crossfader body are usual sizes (est), each with one picture that shows a glint or a dark strip of it.",
    "Power supply: seen on one photo of the box contents only; its size is an estimate and it is left off in the normal view.",
    "Height: the manual prints 80 mm. The photos give 78.0 mm for faceplate and case and about 5 mm for the feet, so 83.2 mm from the desk to the faceplate (+-1); the isolator knobs reach 100.2 mm. The printed value fits only without feet.",
    "Feet: their height (5.2 +-1 mm) and distance from the rear edge (25 +-5 mm) come from one hand-cut rear photo.",
    "Side outlines of knobs, keys, toggles, meters, sockets and screws are those of the two.valve of the same builder, measured there on six solved photos. Here they were checked on this mixer's photos: knob discs 14.8 to 15.3 mm above the plate, crossfader cap 15.7 to 16.7 mm high, meter window 36.0 mm.",
    "Pre keys and Mic On keys: only one position seen; the travel is an estimate. The height of the pressed SPLIT key comes from one low front photo (+-0.5 mm); the pressed RIAA / LINE key is set to the same height (est).",
    "XLR female: how far the latch and the collar stand out is an estimate, no picture from the side.",
    "Crossfader scale: the bars under the cap were read on the test photos, where the cap stands at the other end.",
    "Rear screws of the side walls: on no picture of this mixer, taken over from the two.valve.",
    "Lit red points in the vents: the light sits below the sheet; its place is not known.",
    "Used listings: none found by search; pages that turn the tool away were left alone.",
]
P.brief = dict(
    summary="A flat black desktop mixer, 350 x 282 mm: a folded sheet case with three long slots in the side walls, a 1.7 mm fine-grained black faceplate, 28 gloss black scooped knobs with spun aluminium discs, four line faders with dished rubber caps, two round VU meters and four seven-slot valve vents.",
    start_from="mastersounds-two-valve-mk2: small and medium knob, cue key, meters, toggle, split and pre key, LEDs, vent slots, crossfader cap, screws, phono, jack and XLR male sockets, power switch, DC inlet, earth post and clip are the same pieces. The Radius 4V shares case, rear panel and everything on the faceplate but the channel faders.",
    new_shapes=[
        "Channel fader cap: a dark grey rubber saddle with two crests, a dish of flat strips and a white line (fader_cap).",
        "Case 350 mm wide with three long slots in each side wall (case, case_side) and its rear panel (rear_panel).",
        "XLR female socket with an oval metal latch (xlr_female).",
        "Perforated sheet with 2 mm holes, 3.5 mm apart (vent_mesh).",
        "Flat rubber foot, 35 mm (foot).",
    ],
)
P.play = [
    "AUX: sends the channel to an outside effect; PRE key pressed = before the fader, out = after it.",
    "TRIM: input gain. RIAA / LINE key: out = turntable, pressed and lit = line.",
    "HIGH, MID, LOW: channel EQ, -20 to +6 dB at 5 kHz, 1 kHz and 100 Hz.",
    "CUE: sends the channel to the headphones, ring lights red.",
    "X / Y toggle: sends the channel to one side of the crossfader; middle = off.",
    "Level LEDs: channel level from -25 to peak.",
    "Line faders: channel level, up = full.",
    "Isolator HIGH, MID, LOW: cut a band completely or lift it up to +12 dB, on the whole mix.",
    "MASTER and BOOTH: output levels. PHONES: headphone level. ADD MIX: blends cue and master in the headphones. SPLIT: cue on one ear, master on the other.",
    "Crossfader blends X and Y; X FADE CONTOUR changes its curve from soft to sharp.",
    "VU meters: CUE on the left, MIX on the right.",
    "Mic On keys on the rear switch the microphones to channels 1 and 2 in place of their phono input.",
]
if __name__ == "__main__":
    OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ok = P.write(OUT)
    sys.exit(0 if ok else 1)
