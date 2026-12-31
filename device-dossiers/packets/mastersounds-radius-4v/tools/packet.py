"""MasterSounds Radius 4V (2018, built by Union Audio) packet.
Run:  /home/user/envs/measure/bin/python tools/packet.py [out folder]      (needs the private raw folder; see sources.json)

Own pictures: maker photo from the front right corner (HERO, camera solved on 303 marks, 0.07 mm), straight top pictures of the Radius 4V
(TOPR) and of the Linear 4V (TOPL, sharper; the same faceplate: 594 marks agree within 0.1 mm, only the faders and the model name differ),
rear photo (REAR). Knobs, keys, meters and sockets are the ones of the sister mixer two.valve / Two Valve MK2, which was measured before on
big pictures (keys S_...): each was laid over this mixer's own pictures before it was taken over.
Places: mm on the faceplate, origin rear-left corner, x right, y toward the player. Heights of pieces count from the faceplate."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
import kit as _kit

ID = "mastersounds-radius-4v"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
WORK = f"{P.raw}/work"
read = lambda name: json.load(open(f"{WORK}/{name}"))

# ---- sources: this mixer ---------------------------------------------------------------------------------------------------
MAN = "manual/MasterSounds_4V_manual_A5_AW.pdf"
P.source("SPEC", MAN, page=11, title="MasterSounds 4V user guide p.11: size and weight, Radius 4V and Linear 4V")
P.source("MOVER", MAN, page=4, title="MasterSounds 4V user guide p.4: overview of the top")
P.source("MCH", MAN, page=5, title="MasterSounds 4V user guide p.5: channel controls")
P.source("MMAS", MAN, page=6, title="MasterSounds 4V user guide p.6: master section, isolator")
P.source("MXF", MAN, page=7, title="MasterSounds 4V user guide p.7: crossfader, meters, headphones")
P.source("MREAR", MAN, page=8, title="MasterSounds 4V user guide p.8: rear panel")
P.source(
    "HERO",
    "photo/factmag_mastersounds-radius-4v.jpg",
    title="Maker photo, Radius 4V from the front right corner, 1280 px, uncropped",
    tag="photo",
    tol=0.3,
)
P.source("BPM", "photo/bpmmusic_MasterSounds-blog.jpg", title="The same maker photo, cropped, 1420 px")
P.source(
    "TOPR",
    "photo/futuremusic_MasterSounds-RADIUS-4V-DJ-Mixer-Top.jpg",
    title="Maker picture, Radius 4V straight from above, 2.17 px per mm",
    tag="photo",
    tol=0.3,
)
P.source(
    "TOPL",
    "photo/djworx_Linear-4V-overhead-July-18-V2.jpg",
    title="Maker picture, Linear 4V straight from above, 4.0 px per mm: the same faceplate with line faders",
    tag="photo",
    tol=0.2,
)
P.source("REAR", "photo/pcdn_radius4vrear.jpg", title="Maker photo, Radius 4V, rear panel, 1900 px", tag="photo", tol=0.3)
P.source(
    "REARF", "photo/futuremusic_MasterSounds-RADIUS-4V-DJ-Mixer-back.jpg", title="Maker photo, Radius 4V, rear panel, second copy"
)
P.source("PAIR", "photo/pcdn_mastersounds-radius-4v-linear-4v.jpg", title="Radius 4V and Linear 4V side by side")
P.source(
    "FXSET",
    "photo/pcdn_Effects_plus_Mixer_overhead_July_18_1024x1024_2x.jpg",
    title="Maker picture, mixer with its effects unit from above",
)
L4 = "photo/bonedo_"
P.source(
    "B00",
    L4 + "00_Master_Sounds_Linear_4V.jpg",
    title="bonedo test photo, Linear 4V (same case) from the front and above, 2032 px",
)
P.source("B01", L4 + "01_Master_Sounds_Linear_4V.jpg", title="bonedo test photo, Linear 4V (same case), front wall, 2032 px")
P.source(
    "B02",
    L4 + "02_Master_Sounds_Linear_4V.jpg",
    title="bonedo test photo, Linear 4V (same rear panel), rear, 2032 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "B04", L4 + "04_Master_Sounds_Linear_4V.jpg", title="bonedo test photo, Linear 4V, channel strips from above, switched off"
)
P.source(
    "B05", L4 + "05_Master_Sounds_Linear_4V.jpg", title="bonedo test photo, Linear 4V, master section from above, switched off"
)
P.source("B007", L4 + "007_Master_Sounds_Linear_4V.jpg", title="bonedo test photo, Linear 4V at an angle, switched on")
P.source(
    "B08", L4 + "08Neu__Master_Sounds_Linear_4V.jpg", title="bonedo test photo, Linear 4V: isolator knobs, vents, cue key close"
)
P.source("B09", L4 + "09_Master_Sounds_Linear_4V.jpg", title="bonedo test photo, Linear 4V: both meters lit, yellow")
P.source("B11", L4 + "11_Master_Sounds_Linear_4V.jpg", title="bonedo test photo, Linear 4V: both meters lit red in the dark")
P.source("PSUA", "photo/djworx_Power-Unit-angled-July-18.jpg", title="Maker picture, LinearPOWER supply (sold separately)")
P.source(
    "BONL",
    url="https://www.bonedo.de/artikel/mastersounds-linear-4v-test/",
    title="bonedo review of the Linear 4V (same housing)",
    kind="page",
)
P.source(
    "DJTT",
    url="https://djtechtools.com/2018/07/18/mastersounds-radius-4v-linear-4v/",
    title="DJ TechTools, 18 July 2018: launch of Radius 4V and Linear 4V",
    kind="page",
)
P.source(
    "FACT",
    url="https://factmag.com/2018/07/18/mastersounds-radius-4v-rotary-mixer",
    title="FACT, 18 July 2018: launch of the Radius 4V",
    kind="page",
)

# ---- sources: sister mixers, parts and norms --------------------------------------------------------------------------------
P.source(
    "S_TOP",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
    page=8,
    title="two.valve / four.valve user guide p.8: top view drawing (a picture inside the pdf, 5.10 px per mm)",
    kind="manual",
    tag="drw",
    tol=0.2,
)
P.source(
    "REARD",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/Orbit_LE_User_Guide_Issue_1.pdf",
    page=8,
    title="orbit LE user guide p.8: rear view drawing, the same rear panel as the two.valve (12.19 px per mm)",
    kind="manual",
    tag="drw",
    tol=0.15,
)
P.source(
    "LEFX",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/Orbit_LE_fx_User_Guide_Issue_1.pdf",
    page=8,
    title="orbit LE fx user guide p.8: top view drawing with the rear parts and the same three knob sizes (12.2 px per mm)",
    kind="manual",
    tag="drw",
    tol=0.2,
)
P.source(
    "GREAR",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
    page=16,
    title="two.valve / four.valve user guide p.16: rear panel connections",
    kind="manual",
)
P.source(
    "GCH",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
    page=10,
    title="two.valve / four.valve user guide p.10: channel controls (aux, pre, trim, RIAA/Line)",
    kind="manual",
)
P.source(
    "GCUE",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
    page=12,
    title="two.valve / four.valve user guide p.12: cue key, X fader switch, channel fader",
    kind="manual",
)
P.source(
    "GXF",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
    page=14,
    title="two.valve / four.valve user guide p.14: crossfader, contour, meters, headphones socket",
    kind="manual",
)
P.source(
    "SPEC",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
    page=19,
    title="two.valve / four.valve user guide p.19: dimensions and weight",
    kind="manual",
)
P.source(
    "S_FLAT",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/two_valve.png",
    title="Maker picture, black two.valve straight from above, 2048 px",
    kind="photo",
    tag="photo",
    tol=0.3,
)
P.source(
    "S_HERO",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/two-valve_front34.png",
    title="Maker picture, black two.valve, three-quarter view from the front left, 2048 px",
    kind="photo",
    tag="photo",
    tol=0.3,
)
P.source(
    "S_REAR",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/Two-ValveRear.png",
    title="Maker picture, black two.valve, rear panel, 2048 px",
    kind="photo",
    tag="photo",
    tol=0.3,
)
P.source(
    "SIGTOP",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valvetop.png",
    title="Maker picture, signature edition from above, 3832 px",
    kind="photo",
)
P.source(
    "SIGTOP2",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valvetop2.png",
    title="Maker picture, signature edition, close view of faders, cue keys and crossfader, 4924 px",
    kind="photo",
)
P.source(
    "SIGF",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valvefront.png",
    title="Maker picture, signature edition, front view from above, 4124 px",
    kind="photo",
)
P.source(
    "SIGF2",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valvefront2.png",
    title="Maker picture, signature edition, low front view, 4391 px",
    kind="photo",
)
P.source(
    "SIGL",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valveleft.png",
    title="Maker picture, signature edition from the left, 4686 px",
    kind="photo",
)
P.source(
    "SIGL2",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valveleft2.png",
    title="Maker picture, signature edition from the front left, close, 5112 px",
    kind="photo",
)
P.source(
    "SIGR",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valveright.png",
    title="Maker picture, signature edition from the right, 4682 px",
    kind="photo",
)
P.source(
    "SIGR2",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valveright2.png",
    title="Maker picture, signature edition from the front right, close, 5311 px",
    kind="photo",
)
P.source(
    "SIGREAR",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signature_two.valve_rear.png",
    title="Maker picture, signature edition, rear, 3613 px",
    kind="photo",
)
P.source(
    "THOFF",
    url="https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/21636833.jpg",
    title="Shop studio photo, black two.valve from above, switched off, 3000 x 3730 px",
    kind="photo",
)
P.source(
    "THON",
    url="https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/21636818.jpg",
    title="Shop studio photo, black two.valve from above, switched on, 3000 x 3643 px",
    kind="photo",
)
P.source(
    "THREAR",
    url="https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/21636823.jpg",
    title="Shop studio photo, black two.valve, rear, 3000 px: edge of the sheet, folds and corner cuts",
    kind="photo",
)
P.source(
    "BOLEFT",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/MasterSounds_Two_Valve_MK2_DJ-Mixer_Test/00_MasterSounds_Two_Valve_MK2_DJ-Mixer_Test_Review-72780.jpg",
    title="bonedo test photo, MasterSounds unit from the front left, 2032 px: left wall, Split key pressed and lit",
    kind="photo",
)
P.source(
    "BORIGHT",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/MasterSounds_Two_Valve_MK2_DJ-Mixer_Test/07_MasterSounds_Two_Valve_MK2_DJ-Mixer_Test_Review-72789-1024x614.jpg",
    title="bonedo test photo, MasterSounds unit from the right: the whole right wall",
    kind="photo",
)
P.source(
    "BO26F",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo/2026/11/06_Union_Audio_Two_Valve_Test.jpg",
    title="bonedo test photo, Union Audio unit of 2026, 2032 px: front wall with vent holes and two phones sockets",
    kind="photo",
)
P.source(
    "BOGLOW",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo/2026/11/21_Union_Audio_Two_Valve_Test.jpg",
    title="bonedo test photo, Union Audio unit: red light behind the valve vents, +6 LED lit orange, toggles left and right",
    kind="photo",
)
P.source(
    "BOLEDS",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo/2026/11/22_Union_Audio_Two_Valve_Test.jpg",
    title="bonedo test photo, Union Audio unit: green LEDs lit, cue key off, crossfader cap with white line",
    kind="photo",
)
P.source(
    "MSHPF",
    url="https://cdn.shopify.com/s/files/1/1886/6073/files/Bk_HPF_Detail.jpg",
    title="MasterSounds Two Valve MK2, close: high-pass knob from the side, vent slots, toggle",
    kind="photo",
)
P.source(
    "MSXF",
    url="https://cdn.shopify.com/s/files/1/1886/6073/files/Two_valve_MK2_silver_detail.jpg",
    title="MasterSounds Two Valve MK2, close: crossfader cap, slot and screws",
    kind="photo",
)
P.source(
    "MSVU",
    url="https://cdn.shopify.com/s/files/1/1886/6073/files/TWOVALVEBLACK_CLOSE_2.jpg",
    title="MasterSounds Two Valve MK2, close: both meters lit, window edge, knobs",
    kind="photo",
)
P.source(
    "MSPLATE",
    url="https://cdn.shopify.com/s/files/1/1886/6073/files/two-valve-mk2-red-faceplate-770036.jpg",
    title="MasterSounds Two Valve MK2, bare faceplate: every hole",
    kind="photo",
)
P.source(
    "MSWALL",
    url="https://cdn.shopify.com/s/files/1/1886/6073/articles/seriously-warm-and-wonderfully-mellow-musictechcom-choice-award-for-valve-mk2-1565992.jpg",
    title="MasterSounds Two Valve MK2, black and blue: left wall with vent holes, front wall",
    kind="photo",
)
P.source(
    "MS4ANG",
    url="https://s11234.pcdn.co/wp-content/uploads/2023/04/r4v-innofader-black-angle.jpg.optimal.jpg",
    title="MasterSounds Four Valve MK2 (sister), front corner close: crossfader cap with white line, phones socket, fader knob from the side",
    kind="photo",
)
P.source(
    "E6DIM",
    url="https://cdn.shopify.com/s/files/1/0622/0657/4730/files/Elara_6_User_Guide_Iss_1.pdf",
    page=18,
    title="elara.6 (sister mixer) user guide p.18: drawing with sizes; the same round feet, 8.00 mm high, 25 mm from the front and rear edges",
    kind="manual",
    tag="drw",
    tol=0.4,
)
P.source(
    "E6UNDER",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedoapp/uploads/2025/01/10_Union_Audio_elara_6-2048x1205.jpg",
    title="bonedo test photo, elara.6 (sister mixer) from below: the same type of round foot with its recess and screw, a field of vent holes in the base",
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
    "KNOBPIC_C",
    url="https://pro.maplin.co.uk/cdn/shop/files/dd4c4bf7-3849-4ea8-9da2-33d2acdce798_1200x1200.jpg",
    title="RN-99C knob on its own, close (type of the channel fader knob)",
    kind="photo",
)
P.source(
    "CUEDRW",
    url="https://www.sparkfun.com/media/wysiwyg/SPDTLEDRingPushbutton-Dimensions.png",
    title="Drawing with sizes of a 16 mm ring-lit metal push button: bezel 17.97, thread 15.86, 30.98 long",
    kind="photo",
    tag="drw",
    tol=0.2,
)
P.source(
    "MS4TOP",
    url="https://cdn.shopify.com/s/files/1/1886/6073/articles/valve-mk2-is-here-1955203.jpg",
    title="MasterSounds Four Valve MK2 (sister), black, from above: all ten level LEDs of channel 2 lit",
    kind="photo",
)
P.source(
    "MS4SIDE",
    url="https://cdn.shopify.com/s/files/1/1886/6073/files/R4VMK2_SIL_SIDE_1.jpg",
    title="MasterSounds Four Valve MK2, silver, left wall with vent holes",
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
    "BONEDO",
    url="https://www.bonedo.de/artikel/mastersounds-two-valve-mk2-dj-mixer-test/",
    title="bonedo review of the MasterSounds Two Valve MK2 (230 x 283 x 84 mm, 3.3 kg; four large feet, vent holes in the underside)",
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
own = lambda v, how=None, tol=0.25: photo(v, "TOPL+TOPR", how, tol)  # the two straight top pictures, mean, corrected for height
hero_ = lambda v, how=None, tol=0.3: photo(v, "HERO", how, tol)
rear_ = lambda v, how=None, tol=0.3: photo(v, "REAR+B02", how, tol)
top = lambda v, how=None, tol=0.2: drw(v, "S_TOP", how, tol)
rd = lambda v, how=None, tol=0.15: drw(v, "REARD", how, tol)
flat = lambda v, how=None, tol=0.25: photo(v, "S_FLAT", how, tol)
SIX = "SIGF+SIGF2+SIGL+SIGL2+SIGR+SIGR2"  # six solved photos of the sister mixer: outlines were fitted on all of them together
fit = lambda v, how=None, tol=0.15: photo(v, SIX, how, tol)
SAME = "Same part as on the two.valve: laid over this mixer's own pictures it fits (see checks)."


def box(x0, y0, x1, y1, src="TOPL", tag="photo", tol=0.2, name="word box"):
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
W = pub(350, "SPEC")
D = pub(282, "SPEC")
PLATE, FOOT = photo(2.0, "HERO", "front edge of the faceplate, the same as on the two.valve", 0.2), photo(
    6.6, "REAR", "lowest edge of both rear feet on the solved rear photo; the unloaded foot of this type is drawn 8.0", 0.8
)
CASE = photo(76.0, "HERO+REAR", "case below the faceplate; front wall of the solved photo 75 to 76", 0.7)
H = PLATE + CASE + FOOT
P.identity = dict(
    brand="MasterSounds",
    model="Radius 4V",
    maker="Union Audio for MasterSounds, England",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=tp(2018, "DJTT", "launch on 18 July 2018"),
    status="discontinued; followed by the Four Valve MK2",
    measured_version="black Radius 4V of the maker pictures of 2018",
    naming='Show as "in the style of a 4-channel valve rotary mixer"; never as the maker\'s product.',
    colours=["black"],
)
FEET = [(30.0, 25.0), (320.0, 25.0), (30.0, 257.0), (320.0, 257.0)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.7, "TOPL", "corner of the faceplate", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(80, "SPEC", "printed 80 mm; fits case and faceplate without feet and knobs (78)"),
        weight_kg=pub(4.75, "SPEC"),
        packed_mm="460 x 360 x 180",
        packed_weight_kg=pub(6.3, "SPEC"),
    ),
    measured=dict(
        faceplate_mm=PLATE,
        case_mm=CASE,
        overall_height_with_fader_knobs_mm=H + hero_(19.0, "top of the channel fader knobs", 0.4),
        front_socket_stands_out_mm=hero_(7.6, "mouth of the phones socket", 0.5),
        rear_sockets_stand_out_mm=drw(7.55, "LEFX", "head of the earth posts", 0.5),
    ),
    feet=dict(
        count=4,
        diameter_mm=38.1,
        centres_mm=[list(f) for f in FEET],
        note="the rear pair is read from behind on the solved photo (29.5 and 29.2 mm from the ends); how far the feet stand from the front and rear edges, and the front pair, are not on any picture: placed 25 mm from the edges as the maker draws them on the elara.6",
    ),
    engine=dict(
        body_color="#232226",
        face_color="#232226",
        top_color="#1f1e22",
        legend_color="#e9ebee",
        legend_dim_color="#e9ebee",
        top_roughness=0.62,
        top_metalness=0.0,
        body_roughness=0.55,
        top_plate_mm=2.0,
        top_plate_color="#1f1e22",
    ),
)
P.materials = [
    dict(
        part="faceplate",
        material="aluminium (as on the two.valve; not stated for this one), 2 mm",
        finish="black powder coat with a fine grain, white print",
        color="#1f1e22",
        src="TOPL+HERO",
    ),
    dict(
        part="case", material="folded sheet metal, about 1.2 mm", finish="fine matt black coat", color="#232226", src="HERO+REAR"
    ),
    dict(
        part="knobs",
        material="phenolic plastic, high gloss black, spun aluminium inlay",
        finish="gloss",
        color="#0e0e10",
        src="KNOBSCI+HERO",
    ),
]
P.specs = dict(
    power="external supply, 18 to 19 V DC, 50 W (guide); the panel prints DC 18-19V 30W MAX; LinearPOWER supply as an option",
    valves="four valves, one behind each vent field",
    weight_kg=pub(4.75, "SPEC"),
    packed="460 x 360 x 180 mm, 6.3 kg",
    eq="High 5 kHz, Mid 1 kHz, Low 100 Hz, -20 / +6 dB",
    isolator="350 Hz and 3.5 kHz, off to +12 dB",
    headphones="800 mW into 32 ohm",
    crossfader="Penny & Giles (guide)",
)
P.io = [
    dict(panel="rear", what="MASTER OUT, XLR male", count=2),
    dict(panel="rear", what="AUX RETURN / INSERT, 6.35 mm", count=2),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm", count=2),
    dict(panel="rear", what="AUX OUT, 6.35 mm", count=2),
    dict(panel="rear", what="PHONO and LINE in for four channels, RCA", count=16),
    dict(panel="rear", what="RECORD OUT, RCA", count=2),
    dict(panel="rear", what="MIC 1 and MIC 2, XLR female", count=2),
    dict(panel="rear", what="18 to 19 V DC inlet", count=1),
    dict(panel="rear", what="earth posts", count=2),
    dict(panel="front", what="phones, 6.35 mm", count=1),
]

# ---- case pieces -----------------------------------------------------------------------------------------------------------
Wf, Df, Hf, Zf = float(W), float(D), float(H), float(FOOT)
xb = lambda v: Wf - v  # the rear is measured from behind: x counted from the viewer's left
ZT = Hf - float(PLATE)
DZ = Zf - 8.0  # the drawing of this case type stands on 8.0 mm feet
T, YE, ZW = 1.2, 279.6, round(83.7 + DZ, 2)  # sheet; front end of the side walls; top of the walls (0.3 mm below the faceplate)
SLOT_X, SLOT_Y = (10.6, 339.4), 11.0  # relief slots beside the folds, 1 mm wide, down to 4.95 below the faceplate top
SIDE_Y, SIDE_Z = (37.7, 106.8), (-16.4, -22.5, -28.6)  # three vent slots, 3 mm wide, below the faceplate top
u_outside = [[0.0, ZW]] + arc_pts(2.4, Zf + 2.4, 2.4, 180, 270) + arc_pts(Wf - 2.4, Zf + 2.4, 2.4, -90, 0) + [[Wf, ZW]]
u_inside = [[Wf - T, ZW]] + arc_pts(Wf - 2.4, Zf + 2.4, 1.2, 0, -90) + arc_pts(2.4, Zf + 2.4, 1.2, 270, 180) + [[T, ZW]]
front_sheet = (
    [
        [0.0, round(10.7 + DZ, 2)],
        [2.35, round(10.7 + DZ, 2)],
        [2.35, round(10.4 + DZ, 2)],
        [Wf - 2.35, round(10.4 + DZ, 2)],
        [Wf - 2.35, round(10.7 + DZ, 2)],
        [Wf, round(10.7 + DZ, 2)],
    ]
    + arc_pts(Wf - 1.4, ZW - 1.4, 1.4, 0, 90)
    + [
        [339.9, ZW],
        [339.9, round(81.05 + DZ, 2)],
        [338.9, round(81.05 + DZ, 2)],
        [338.9, round(81.3 + DZ, 2)],
        [11.1, round(81.3 + DZ, 2)],
        [11.1, round(81.05 + DZ, 2)],
        [10.1, round(81.05 + DZ, 2)],
        [10.1, ZW],
    ]
    + arc_pts(1.4, ZW - 1.4, 1.4, 90, 180)
)
P.part(
    "case",
    "Case tray: base, front wall and folds",
    "chassis",
    dict(w=W, d=D, h=CASE),
    dims=dict(
        sheet=photo(T, "SIGREAR+REAR", "edge of the sheet round the rear opening", 0.3),
        lower_edge_outer_r=rear_(2.4, "fold between base and walls", 0.5),
        lower_edge_inner_r=rd(1.2, "fold between base and walls", 0.3),
        upper_fold_r=hero_(2.4, "bright line along the upper edge of the front wall and of the right wall", 0.6),
        upper_fold_depth=est(11.5, "the faceplate screws stand 6 mm from the edge, in the middle of the folded strip", 2),
        gap_under_faceplate=hero_(0.3, "dark line between faceplate and case", 0.2),
        front_sheet_from_y=hero_(280.8, "inner face of the front wall; its end shows beside the right wall", 0.5),
        front_corner_joint_w=hero_(1.2, "open dark joint between the end of the side wall and the front wall", 0.4),
        front_lower_corner_cut_w=photo(
            2.35,
            "SIGF2+S_HERO",
            "the lower fold of the front stops this far from both ends; on the hero this corner lies outside the picture",
            0.4,
        ),
        front_lower_corner_cut_h=photo(2.7, "SIGF2+S_HERO", "", 0.4),
        front_upper_corner_r=hero_(1.4, "outer upper corners of the front wall", 0.5),
        relief_slot_w=hero_(1.0, "small slots beside the folds", 0.3),
        relief_slot_h=hero_(2.95, "below the underside of the faceplate", 0.4),
        front_slot_x_left=photo(SLOT_X[0], "B01", "slot, mirror image of the right one", 0.6),
        front_slot_x_right=hero_(SLOT_X[1], "slot centre", 0.4),
        inside_w=est(347.6, "350 less two sheets", 0.6),
        inside_d=est(279.4, "from the rear panel to the front wall", 0.8),
        inside_h=est(74.5, "from the base to the folds", 0.6),
        rear_opening_w=rear_(345.6, "opening for the rear panel, x 2.2 to 347.8", 0.6),
        rear_opening_h=rear_(73.6, "", 0.6),
        front_socket_hole_dia=est(9.6, "hole for a 9.5 mm threaded bush", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="x from the left edge, z from the desk",
        seen_from_front=front_sheet,
        seen_from_behind=u_outside + u_inside,
        c="photo",
        src="HERO+REAR+REARD",
        tol=0.5,
    ),
    look=dict(type="chassis"),
    material="painted sheet metal (steel or aluminium is not stated)",
    colour="#232226",
    finish="fine matt black coat, smoother than the faceplate; looks dark violet grey in studio light",
    detail=[
        "One folded sheet: base, front wall and both side walls. The side walls are listed as a piece of their own (case_side) because of their vents.",
        "The faceplate lies on top and covers the case to its outer edge; a dark gap of about 0.3 mm runs round under it.",
        "The upper edges of front and side walls are folded inward (r 2.4), so a soft highlight runs along under the faceplate. The folds end at small slots 1 mm wide: two in the front wall, and one in each side wall near the rear (as on the two.valve).",
        "The front wall covers the ends of the side walls; behind its 1.2 mm edge stands an open dark joint of about 1 mm.",
        "The front wall is plain: only the phones socket, no printing, no vents.",
        "The rear is open; the rear panel is a folded sheet of its own that closes it.",
    ],
    refs=[
        ("HERO", "front wall, right corner, gap, slot, joint"),
        ("B01", "front wall, whole width"),
        ("B00", "front wall and faceplate"),
        ("REAR", "case outline from behind"),
        ("REARD", "the same construction as a drawing"),
        ("SIGF2", "lower corner on the two.valve, close"),
        ("SPEC", "size and weight"),
    ],
    build=[
        "Fold base and walls from 1.2 mm sheet, outer radius 2.4 mm.",
        "Front wall with its two slots and the socket hole; lower corners open.",
        "Fold the upper edges inward 11.5 mm.",
        "Leave the rear open for the panel.",
    ],
    unknown=["vents or labels in the base: no picture from below"],
)
P.part(
    "case_side",
    "Case side wall with three long vent slots (right; the left one is its mirror image)",
    "panel",
    dict(
        w=hero_(YE, "from the rear edge to the open joint at the front", 0.6),
        d=hero_(73.3, "from the lower fold to the gap under the faceplate", 0.6),
        hgt=hero_(73.3, "from the lower fold to the gap under the faceplate", 0.6),
        h=photo(T, "SIGREAR+REAR", "sheet", 0.3),
    ),
    dims=dict(
        vent_slots=hero_(3, "counted on the right wall", 0),
        vent_slot_w=hero_(3.0, "2.7 to 3.3 at seven places", 0.3),
        vent_slot_len=hero_(69.1, "over the round ends", 0.6),
        vent_slot_pitch=hero_(6.1, "slot to slot", 0.15),
        vent_first_y=hero_(SIDE_Y[0], "rear end of the slots, from the rear edge", 0.6),
        vent_last_y=hero_(SIDE_Y[1], "front end", 0.5),
        vent_rows_below_faceplate_top="16.4, 22.5 and 28.6 mm (+-0.3)",
        relief_slot_y=photo(
            SLOT_Y, "MSWALL+BORIGHT", "slot of the two.valve; on this mixer the place lies outside the pictures", 1.0
        ),
        upper_fold_r=hero_(2.4, "along the upper edge", 0.6),
        upper_fold_depth=est(10.5, "reaches past the faceplate screws at x 6", 2),
        screw_hole_dia=est(5.6, "countersunk head sits flush in it", 0.4),
        screw_y=photo(6.2, "MSWALL+BORIGHT", "as on the two.valve; not on a picture of this mixer", 1.0),
    ),
    look=dict(type="panel"),
    material="painted sheet metal, one sheet with the base",
    colour="#232226",
    finish="fine matt black coat",
    detail=[
        "Three slots with round ends, one above the other, in the rear half of the wall: the first two.valve generation has round holes there, this mixer has slots.",
        "Measured on the right wall of the solved maker photo. No picture shows the left wall: it is drawn as the mirror image.",
        "Two flush countersunk Torx screws near the rear edge hold the folded sides of the rear panel; that is how the two.valve is built, here the place is outside every picture.",
        "Through the slots one sees only the dark inside.",
    ],
    refs=[
        ("HERO", "right wall with its three slots"),
        ("BPM", "the same, 1.14 times larger"),
        ("MSWALL", "wall of the two.valve: slot, screws, front joint"),
        ("BORIGHT", "wall of the two.valve from the right"),
    ],
    build=[
        "Flat sheet with three slots 69.1 x 3 mm and two screw holes, open relief slot, upper fold in front of it.",
        "Mirror it for the left side.",
    ],
    unknown=["left wall"],
)
P.part(
    "top_cover",
    "Faceplate (top cover)",
    "plate",
    dict(w=W, d=D, h=PLATE),
    dims=dict(
        corner_r=photo(1.7, "TOPL", "corners of the faceplate", 0.4),
        edge_round=hero_(0.5, "upper edge all round; it makes the thin bright line along the edge", 0.2),
        plate_screw_hole_dia=own(5.95, "dark ring round the screw heads", 0.3),
        pot_hole_dia=photo(
            7.2, "MSPLATE", "holes for the small and medium knobs, as on the bare plate of the Two Valve MK2", 0.3
        ),
        fader_pot_hole_dia=photo(8.2, "MSPLATE", "holes of the channel faders", 0.3),
    ),
    look=dict(type="plate"),
    material="aluminium on the two.valve; not stated for this mixer",
    colour="#1f1e22",
    finish="matt black powder coat with a fine grain (grain size about 0.3 mm), white print",
    detail=[
        "Flat plate, no folds, held by twelve black countersunk Torx screws that sit flush.",
        "The Linear 4V has the same plate apart from the fader slots and the model name (594 marks of both straight pictures agree within 0.1 mm).",
        "Every opening is given with its control in assembly.json.",
    ],
    refs=[
        ("TOPR", "outline and every opening of the Radius 4V"),
        ("TOPL", "the same plate, sharper"),
        ("HERO", "finish, edge, printing"),
        ("MSPLATE", "bare plate of the Two Valve MK2"),
        ("SPEC", "size"),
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
        w=rear_(345.6, "x 2.2 to 347.8", 0.6),
        d=rear_(73.6, "height", 0.6),
        hgt=rear_(73.6, "height", 0.6),
        h=est(T, "same sheet as the case", 0.3),
    ),
    dims=dict(
        corner_cut_w=rear_(2.06, "all four corners are notched", 0.4),
        corner_cut_h=rear_(5.4, "all four corners are notched", 0.5),
        edge_bend_r=photo(
            1.75, "SIGREAR+THREAR", "all four edges are folded into the case; the bright bend shows on this mixer too", 0.4
        ),
        fold_depth=est(11.0, "as on the two.valve", 2),
        sunk=photo(0.2, "S_REAR+SIGREAR", "face behind the rear edge of the faceplate", 0.4),
    ),
    look=dict(type="panel"),
    material="painted sheet metal",
    colour="#232226",
    finish="black coat with a fine grain, white print",
    detail=[
        "A fine dark joint runs round it; the four corners are cut out 2.06 x 5.4 mm.",
        "Held by five Torx pan screws of its own (panel_screw); the four XLR sockets add eight cross-head screws.",
    ],
    refs=[
        ("REAR", "outline, holes, print"),
        ("B02", "second unit, the Linear 4V"),
        ("REARF", "second copy"),
        ("REARD", "the same construction as a drawing"),
        ("SIGREAR", "folded edges and corner cuts, close"),
        ("MREAR", "what the sockets do"),
    ],
    build=[
        "Flat sheet with cut corners, all four edges folded 11 mm into the case with a 1.75 mm outer radius.",
        "Cut the holes: RCA 10.2, jacks 10.6, XLR 22.4, keys 6.0, power switch and DC inlet as their frames.",
        "Print the white words.",
    ],
    unknown=["how deep the folded edges go"],
)
P.part(
    "foot",
    "Rubber foot with a recess for its screw",
    "foot",
    dict(dia=photo(38.1, "REAR+REARD", "37.4 on this mixer's photo, 38.1 in the drawing of the same foot", 0.8), h=FOOT),
    dims=dict(
        lower_edge_r=photo(4.0, "REAR+REARD", "round lower edge", 0.6),
        recess_dia=photo(28.0, "E6UNDER", "opening in the middle, seen from below on the elara.6", 1.0),
        inner_ring_outer_dia=photo(24.0, "E6UNDER", "", 1.0),
        inner_ring_inner_dia=photo(20.2, "E6UNDER", "", 1.0),
        screw_head_dia=photo(7.7, "E6UNDER", "round glossy head in the middle", 0.8),
        unloaded_h=drw(8.0, "REARD", "the same foot in the maker's drawing", 0.3),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [0, 5.0],
            [10.0, 5.0],
            [10.2, 1.3],
            [10.7, 0.9],
            [11.6, 0.9],
            [12.0, 1.4],
            [12.0, 4.6],
            [14.0, 4.6],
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
            [19.05, float(FOOT)],
            [0, float(FOOT)],
        ],
        base="the desk",
        c="photo",
        src="REAR+REARD+E6UNDER",
        tol=1.0,
    ),
    look=dict(type="foot"),
    material="black rubber",
    colour="#0f0f10",
    finish="matt; the screw head glossy black",
    detail=[
        "Wide and flat with one round lower edge.",
        "On the solved rear photo its lowest edge lies 6.6 mm below the case (+-0.8); the same foot is drawn 8.0 mm high for the later mixers of the same maker, unloaded.",
        "The underside is read on the elara.6 of the same maker.",
    ],
    refs=[
        ("REAR", "both rear feet from behind"),
        ("REARD", "outline of the same foot"),
        ("E6UNDER", "the same type from below"),
        ("E6DIM", "drawing with sizes"),
        ("FOOTSHOP", "a foot of the same diameter"),
    ],
    build=["Revolve the profile.", "Glossy black round screw head in the middle."],
    unknown=["underside on this mixer", "front pair"],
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
        "Twelve hold the faceplate, two hold the crossfader left and right of its slot, two sit in each side wall near the rear edge (heads there 5.5 +- 0.5 mm on the photos).",
        "The heads sit flush in countersunk holes; a thin dark ring shows round them.",
        "The flat heads mirror a lamp: on the main picture the two at the front left shine white, the others stay dark.",
        "The silver MasterSounds unit has bright screws.",
    ],
    standard="screw_countersunk_torx_iso14581",
    refs=[
        ("S_FLAT", "all twelve from above"),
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
        "Five on the rear: one between the four phono sockets of each channel, one above RECORD OUT. The eight small screws of the XLR sockets are another kind (xlr_screw)."
    ],
    standard="screw_pan_torx_iso14583",
    refs=[
        ("REARD", "places and diameter"),
        ("S_REAR", "black heads on the black unit"),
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
        dia=photo(4.75, "S_REAR+SIGREAR", "head; the same on all eight screws of both units", 0.12),
        h=est(1.9, "usual for a head of this size", 0.4),
    ),
    dims=dict(
        cross_over_arms=photo(2.8, "S_REAR+SIGREAR", "tip to tip", 0.2),
        cross_arm_w=photo(0.65, "S_REAR+SIGREAR", "one arm", 0.15),
        cross_core_dia=photo(1.9, "S_REAR+SIGREAR", "the wide middle between the arms", 0.2),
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
        "Eight on the rear: upper right and lower left of the male XLR sockets, upper left and lower right of the female ones.",
        "Smaller than the three Torx screws of the panel, and with a cross instead of a star.",
    ],
    standard="screw_pan_pozidriv_small",
    refs=[("SIGREAR", "all four close, lines between the arms"), ("S_REAR", "on the black unit"), ("REARD", "places")],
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
        "Four fields, 60 mm apart, one over each valve.",
        "Behind the slots, touching the faceplate from below, lies the perforated sheet (vent_mesh).",
    ],
    light=None,
    refs=[
        ("S_TOP", "places and lengths"),
        ("S_FLAT", "slots with the mesh behind"),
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
        ("S_FLAT", "holes behind the slots"),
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
            range_deg=drw(296, "S_TOP", "end dots of the printed ring", 5),
            centre_click="EQ knobs have a middle mark; a detent is not stated",
        ),
        mount="set screw on a 6 mm shaft",
        refs=[
            ("SIGL2", "side, scoops and white line close"),
            ("SIGF2", "low front view"),
            ("S_HERO", "on the black unit"),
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
        unknown=["knob maker"],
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
    "25 on the mixer: aux, trim and three EQ bands on four channels, Master, Booth, Phones, Contour, Add Mix.",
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
    "Four on the mixer: the rotary channel faders.",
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
    colour="#c4c4c8",
    finish="bright zinc or nickel",
    detail=[
        "From low down it shows clearly under the floating skirt of the small knobs, bright, with a washer below it (rear photo); from above it is hidden."
    ],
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
    refs=[("SIGL2", "side of the key"), ("S_FLAT", "from above"), ("GCH", "what it does"), ("THOFF", "from above, second photo")],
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
        ("S_FLAT", "from above, off"),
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
    refs=[("SIGTOP2", "lit ring close"), ("S_FLAT", "ring when off"), ("THON", "lit on the black unit")],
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
        ("S_FLAT", "from above, notch on the right"),
        ("TOGGLE", "sizes of the type"),
        ("GCUE", "what it does"),
    ],
    build=[
        "Bush: tube 6.1 / 3.9 mm, level with the plate, with a small notch at the right.",
        "Lever: 2.6 mm rod with a round tip.",
    ],
)
LED_COL = dict(
    red=("#d42848", "PK, +9 and +6", "TOPR+TOPL", "crimson red on both straight pictures (#d80b39 to #c62f49)"),
    orange=("#e83a14", "+3", "TOPR+TOPL", "orange red, clearly warmer than the +6 above it"),
    green=("#c0b80c", "0 to -25", "TOPR+TOPL", "yellow green, almost yellow (#a5a30b, core brighter)"),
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
        refs=[(k, "lit") for k in lit_src.split("+")] + [("S_FLAT", "off, from above"), ("LEDPDF", "3 mm LED")],
        build=["Flat round lens level with the plate, thin dark gap round it."],
    )

# ---- meters ----------------------------------------------------------------------------------------------------------------
# The dial lies 7.15 mm below the faceplate: the scale of the straight pictures and of the solved front corner photo only meet at that
# depth (left 7.1, right 7.2). The straight picture sees it from a point 817 mm above (184.5, 120.7), so every reading is moved to its true place.
VC, SEEN_FROM, D_DIAL, D_NEEDLE, D_MASK = (270.1, 30.3), (184.5, 120.7, 817.0), 7.15, 5.65, 3.0
r2 = lambda x, y, d=D_DIAL: [
    round(SEEN_FROM[i] + (v - SEEN_FROM[i]) * (1 + d / SEEN_FROM[2]) - VC[i], 2) for i, v in ((0, x), (1, y))
]
MASK_Y = 3.28
BLK, RED_, GREY_ = "#1c1712", "#d8372a", "#4a4334"
DIAL = dict(
    origin="centre of the window, x right, y toward the player, mm; read on the left meter and corrected for the depth of the dial",
    card=dict(top_edge_y=-17.0, mask_edge_y=MASK_Y, color="#e6d6ad", color_lit="#f0dca0"),
    scale_arc=dict(
        points=[
            r2(258.9, 25.75),
            r2(260.6, 25.05),
            r2(262.9, 24.5),
            r2(265.2, 24.1),
            r2(267.5, 23.87),
            r2(269.7, 23.83),
            r2(271.2, 23.92),
            r2(272.5, 24.1),
        ],
        line_mm=0.3,
        color=BLK,
    ),
    red_band=dict(
        points=[r2(273.4, 24.05), r2(275.0, 24.3), r2(276.6, 24.72), r2(278.2, 25.3), r2(279.7, 25.95)], line_mm=0.75, color=RED_
    ),
    ticks=[
        dict(at=n, outer=r2(*a), inner=r2(*b), color=RED_ if red else BLK, line_mm=0.3 if n else 0.2)
        for n, a, b, red in [
            ("stop", (257.75, 24.4), (258.9, 25.75), 0),
            ("20", (259.0, 23.8), (259.85, 25.4), 0),
            ("10", (262.35, 22.8), (262.95, 24.55), 0),
            ("7", (264.75, 22.35), (265.2, 24.1), 0),
            (None, (266.15, 22.2), (266.45, 23.95), 0),
            ("5", (267.35, 22.05), (267.55, 23.87), 0),
            (None, (268.55, 22.0), (268.65, 23.85), 0),
            ("3", (269.75, 22.0), (269.75, 23.85), 0),
            (None, (270.9, 22.0), (270.75, 23.9), 0),
            (None, (272.2, 22.1), (271.85, 24.0), 0),
            ("0", (273.95, 22.35), (273.5, 24.05), 1),
            (None, (274.95, 22.65), (274.6, 24.2), 1),
            (None, (276.2, 22.95), (275.75, 24.5), 1),
            (None, (277.45, 23.35), (276.95, 24.85), 1),
            (None, (278.45, 23.7), (277.8, 25.15), 1),
            (None, (279.35, 24.05), (278.7, 25.5), 1),
            ("3", (280.6, 24.55), (279.7, 25.95), 1),
        ]
    ],
    numbers=[
        dict(text=t, centre=r2(x, y), height_mm=1.45, color=RED_ if red else BLK)
        for t, x, y, red in [
            ("-", 256.1, 24.3, 0),
            ("20", 258.1, 22.15, 0),
            ("10", 261.8, 21.15, 0),
            ("7", 264.65, 20.6, 0),
            ("5", 267.2, 20.3, 0),
            ("3", 269.95, 20.25, 0),
            ("0", 274.15, 20.75, 1),
            ("3", 278.3, 21.95, 1),
            ("+", 282.05, 24.5, 1),
        ]
    ],
    lettering="wide sans serif numbers; the zeros have a slash; numbers on one scale stand upright, not along the arc",
    dots=dict(
        points=[
            r2(*q)
            for q in (
                (259.5, 26.55),
                (260.5, 26.1),
                (261.95, 25.7),
                (263.35, 25.3),
                (265.1, 24.95),
                (266.8, 24.7),
                (268.25, 24.65),
                (269.7, 24.65),
                (271.0, 24.75),
                (272.0, 24.9),
                (273.25, 25.15),
            )
        ],
        dot_mm=0.28,
        color=GREY_,
        what="marks of the percent scale, 0 to 100 in tens",
    ),
    percent=[
        dict(text=t, centre=r2(x, y), height_mm=0.85)
        for t, x, y in [
            ("0", 260.0, 27.45),
            ("20", 262.5, 26.55),
            ("40", 265.5, 25.9),
            ("60", 268.25, 25.7),
            ("80", 270.9, 25.75),
            ("100%", 274.5, 26.0),
        ]
    ],
    word=dict(text="VU", centre=r2(269.15, 29.05), w=4.1, height_mm=1.5, color=BLK),
    brand_zones=dict(
        upper=[*r2(263.8, 14.8), *r2(275.0, 19.0)],
        lower=[*r2(262.2, 30.9), *r2(276.4, 32.7)],
        note="script name above the scale, maker name below VU: leave blank",
    ),
)
deep = lambda v, how=None, tol=0.3: photo(v, "HERO+TOPL+TOPR", how, tol)
LIFT = "Depths are as seen through the window. A clear front 1.2 mm thick lifts what lies behind it by about 0.4 mm: for a render with real refraction set dial, needle and mask 0.4 mm lower."
P.part(
    "vu_window",
    "VU meter window: clear round housing",
    "lens",
    dict(
        dia=own(36.2, "outer edge of the clear housing: 35.6 to 36.2 on both pictures; the same meter as in the two.valve", 0.4),
        h=deep(7.15, "from the front of the window down to the dial"),
    ),
    dims=dict(
        inner_dia=own(34.0, "inside of the clear wall", 0.4),
        wall=own(1.1, "clear wall round the dial", 0.3),
        front_above_faceplate=own(0.0, "front face level with the faceplate", 0.4),
        edge_r=photo(0.4, "MSVU+HERO", "bright rounded front edge", 0.2),
        front_thickness=est(1.2, "usual moulded window", 0.4),
    ),
    profile=dict(
        kind="revolve",
        what="a cup upside down: wall and front; the thickness of the front is an estimate",
        rz=[[17.0, 0], [18.1, 0], [18.1, 6.75], [17.98, 7.03], [17.7, 7.15], [0, 7.15], [0, 5.95], [17.0, 5.95], [17.0, 0]],
        base="level of the dial, 7.15 mm below the faceplate",
        c="photo",
        src="TOPL+HERO+MSVU",
        tol=0.4,
    ),
    look=dict(type="led_meter", style="analogue vu, clear round window"),
    material="clear acrylic",
    colour="#d8dade",
    finish="polished, strong reflections on the round edge",
    detail=[
        "A clear cup stands in the round hole of the faceplate, its front level with the plate; its wall shows as a bright ring.",
        "Behind it, from the front: the dark mask 3.0 mm, the needle about 5.7 mm, the dial 7.15 mm below the faceplate.",
        LIFT,
    ],
    standard="similar: TR-35 round VU meter (33.9 mm round part, 35 x 35 mm body)",
    refs=[
        ("TOPL", "both windows from above"),
        ("HERO", "both windows at an angle"),
        ("B09", "close, lit"),
        ("MSVU", "window edge of the Two Valve MK2, close"),
        ("VUTYPE", "a similar meter with its body"),
    ],
    build=["Clear cup 36.2 mm outside, 34 mm inside, rounded front edge."],
    unknown=["maker of the meter", "depth of the body", "true thickness of the front"],
)
P.part(
    "vu_dial",
    "VU meter dial",
    "display",
    dict(dia=own(34.0, "the part that shows inside the clear wall", 0.4), h=est(0.3, "printed card", 0.2)),
    dims=dict(
        opening_dia=own(36.6, "hole in the faceplate for the clear housing", 0.4),
        below_faceplate=deep(7.15, "face of the dial under the top of the faceplate"),
        card_top_edge_from_centre=photo(17.0, "S_FLAT", "straight upper edge on the two.valve", 0.6),
        card_w=est(38.0, "wider than the window", 2.0),
        mask_line_from_centre=deep(MASK_Y, "lower edge of the visible field"),
    ),
    look=dict(type="display", style="analogue vu round", accent=RED_, screen_color="#e6d6ad"),
    printed=DIAL,
    material="printed card, lit from behind or from the edge",
    colour="#e6d6ad",
    finish="matt pale cream, black and red print",
    light=dict(
        colour="#f0dca0",
        where="the whole pale field, warm yellow white; turns red when the level passes +6 VU (guide)",
        off="cream #e6d6ad; on the bonedo photo of the switched-off mixer pale yellow grey",
    ),
    detail=[
        "Pale upper field with the VU scale; everything in front of the mask line is covered by the dark mask (piece vu_mask).",
        "All ticks, numbers and the arc are listed under printed, measured from the window centre on the left meter; the right one has the same print.",
        "Two maker names stand on the dial: they are left blank.",
    ],
    refs=[
        ("TOPL", "dial from above, lit"),
        ("TOPR", "dial on the Radius 4V"),
        ("B09", "both dials lit"),
        ("B11", "both dials lit red"),
        ("B04", "dial not lit"),
        ("HERO", "depth of the dial"),
        ("MXF", "how the light changes"),
    ],
    build=[
        "Pale card about 38 mm wide, 7.15 mm below the plate; it runs on below the mask.",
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
        w=deep(33.4, "chord of the window at the mask line"),
        d=deep(13.72, "from the mask line to the inside of the clear wall"),
        h=est(2.2, "covers the needle bearing and leaves room for the needle below it", 0.8),
    ),
    dims=dict(
        round_edge_r=own(17.0, "follows the inside of the clear housing", 0.3),
        mask_line_from_centre=deep(MASK_Y, "straight rear edge, y 33.6 on the faceplate"),
        top_below_faceplate=deep(3.0, "2.9 on the solved photo, 3.1 on the two.valve", 0.4),
    ),
    look=dict(type="mask"),
    material="dark plastic",
    colour="#2a282c",
    finish="satin; looks black when the dial is lit",
    detail=["A circle segment: straight rear edge, round front edge."],
    refs=[("TOPL", "dark lower part of both meters"), ("HERO", "height of the mask above the dial"), ("B09", "mask close")],
    build=["Circle segment, radius 17 mm, cut along the mask line."],
)
P.part(
    "vu_needle",
    "VU meter needle",
    "other",
    dict(
        w=own(0.3, "dark thin line", 0.1),
        d=est(24.0, "from the hidden pivot to the tip; 13.9 of it show", 2.5),
        h=est(0.2, "thin strip", 0.1),
    ),
    dims=dict(
        visible_length=own(13.9, "from the mask line to the tip", 0.5),
        below_faceplate=est(5.65, "1.5 mm above the dial, as on the two.valve", 0.5),
        pivot_from_centre_y=own(13.5, "where the needle lines of the two straight pictures cross, hidden by the mask", 3.0),
        rest_angle_deg=est(-36, "as on the two.valve; " + CLOCK, 4),
        full_angle_deg=est(36, "mirror image of the rest angle", 4),
    ),
    look=dict(type="needle"),
    material="thin metal or plastic",
    colour="#2b2620",
    finish="matt black",
    detail=[
        "Black here; the later two.valve has an orange-red one.",
        "On the Radius picture it stands near 0 (10.9 degrees), on the Linear picture above it (19.7 degrees).",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(72, "from rest to the end of the red band", 5)),
    refs=[("TOPL", "above 0"), ("TOPR", "near 0"), ("B09", "close"), ("B04", "at rest")],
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
            line_color="#f2f3f5",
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
    finish="satin black, white line",
    detail=[
        "All four sides are flat and lean inward.",
        "The line is set into the middle, crosses the top from front to rear and runs down both ends.",
        "On this mixer it sits about 1 mm lower than on the two.valve: top 16.0 mm above the faceplate, gap below it 2 mm (solved photo and both straight pictures).",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=est(43, "the slot is 52.4 mm long and the stem about 8 mm wide", 3)),
    mount="pushed on an 8 mm wide stem",
    refs=[
        ("SIGF2", "side outline"),
        ("SIGR2", "end outline"),
        ("SIGTOP2", "cap at an angle"),
        ("S_FLAT", "red line, from above"),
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
        ("S_FLAT", "board, rings and dots in the slot"),
        ("SIGTOP", "the same with the cap at the right"),
        ("MSXF", "stem in the slot"),
    ],
    build=["Flat strip through the slot into the cap, small board across it just below the faceplate."],
)
# ---- front socket ----------------------------------------------------------------------------------------------------------
P.part(
    "phones_jack",
    "Phones socket, 6.35 mm, with hex nut",
    "socket",
    dict(
        dia=photo(14.5, "SIGF2+S_HERO", "nut, across the corners", 0.3),
        protrude=photo(7.6, "S_HERO", "mouth of the socket in front of the wall; 6.46 on the signature edition", 0.2),
    ),
    dims=dict(
        nut_across_flats=photo(12.6, "SIGF2", "nut", 0.2),
        nut_h=photo(2.4, "SIGF2+S_HERO", "nut", 0.2),
        nut_front_from_wall=photo(3.0, "S_HERO", "front face of the nut", 0.2),
        washer_dia=photo(14.2, "S_HERO", "round washer or flange between nut and wall", 0.4),
        washer_h=photo(0.6, "S_HERO", "thin", 0.2),
        nut_turned_deg=photo(
            -18,
            "S_HERO",
            "seen from the front, from the position with corners at 3 and 9 o'clock; it is what the last turn of the spanner left, -10 on the signature edition",
            3,
        ),
        barrel_dia=photo(9.0, "SIGF2", "threaded barrel", 0.3),
        mouth_rim_dia=photo(8.2, "S_HERO+SIGF2", "smooth end ring", 0.3),
        bore_dia=photo(6.7, "S_HERO+SIGF2", "plug hole", 0.2),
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
        src="S_HERO+SIGF2",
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
        ("S_HERO", "on the black unit"),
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
        ("S_REAR", "on the black unit"),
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
        dia=rd(8.3, "gold shell", 0.1), protrude=photo(6.55, "S_REAR+SIGREAR", "shell in front of the panel; 7.04 is drawn", 0.4)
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
        src="REARD+S_REAR",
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
        ("S_REAR", "on the black unit"),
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
        protrude=photo(2.0, "S_REAR+SIGREAR", "collar in front of the panel; 2.55 is drawn", 0.4),
    ),
    dims=dict(
        recess_dia=rd(10.6, "round hole in the panel", 0.15),
        bush_dia=rd(9.01, "metal bush inside the collar", 0.1),
        mouth_step_dia=rd(7.91, "step in the bush", 0.15),
        bore_dia=rd(6.43, "plug hole", 0.1),
    ),
    profile=dict(
        kind="revolve",
        what="collar and bush, heights count outward from the panel",
        rz=[[5.2, 0], [5.2, 1.75], [5.0, 2.0], [4.55, 2.0], [4.5, 1.9], [3.95, 1.75], [3.22, 1.2], [3.2, 0.1], [0, 0.1]],
        base="rear panel",
        c="drw",
        src="REARD+S_REAR",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="black plastic collar, bright metal bush",
    colour="#2c2c2e collar, #c9c3b6 bush",
    finish="satin black collar, polished nickel bush",
    detail=[
        "No nut: a black collar with a bright bush inside.",
        "On this mixer the bush looks like nickel with a warm glow at its lower inner side; on the later two.valve it is gold.",
    ],
    refs=[
        ("REARD", "circles of all six"),
        ("SIGREAR", "close: gold bush and springs"),
        ("S_REAR", "on the black unit"),
        ("E4R", "same sockets on the elara.4 mk2"),
    ],
    build=[
        "Black ring 10.4 / 9.0 mm with a rounded edge.",
        "Bright bush with two steps down to 6.43 mm, dark inside, a contact spring on one side.",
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
        ("S_REAR", "on the black unit"),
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
        w=photo(11.1, "S_REAR+SIGREAR", "square face; 11.4 is drawn", 0.15),
        d=photo(9.05, "S_REAR+SIGREAR", "face, height on the wall; 9.35 is drawn", 0.15),
        hgt=photo(9.05, "S_REAR+SIGREAR", "face, height on the wall; 9.35 is drawn", 0.15),
        protrude=est(0.0, "face about level with the panel", 0.4),
    ),
    dims=dict(
        recess_w=photo(
            11.8,
            "S_REAR+SIGREAR",
            "hole in the panel; its middle lies 0.2 mm beside the middle of the face, so the dark gap is wider on one side",
            0.2,
        ),
        recess_h=photo(9.7, "S_REAR+SIGREAR", "hole in the panel", 0.2),
        bore_dia=photo(5.7, "SIGREAR+S_REAR", "round opening; the drawn circle of 6.5 lies between it and the notches", 0.2),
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
        ("S_REAR", "on the black unit"),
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
        ("S_REAR", "on the black unit"),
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
    refs=[("REARD", "circle"), ("SIGREAR", "close"), ("S_REAR", "on the black unit"), ("GREAR", "what it does")],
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
        w=photo(4.1, "S_REAR+SIGREAR", "width; 4.1 is drawn too", 0.2),
        d=photo(9.8, "S_REAR+SIGREAR", "height on the wall; 10.8 is drawn", 0.2),
        hgt=photo(9.8, "S_REAR+SIGREAR", "height on the wall; 10.8 is drawn", 0.2),
        protrude=drw(10.07, "LEFX", "lips of the jaws", 0.4),
    ),
    dims=dict(
        jaw_outer_end_h=drw(7.29, "LEFX", "line in the outline seen from above, taken as the outer end of the sloping jaw", 0.6),
        gap_between_lips=photo(3.4, "S_REAR+SIGREAR", "the lead goes in here", 0.2),
        lip_w=photo(0.55, "S_REAR+SIGREAR", "bright rounded edge of each jaw", 0.15),
        gap_middle_below_clip_middle=photo(0.25, "S_REAR+SIGREAR", "the upper jaw is a little longer than the lower one", 0.15),
        floor_h=photo(6.0, "S_REAR+SIGREAR", "the floor between the jaws lies 3 to 5 mm behind the lips", 1.5),
        lean_deg=photo(
            2.9,
            "S_REAR",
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
        src="S_REAR+SIGREAR+LEFX",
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
        ("S_REAR", "on the black unit"),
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
    refs=[("REARD", "place"), ("SIGREAR", "on the signature edition"), ("S_REAR", "on the black unit")],
    build=["Thin white rectangle."],
)

# ---- pieces that only this mixer has -----------------------------------------------------------------------------------------
P.part(
    "xlr_female",
    "XLR female socket with metal PUSH tab (Mic 1, Mic 2)",
    "socket",
    dict(
        dia=rear_(21.7, "round black collar", 0.4),
        protrude=est(1.2, "collar in front of the panel, as on the male sockets beside it", 0.8),
    ),
    dims=dict(
        gap_outer_dia=rear_(19.0, "dark ring between collar and contact block", 0.5),
        block_dia=rear_(15.6, "round contact block", 0.4),
        hole_dia=rear_(2.7, "three plug holes", 0.3),
        hole_circle_r=rear_(4.05, "holes left, right and below", 0.3),
        tab_w=rear_(10.1, "metal push tab above the collar", 0.3),
        tab_h=rear_(6.9, "round upper edge", 0.4),
        tab_neck_w=rear_(7.2, "where it dips into the collar", 0.5),
        tab_protrude=est(3.0, "stands clear of the panel", 1.5),
    ),
    profile=dict(kind="solids", c="photo", src="REAR+B02", tol=0.5),
    look=dict(type="socket", style="xlr_female_push"),
    material="black plastic, bright nickel plated tab",
    colour="#1b1b1d",
    finish="satin black; tab polished",
    detail=[
        "Three plug holes: left, right, bottom; a small key nib upper left of the block.",
        "The bright tab above the collar carries the word PUSH and a maker sign: leave the sign blank.",
        "Held by two cross-head screws: upper left and lower right of the collar.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "release lever", 0.5)),
    standard="similar: xlr_female with push tab",
    refs=[
        ("REAR", "both sockets, close"),
        ("B02", "second unit"),
        ("MREAR", "what they are for"),
        ("XLRD", "connector guide of a maker of such sockets"),
    ],
    build=[
        "Collar ring 21.7 / 19, block 15.6 mm behind it with three holes.",
        "Tab: flat rounded piece 10.1 x 6.9 mm, bent into the collar.",
    ],
    unknown=["depth behind the panel"],
)
P.part(
    "key_white",
    "Opal key: RIAA / Line and Split",
    "button",
    dict(dia=fit(6.0, "white cap", 0.15), h=photo(5.9, "BOLEFT", "not pressed", 0.4)),
    dims=dict(
        opening_dia=flat(7.0, "hole in the faceplate", 0.4),
        h_pressed=photo(3.3, "BOLEFT", "pressed and lit", 0.5),
        edge_r=fit(0.4, "rounded top edge", 0.15),
        glow_dia=own(6.6, "the lit cap with its glow on both straight pictures", 0.3),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.0, 0], [3.0, 5.5], [2.88, 5.78], [2.6, 5.9], [0, 5.9]],
        base="top face of the faceplate",
        c="photo",
        src=SIX + "+BOLEFT",
        tol=0.3,
    ),
    look=dict(type="button", style="lit_full", shape="round", cap_color="#dcdce2", light="#f2506e", hole_dia=7.0),
    material="opal white translucent plastic",
    colour="#dcdce2",
    finish="glossy",
    light=dict(
        colour="#f2506e",
        where="the whole cap when pressed: almost white pink #ffd7e2 in the middle, red #d8204a at the edge",
        off="opal white",
    ),
    detail=[
        "RIAA / Line: out = RIAA (phono), white; pressed = Line, lower and lit red.",
        "Split: out = off, white; pressed = split cue on, lit red.",
        "The same small key in the channels 1 to 4 and beside the word SPLIT; the straight pictures show all five pressed and lit.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=photo(2.6, "BOLEFT", "5.9 out, 3.3 in", 0.6), latching=True),
    refs=[
        ("TOPL", "lit, from above"),
        ("TOPR", "lit on the Radius 4V"),
        ("B04", "not lit"),
        ("B08", "Split key at an angle"),
        ("BOLEFT", "side of the same keys on the Two Valve MK2"),
        ("MCH", "what it does"),
    ],
    build=["Revolve the profile in opal plastic.", "Lit state: red glow through the whole cap, key 2.6 mm lower."],
)
P.part(
    "crossfader_unit",
    "Crossfader under the faceplate",
    "fader_slot",
    dict(w=est(80.0, "usual for a 45 mm fader", 10), d=est(14.0, "usual", 4), h=est(30.0, "usual", 15)),
    dims=dict(
        mounting_screw_pitch=own(61.0, "the two flush screws beside the slot", 0.4), visible_strip="dark floor in the slot"
    ),
    look=dict(type="fader_body"),
    material="metal and plastic",
    colour="#1a191c",
    finish="satin",
    detail=[
        "Hidden apart from the strip that shows through the slot.",
        "The guide names Penny & Giles; its screws stand 61 mm apart here, not 65 as with the Innofader of the later mixers.",
    ],
    refs=[("TOPL", "the strip in the slot, the screws"), ("MXF", "names the maker of the fader")],
    build=["Dark box under the slot."],
    unknown=["type and size of the fader"],
)


# ---- exact shapes ------------------------------------------------------------------------------------------------------------
# Every piece as a body, in the words of the kit's SHAPES.md (profile.solids). Sizes are the ones of the pieces above; the rz outlines stay for
# reading. On the walls: x = to the right as the viewer in front of that wall sees it, y = down, z = out of the wall.
def shape(id, *solids, **more):
    q = P.parts[id]
    q["profile"] = dict(q["profile"] or dict(kind="solids", c="photo", src="S_FLAT", tol=0.3), solids=list(solids), **more)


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
    # set screw: a round hole in the scoop opposite the white line, a slotted brass screw deep in it
    zs, rf = dict(knob_small=8.3, knob_medium=10.8, knob_large=13.2)[id], round(d["scoop_axis_from_centre_top"] - R, 2)
    grub = [
        dict(cyl=[3.2, 12.0], at=[0, 3.2, zs], axis=[0, 1, 0], cut=True),
        dict(cyl=[3.0, 1.5], at=[0, 3.2, zs], axis=[0, 1, 0], colour="#c39a4e", metal=True),
    ]
    q["dims"].update(
        set_screw_hole_dia=photo(3.2, "REAR", "round hole in the scoop opposite the white line", 0.5),
        set_screw_hole_z=(
            photo(zs, "REAR", "middle of the hole above the faceplate", 0.7)
            if id != "knob_medium"
            else est(zs, "between the small and the large knob; hidden on the rear photo", 1.0)
        ),
    )
    wide = max(range(len(rz)), key=lambda i: rz[i][0])
    crest = rz[wide:-2]  # from the edge of the skirt to the rim of the disc, without the seat of the disc
    line_ = sunk(crest, -0.02) + sunk(crest, 0.4)[::-1]
    shape(id, dict(rz=[[0, rz[0][1]]] + rz), *scoops, *grub, dict(pts=line_, d=d["pointer_w"], turn=-90, colour="#e9e9ea"))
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
JACK = (312.8, round(39.3 + DZ, 2))
shape(
    "case",
    dict(pts=[[round(x, 3), round(z, 3)] for x, z in low], d=YE, at=[0, round(YE / 2 - Df / 2, 2), 0]),
    dict(pts=[[round(x - Wf / 2, 3), z] for x, z in front_sheet], d=T, at=[0, round(Df / 2 - T / 2, 2), 0]),
    dict(cyl=[9.6, 6], at=[round(JACK[0] - Wf / 2, 2), Df / 2 - 3, JACK[1]], axis=[0, 1, 0], cut=True),
    dict(pts=low_front, d=Wf - 4.7, turn=90),
    dict(pts=up_front, d=round(SLOT_X[1] - SLOT_X[0] - 1.0, 2), at=[0, 0, 0], turn=90),
)
P.parts["case"]["profile"]["base"] = "the desk"

# side wall as one looks at the left wall: x toward the player from the middle of the wall (y 139.8), y down from the middle of the wall, outer face at height 0
WY, WZ = YE / 2, round(47.05 + DZ, 2)
wy, wz = lambda y: round(y - WY, 3), lambda z: round(WZ - z, 3)
wall = [
    [wy(y), wz(z)]
    for y, z in (
        (0, 10.4 + DZ),
        (YE, 10.4 + DZ),
        (YE, 81.3 + DZ),
        (SLOT_Y + 0.5, 81.3 + DZ),
        (SLOT_Y + 0.5, 81.05 + DZ),
        (SLOT_Y - 0.5, 81.05 + DZ),
        (SLOT_Y - 0.5, ZW),
        (0, ZW),
    )
]
SIDE_SCREWS = [(6.2, round(68.7 + DZ, 2)), (6.2, round(22.8 + DZ, 2))]
long_hole = lambda y0, y1, z, r: [
    [round(wy(y1 - r) + r * math.sin(math.radians(a)), 3), round(wz(Hf + z) - r * math.cos(math.radians(a)), 3)]
    for a in range(0, 181, 15)
] + [
    [round(wy(y0 + r) - r * math.sin(math.radians(a)), 3), round(wz(Hf + z) + r * math.cos(math.radians(a)), 3)]
    for a in range(0, 181, 15)
]
vents_ = [long_hole(*SIDE_Y, z, 1.5) for z in SIDE_Z]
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
# (places from behind: x from the viewer's left, y down from the top face)
XL = {4: 131.94, 3: 191.94, 2: 251.94, 1: 311.94}  # left phono column of each channel; the line column stands 14 mm further right
XLRM, XLRF, JACKS = (
    [(30.96, 29.48), (30.96, 59.48)],
    [(258.95, 57.95), (318.9, 57.95)],
    [(85.9, 21.98), (85.9, 36.98), (145.9, 49.99), (145.9, 64.98), (205.89, 49.99), (205.89, 64.98)],
)
MICON, INSON, RECS = [(242.05, 64.0), (302.15, 64.0)], (87.1, 48.0), [(71.95, 63.9), (85.95, 63.9)]
hole_at = lambda x, y, r: circle(r, round(x - Wf / 2, 2), round(y - 39.0, 2))
rear_holes = [hole_at(x, y, 11.2) for x, y in XLRM + XLRF] + [hole_at(x, y, 5.3) for x, y in JACKS]
rear_holes += [
    hole_at(x, y, 5.1) for x, y in RECS + [(x0 + dx, y) for x0 in XL.values() for dx in (0, 14.0) for y in (21.99, 35.98)]
] + [hole_at(x, y, 3.0) for x, y in MICON + [INSON]]
square = lambda x, y, w, h: [
    [round(x + a * w / 2 - Wf / 2, 2), round(y + b * h / 2 - 39.0, 2)] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))
]
rear_holes += [square(112.75, 26.0, 13.2, 19.3), square(113.4, 63.2, 11.8, 9.7)]
a, b = 345.6 / 2, 73.6 / 2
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
shape("key_white", dict(rz=[[0, -1], [3.0, -1]] + P.parts["key_white"]["profile"]["rz"][1:], colour="#ff9db4", glow=0.7))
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
seg = math.degrees(math.acos(MASK_Y / 17.0))
shape(
    "vu_window",
    dict(rz=[[17.0, 0], [18.1, 0], [18.1, 6.75], [17.98, 7.03], [17.7, 7.15], [17.0, 7.15], [17.0, 0]], alpha=0.45),
    dict(cyl=[34.0, 1.2], at=[0, 0, 5.95], alpha=0.06),
)
shape("vu_dial", dict(xy=[[-19, -17.0], [19, -17.0], [19, 17.0], [-19, 17.0]], h=0.3, colour="#eedcab", glow=0.45))
shape(
    "vu_mask",
    dict(
        xy=[
            [u, round(v - MASK_Y - (17.0 - MASK_Y) / 2, 3)]
            for u, v in (polar(17.0, 180 - seg + 2 * seg * i / 24) for i in range(25))
        ],
        h=2.2,
    ),
)
shape("vu_needle", dict(box=[0.3, 24.0, 0.2]))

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
        colour="#f2f3f5",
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
    dict(rz=[[3.22, -8.0], [4.5, -8.0], [4.5, 1.9], [3.95, 1.75], [3.22, 1.2], [3.22, -8.0]], colour="#c9c3b6", metal=True),
    dict(cyl=[6.5, 0.3], at=[0, 0, -8.0], colour="#050505"),
    dict(box=[0.5, 1.7, 6.0], r=0.2, at=[2.7, 0, -7.6], colour="#c9c3b6", metal=True),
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
shape("serial_label", dict(box=[27.6, 6.6, 0.05]))
block_ = [polar(4.05, a) for a in (90, 180, 270)]
tab = [
    [-3.6, -7.4],
    [-3.6, -8.6],
    [-4.6, -9.3],
    [-5.05, -10.6],
    [-4.95, -12.6],
    [-4.0, -13.9],
    [-2.4, -14.5],
    [2.4, -14.5],
    [4.0, -13.9],
    [4.95, -12.6],
    [5.05, -10.6],
    [4.6, -9.3],
    [3.6, -8.6],
    [3.6, -7.4],
]
shape(
    "xlr_female",
    dict(rz=[[9.5, -12.0], [10.85, -12.0], [10.85, 0.95], [10.65, 1.2], [9.7, 1.2], [9.5, 0.9], [9.5, -12.0]]),
    dict(cyl=[19.0, 0.4], at=[0, 0, -12.0], colour="#08080a"),
    dict(rz=[[0, -12.0], [7.8, -12.0], [7.8, -0.4], [7.5, -0.1], [0, -0.1]], colour="#232326"),
    *[dict(cyl=[2.7, 8.0], at=[u, v, -8.0], cut=True) for u, v in block_],
    dict(cyl=[0.9, 0.35], at=[-5.4, -4.9, -0.1], colour="#232326"),
    dict(xy=tab, h=0.8, at=[0, 0, 1.3], round=0.25, colour="#c9c6c0", metal=True),
)
shape("crossfader_unit", dict(box=[80.0, 14.0, 30.0], colour="#141316"))

# every piece that was taken over is also on this mixer's own pictures
for ids, refs_ in (
    (
        "knob_small knob_medium knob_large",
        [
            ("HERO", "on this mixer, solved photo"),
            ("TOPL", "from above"),
            ("REAR", "from behind: set screw hole, gap under the skirt"),
        ],
    ),
    ("knob_small_disc knob_medium_disc knob_large_disc", [("TOPL", "from above, measured"), ("HERO", "height, measured")]),
    ("pot_nut", [("REAR", "under the small knobs")]),
    ("key_pre", [("TOPL", "from above")]),
    ("cue_key cue_ring", [("TOPL", "from above, lit"), ("HERO", "at an angle, lit"), ("B08", "close, lit")]),
    ("toggle", [("TOPL", "from above"), ("HERO", "from the side")]),
    ("vent_slot vent_mesh", [("TOPL", "from above, red light behind"), ("HERO", "at an angle"), ("B08", "close")]),
    ("crossfader_cap", [("HERO", "on this mixer, at X"), ("TOPR", "from above"), ("B01", "from the front")]),
    ("plate_screw", [("TOPL", "all fourteen from above")]),
    ("phones_jack", [("HERO", "on this mixer"), ("B01", "from the front")]),
    (
        "xlr_male rca jack_rear power_switch dc_socket ground_post key_insert cable_clip serial_label panel_screw xlr_screw",
        [("REAR", "on this mixer"), ("B02", "second unit")],
    ),
):
    for id_ in ids.split():
        P.parts[id_]["references"] += [P.ref(r) for r in refs_]

# ---- places: case ----------------------------------------------------------------------------------------------------------
cx, cy = Wf / 2, Df / 2
P.place("case", "body", cx, cy, 0.0, note="the outline counts its heights from the desk")
P.place("top_cover", "faceplate", cx, cy, hero_(ZT, "underside of the faceplate above the desk", 1.3))
P.place(
    "rear_panel",
    "rear_panel",
    cx,
    photo(
        0.2 + T,
        "S_REAR+SIGREAR",
        "inner side of the 1.2 mm panel; its outer face lies 0.2 mm behind the rear edge of the faceplate",
        0.4,
    ),
    rear_(Hf - 39.0, "centre of the panel, 39 mm below the faceplate top", 0.6),
    parent="body",
    note="x and z are the centre of the panel on the rear wall",
    face="rear",
)
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{('rear_left', 'rear_right', 'front_left', 'front_right')[i]}",
        rear_(x, "seen from behind, solved photo", 1.0) if i < 2 else est(x, "in line with the rear foot", 3),
        est(
            y,
            "25 mm from the edge, as the maker draws it on the elara.6; no picture shows the depth of the feet on this mixer",
            4,
        ),
        0.0,
        parent="body",
    )
PLATE_SCREWS = [
    (6, 41),
    (6, 141),
    (6, 241),
    (344, 41),
    (344, 141),
    (344, 241),
    (45, 6),
    (175, 6),
    (305, 6),
    (45, 276.2),
    (175, 276.2),
    (305, 276.2),
]
for i, (x, y) in enumerate(PLATE_SCREWS):
    P.place(
        "plate_screw",
        f"plate_screw_{i + 1}",
        own(float(x), "screw centre", 0.3),
        own(float(y), "screw centre", 0.3),
        Hf - 1.65,
        parent="faceplate",
        face="top",
        note="flush: the head ends level with the faceplate",
    )
for i, x in enumerate((266.1, 327.1)):
    P.place(
        "plate_screw",
        f"crossfader_screw_{i + 1}",
        own(x, "screw centre", 0.3),
        own(251.8, "screw centre", 0.3),
        Hf - 1.65,
        parent="faceplate",
        face="top",
        note="holds the crossfader; flush",
    )
XSCR = [
    (40.86, 19.58),
    (21.06, 39.38),
    (40.86, 49.58),
    (21.06, 69.37),
    (249.25, 47.8),
    (268.65, 67.9),
    (309.1, 47.8),
    (328.7, 67.8),
]
for i, (x, y) in enumerate(XSCR):
    P.place(
        "xlr_screw",
        f"xlr_screw_{i + 1}",
        rear_(round(xb(x), 2), "screw centre", 0.3),
        0.0,
        rear_(round(Hf - y, 2), "screw centre", 0.5),
        parent="rear_panel",
        face="rear",
        rot=(28, 5, 80, 15, 40, 65, 20, 50)[i],
        note="XLR socket",
    )
for i, (x, y) in enumerate([(138.6, 28.98), (198.6, 28.98), (258.95, 28.98), (318.95, 28.98), (78.96, 54.0)]):
    P.place(
        "panel_screw",
        f"panel_screw_{i + 1}",
        rear_(round(xb(x), 2), "screw centre", 0.4),
        0.0,
        rear_(round(Hf - y, 2), "screw centre", 0.5),
        parent="rear_panel",
        face="rear",
        note="rear panel",
    )
for side, x in (("left", 0.0), ("right", Wf)):
    P.place(
        "case_side",
        f"case_{side}",
        x,
        hero_(round(WY, 2), "middle of the wall", 0.5),
        hero_(WZ, "middle of the wall", 1.3),
        parent="body",
        face=side,
        mirror=side == "right" or None,
        note="outer face level with the edge of the faceplate"
        + ("" if side == "right" else "; drawn as the mirror image of the right wall, no picture shows it"),
    )
    for i, (y, z) in enumerate(SIDE_SCREWS):
        P.place(
            "plate_screw",
            f"{side}_screw_{i + 1}",
            1.65 if side == "left" else Wf - 1.65,
            est(y, "place on the two.valve; outside every picture of this mixer", 2),
            est(z, "place on the two.valve", 2),
            parent=f"case_{side}",
            face=side,
            note="flush with the wall; holds the folded side of the rear panel",
        )

# ---- places: top -----------------------------------------------------------------------------------------------------------
POSE = read(
    "turns.json"
)  # pointer angles: H on the front corner photo, R on the straight Radius picture (same session, same settings), L on the Linear picture
pose = lambda k: POSE[k]["R"][0]
STEP = 60.03  # channel to channel, mean of all rings on both pictures
KNOBS = dict(small="knob_small", medium="knob_medium", large="knob_large")


def put_knob(kind, id, x, y, section, name, p_, label=None, **kw):
    P.put(KNOBS[kind], id, (x, y), section, name, rot_deg=pose(p_), label=label, scale=dict(dots=0), **kw)
    disc_z = dict(small=14.93, medium=16.97, large=18.7)[kind] - 0.5
    P.place(KNOBS[kind] + "_disc", id + ".disc", x, y, Hf + disc_z, parent=id, face="top")
    if kind == "small":
        P.place("pot_nut", id + ".nut", x, y, Hf, parent="faceplate", face="top")


FX, FY = 41.95, 251.55  # shaft of the first channel fader: disc on the straight picture 41.7, printed scale 42.02
for ch, word_ in ((1, "one"), (2, "two"), (3, "three"), (4, "four")):
    c, dx = f"ch{ch}", (ch - 1) * STEP
    kx = own(round(30.02 + dx, 2), "knob column", 0.2)
    put_knob(
        "small",
        f"{c}.aux",
        kx,
        own(19.4, "knob centre (no ring here)", 0.3),
        c,
        f"Aux send, channel {ch}",
        f"aux{ch}",
        "AUX",
        manual_ref="guide p.5",
    )
    P.put(
        "key_pre",
        f"{c}.pre",
        (own(round(24.2 + dx, 2), "key centre", 0.4), own(33.2, "key centre", 0.4)),
        c,
        f"Aux pre / post fader, channel {ch}",
        label="PRE",
        manual_ref="guide p.5",
    )
    put_knob(
        "small",
        f"{c}.trim",
        kx,
        own(47.4, "ring centre", 0.25),
        c,
        f"Trim, channel {ch}",
        f"trim{ch}",
        "TRIM",
        manual_ref="guide p.5",
    )
    P.put(
        "key_white",
        f"{c}.input",
        (
            own(
                round(23.14 + (ch - 1) * STEP, 2),
                "cap centre at its own height through both solved cameras; mean of the four keys on the channel pitch, single readings within 0.35",
                0.4,
            ),
            own(61.1, "cap centre at its own height through both solved cameras, mean of the four keys", 0.3),
        ),
        c,
        f"Input select RIAA / Line, channel {ch}",
        label="RIAA",
        sublabel="LINE",
        z_base=Hf - 2.6,
        pose="pressed and lit (Line), as on both straight pictures; out it stands 2.6 mm higher",
        manual_ref="guide p.5",
    )
    for nm, y, l, p_ in (("eq_high", 79.56, "HIGH", "high"), ("eq_mid", 107.61, "MID", "mid"), ("eq_low", 135.65, "LOW", "low")):
        put_knob(
            "small",
            f"{c}.{nm}",
            kx,
            own(y, "ring centre", 0.2),
            c,
            f"EQ {nm[3:]}, channel {ch}",
            f"{p_}{ch}",
            l,
            group_label="EQ",
            manual_ref="guide p.5",
        )
    P.put(
        "cue_key",
        f"{c}.cue",
        (own(round(30.15 + dx, 2), "ring light centre", 0.3), own(161.8, "ring light centre", 0.3)),
        c,
        f"Cue, channel {ch}",
        label="CUE",
        pose="lit",
        manual_ref="guide p.5",
    )
    P.place("cue_ring", f"{c}.cue.ring", round(30.15 + dx, 2), 161.8, Hf + 1.0, parent=f"{c}.cue", face="top")
    P.put(
        "toggle",
        f"{c}.xf_assign",
        (own(round(23.6 + dx, 2), "bush centre", 0.3), own(177.2, "bush centre", 0.3)),
        c,
        f"Crossfader assign X / off / Y, channel {ch}",
        label="OFF",
        sublabel="XFADE",
        side_labels=["X", "Y"],
        manual_ref="guide p.5",
    )
    for i, (lab, col) in enumerate(
        zip(["PK", "+9", "+6", "+3", "0", "-3", "-6", "-9", "-12", "-25"], ["red"] * 3 + ["orange"] + ["green"] * 6)
    ):
        P.put(
            f"led_{col}",
            f"{c}.level_{('pk', 'p9', 'p6', 'p3', '0', 'm3', 'm6', 'm9', 'm12', 'm25')[i]}",
            (own(round(22.38 + dx, 2), "LED column", 0.2), own(round(194.3 + 5.07 * i, 2), "LED row, 5.07 mm apart", 0.2)),
            c,
            f"Level LED {lab} dB, channel {ch}",
            side_label=lab,
            pose="off on the front corner photo; on the straight Radius picture channel 2 shows all ten lit",
        )
    put_knob(
        "large",
        f"{c}.fader",
        own(round(FX + dx, 2), "mean of the aluminium disc and the printed scale", 0.35),
        own(FY, "mean of the aluminium disc and the printed scale", 0.35),
        c,
        f"Channel fader (rotary), channel {ch}",
        f"f{ch}",
        f"CH {ch}",
        manual_ref="guide p.5",
    )
for nm, y, l in (("high", 81.6, "HIGH"), ("mid", 120.55, "MID"), ("low", 159.65, "LOW")):
    put_knob(
        "medium",
        f"isolator.{nm}",
        own(270.15, "ring centre", 0.2),
        own(y, "ring centre", 0.25),
        "isolator",
        f"Isolator {nm}",
        "i" + nm,
        l,
        group_label="MASTER EQ / ISOLATOR",
        manual_ref="guide p.6",
    )
for nm, y, l, p_ in (
    ("master", 81.6, "MASTER", "master"),
    ("booth", 120.6, "BOOTH", "booth"),
    ("phones", 159.65, "PHONES", "phones"),
    ("add_mix", 198.65, "ADD MIX", "addmix"),
):
    put_knob(
        "small",
        f"master.{nm}",
        own(319.13, "knob centre (no ring here)", 0.25),
        own(y, "knob centre", 0.25),
        "master",
        {
            "master": "Master level",
            "booth": "Booth level",
            "phones": "Headphone level",
            "add_mix": "Cue / master mix in the headphones",
        }[nm],
        p_,
        l,
        manual_ref="guide p.6",
    )
P.put(
    "key_white",
    "master.split",
    (
        own(312.0, "cap centre at its own height through both solved cameras", 0.3),
        own(141.5, "cap centre at its own height through both solved cameras", 0.3),
    ),
    "master",
    "Split cue",
    side_label="SPLIT",
    z_base=Hf - 2.6,
    pose="pressed and lit, as on both straight pictures",
    manual_ref="guide p.6",
)
put_knob(
    "small",
    "crossfader.contour",
    own(270.12, "ring centre", 0.2),
    own(198.5, "ring centre", 0.2),
    "crossfader",
    "Crossfader contour",
    "contour",
    None,
    side_labels=["X FADE", "CONTOUR"],
    manual_ref="guide p.7",
)
SLOT = dict(
    y=own(251.8, "slot centre", 0.3),
    x0=own(270.4, "slot end", 0.3),
    x1=own(322.8, "slot end", 0.4),
    w=own(3.0, "slot width", 0.25),
)
XCAP = 280.0
P.put(
    "crossfader_cap",
    "crossfader.fader",
    (
        hero_(XCAP, "as the front corner photo shows it, near the X end; 295.3 on the straight Radius picture", 0.5),
        own(251.6, "cap centre", 0.5),
    ),
    "crossfader",
    "Crossfader",
    slot=SLOT,
    orientation_travel="x",
    z_base=Hf - 0.95,
    manual_ref="guide p.7",
    pose="all the way to X",
)
P.place(
    "crossfader_stem",
    "crossfader.stem",
    XCAP,
    251.8,
    Hf - 3.0,
    parent="crossfader.fader",
    face="top",
    note="est: starts inside the slot, ends inside the cap",
)
P.place(
    "crossfader_unit",
    "crossfader.unit",
    296.6,
    251.8,
    Hf - 3.2 - 30.0,
    parent="body",
    face="top",
    note="hangs under the faceplate; only a strip shows in the slot",
)
METERS = (("left", 270.1, "LEFT (CUE)", 273.4, 19.9, 10.9), ("right", 319.1, "RIGHT (MIX)", 322.5, 19.4, 11.6))
for nm, x, l, tx, ty, turn in METERS:  # needles as on the straight Radius picture
    y = 30.3
    P.put(
        "vu_dial",
        f"meters.{nm}",
        (own(x, "window centre", 0.25), own(y, "window centre", 0.25)),
        "meters",
        f"VU meter {nm}",
        label=l,
        z_base=round(Hf - D_DIAL - 0.3, 2),
        needle_deg=turn,
        manual_ref="guide p.7",
    )
    P.place("vu_window", f"meters.{nm}.window", x, y, round(Hf - D_DIAL, 2), parent=f"meters.{nm}", face="top")
    P.place(
        "vu_mask",
        f"meters.{nm}.mask",
        x,
        round(y + MASK_Y + (17.0 - MASK_Y) / 2, 2),
        round(Hf - D_MASK - 2.2, 2),
        parent=f"meters.{nm}",
        face="top",
    )
    a = math.radians(turn)
    P.place(
        "vu_needle",
        f"meters.{nm}.needle",
        round(tx - 12.0 * math.sin(a), 2),
        round(ty + 12.0 * math.cos(a), 2),
        round(Hf - D_NEEDLE - 0.2, 2),
        rot=turn,
        parent=f"meters.{nm}",
        face="top",
        note="middle of the needle; its tip stands as on the straight Radius picture",
    )
for g in range(4):
    for i, (y0, y1) in enumerate(VENT_Y):
        gx = round(59.98 + 4.03 * (i - 3) + g * STEP, 2)
        P.put(
            "vent_slot",
            f"vents.{g + 1}_{i + 1}",
            (own(gx, "slot centre", 0.25), own(round((y0 + y1) / 2, 2), "slot centre", 0.25)),
            "vents",
            f"Valve vent {g + 1}, slot {i + 1}",
            d=own(round(y1 - y0, 2), "slot length", 0.4),
            slot=dict(x=gx, y0=y0, y1=y1, w=2.1, end_r=1.05),
            z_base=Hf - 3.25,
        )
    P.place(
        "vent_mesh",
        f"vents.{g + 1}_mesh",
        est(round(60.6 + g * STEP, 2), "the holes stand differently in every unit", 1.4),
        est(177.2, "the holes stand differently in every unit", 1.2),
        Hf - 3.1,
        parent="faceplate",
        face="top",
        note="the point is the middle of one hole",
    )

# ---- places: front and rear -------------------------------------------------------------------------------------------------
P.put(
    "phones_jack",
    "front.phones",
    (hero_(JACK[0], "socket centre", 0.4), hero_(JACK[1], "socket centre above the desk, 46.7 mm below the faceplate top", 1.3)),
    "front",
    "Headphones, 6.35 mm",
    face="front",
)
Z = lambda y: rear_(round(Hf - y, 2), "centre", 0.4)
X = lambda v: rear_(round(xb(v), 2), "centre", 0.3)
for nm, (x, y) in zip("lr", XLRM):
    P.put(
        "xlr_male",
        f"rear.master_{nm}",
        (X(x), Z(y)),
        "rear",
        f"Master Out {nm.upper()}",
        face="rear",
        label="MASTER OUT",
        sublabel=nm.upper(),
    )
for (x, y), (nm, l, s) in zip(
    JACKS,
    (
        ("aux_return_l", "AUX RETURN / INSERT", "L"),
        ("aux_return_r", "AUX RETURN / INSERT", "R"),
        ("booth_l", "BOOTH OUT", "L"),
        ("booth_r", "BOOTH OUT", "R"),
        ("aux_out_l", "AUX OUT", "L"),
        ("aux_out_r", "AUX OUT", "R"),
    ),
):
    P.put("jack_rear", f"rear.{nm}", (X(x), Z(y)), "rear", f"{l.capitalize()} {s}", face="rear", label=l, sublabel=s)
for nm, (x, y) in zip("lr", RECS):
    P.put(
        "rca",
        f"rear.record_{nm}",
        (X(x), Z(y)),
        "rear",
        f"Record Out {nm.upper()}",
        face="rear",
        label="RECORD OUT",
        sublabel=nm.upper(),
    )
for ch, xl in XL.items():
    for kind, dx in (("PHONO", 0.0), ("LINE", 14.0)):
        for nm, y in (("l", 21.99), ("r", 35.98)):
            P.put(
                "rca",
                f"rear.ch{ch}_{kind.lower()}_{nm}",
                (X(xl + dx), Z(y)),
                "rear",
                f"Channel {ch} {kind.lower()} in {nm.upper()}",
                face="rear",
                label="CH " + {1: "ONE", 2: "TWO", 3: "THREE", 4: "FOUR"}[ch],
                sublabel=kind,
            )
for i, (x, y) in enumerate(((168.95, 29.95), (288.95, 29.95))):
    P.put("ground_post", f"rear.ground_{i + 1}", (X(x), Z(y)), "rear", f"Earth post {i + 1}", face="rear")
P.put("key_insert", "rear.insert_on", (X(INSON[0]), Z(INSON[1])), "rear", "Insert On", face="rear", label="INSERT ON")
for (x, y), n in zip(MICON, (2, 1)):
    P.put("key_insert", f"rear.mic{n}_on", (X(x), Z(y)), "rear", f"Mic {n} On", face="rear", label="MIC ON")
for (x, y), n in zip(XLRF, (2, 1)):
    P.put("xlr_female", f"rear.mic{n}", (X(x), Z(y)), "rear", f"Mic {n} in, XLR", face="rear", label=f"MIC {n}")
P.put("power_switch", "rear.power", (X(112.75), Z(26.0)), "rear", "Power", face="rear", label="POWER", sublabel="ON")
P.put(
    "dc_socket",
    "rear.dc",
    (X(113.4), Z(63.2)),
    "rear",
    "DC inlet, 18 to 19 V",
    face="rear",
    label="DC 18-19V",
    sublabel="30W MAX",
)
P.put("cable_clip", "rear.cable_clip", (X(101.0), Z(50.25)), "rear", "Cable clip", face="rear", rot_deg=2.0)
P.put("serial_label", "rear.serial", (X(177.7), Z(67.7)), "rear", "Serial number", face="rear", label="SERIAL NUMBER")

# ---- printing: top ----------------------------------------------------------------------------------------------------------
WHITE = "#e9ebee"
line = lambda pts, w, what, src="TOPL+TOPR", face="top": P.print(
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
    "TOPR",
)
around = lambda x, y, r: [round(x - r, 2), round(y - r, 2), round(x + r, 2), round(y + r, 2)]
say = lambda t, x0, y0, x1, y1, src="TOPL": P.text(
    t, box(round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2), src), color=WHITE, style="condensed medium"
)


def fill(pts, what, src="TOPL", face="top"):
    P.print(
        "printed_icon",
        [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
        src,
        face=face,
        color=WHITE,
        outline=[[round(p[0], 2), round(p[1], 2)] for p in pts],
        what=what,
    )


def ring(x, y, r, arcs, w, what):
    P.print(
        "printed_arc",
        around(x, y, r + w / 2),
        "TOPL+TOPR",
        centre=[round(x, 2), round(y, 2)],
        r_outer=round(r + w / 2, 3),
        arcs=[dict(a0=a, a1=b, w0=w, w1=w) for a, b in arcs],
        color=WHITE,
        angles=CLOCK,
        what=what,
    )


def dot(x, y, dia, what):
    P.print(
        "printed_dots", around(x, y, dia / 2), "TOPL", points=[[round(x, 2), round(y, 2)]], dot_mm=dia, color=WHITE, what=what
    )


DASH = [(-149.6 + 14.58 * i, -140.2 + 14.58 * i) for i in range(10)]
CHW = [
    ("AUX", 26.9, 4.6, 32.6, 7.8),
    ("+10", 36.8, 26.95, 40.7, 30.0),
    ("∞", 19.55, 27.55, 23.3, 29.4),
    ("PRE", 14.55, 30.95, 19.65, 34.2),
    ("0", 29.25, 34.1, 30.6, 37.0),
    ("TRIM", 37.95, 33.55, 45.3, 36.8),
    ("+10", 36.6, 57.0, 40.55, 59.95),
    ("RIAA", 12.6, 56.95, 18.95, 60.15),
    ("LINE", 12.6, 61.55, 18.8, 64.8),
    ("0", 29.2, 66.65, 30.65, 69.65),
    ("HIGH", 41.05, 68.95, 48.8, 72.65),
    ("-20", 18.35, 89.7, 22.8, 92.75),
    ("+6", 37.2, 89.55, 40.45, 92.7),
    ("0", 29.2, 94.7, 30.65, 97.7),
    ("MID", 41.05, 96.85, 47.8, 100.55),
    ("-20", 18.35, 117.75, 22.8, 120.8),
    ("+6", 37.3, 117.65, 40.45, 120.8),
    ("0", 29.2, 122.75, 30.65, 125.75),
    ("LOW", 41.05, 124.95, 48.55, 128.7),
    ("-20", 18.45, 145.85, 22.8, 149.0),
    ("+6", 37.4, 145.85, 40.65, 149.05),
    ("CUE", 40.3, 152.95, 48.45, 157.95),
    ("OFF", 20.1, 169.55, 24.7, 172.8),
    ("X", 14.4, 175.2, 16.2, 178.6),
    ("Y", 31.45, 175.3, 33.1, 178.6),
    ("XFADE", 19.4, 181.05, 28.4, 184.45),
    ("PK", 15.35, 192.2, 18.85, 195.7),
    ("+9", 15.4, 197.3, 18.95, 200.7),
    ("+6", 15.4, 202.5, 18.95, 205.85),
    ("+3", 15.6, 207.55, 18.85, 210.95),
    ("0", 17.05, 212.55, 18.85, 215.95),
    ("-3", 16.15, 217.65, 18.85, 221.1),
    ("-6", 15.9, 222.8, 18.85, 226.2),
    ("-9", 15.9, 227.9, 18.85, 231.2),
    ("-12", 14.9, 233.0, 18.95, 236.35),
    ("-25", 14.05, 238.05, 18.95, 241.5),
]
CHN = [(12.2, 258.3, 21.2, 263.1), (71.2, 258.2, 81.4, 263.2), (131.1, 258.4, 141.6, 263.4), (191.2, 258.3, 201.4, 263.3)]
FC = [
    (42.02, 251.72),
    (102.08, 251.7),
    (162.14, 251.69),
    (222.2, 251.67),
]  # centres of the printed fader scales, fitted to 0.015 mm
for ch in (1, 2, 3, 4):
    dx = (ch - 1) * STEP
    for t, x0, y0, x1, y1 in CHW:
        say(t, x0 + dx, y0, x1 + dx, y1)
    say(f"CH {ch}", *CHN[ch - 1], "TOPR")
    line([(25.0 + dx, 6.5), *corner(18.3 + dx, 7.9, 1.4, 0, -90), (16.9 + dx, 29.65)], 0.45, "bracket from AUX down to PRE")
    line([(7.45 + dx, 59.92), (11.5 + dx, 59.92)], 0.4, "icon: key out, ground line")
    line([(8.35 + dx, 59.7), (8.35 + dx, 57.2), (10.5 + dx, 57.2), (10.5 + dx, 59.7)], 0.45, "icon: key out, key")
    line([(7.45 + dx, 64.55), (11.55 + dx, 64.55)], 0.4, "icon: key pressed, ground line")
    line([(8.35 + dx, 64.35), (8.35 + dx, 63.4), (10.55 + dx, 63.4), (10.55 + dx, 64.35)], 0.42, "icon: key pressed, key")
    for y, w in ((47.26, "Trim"), (79.56, "High"), (107.61, "Mid"), (135.65, "Low")):
        ring(
            30.02 + dx,
            y,
            11.23,
            DASH + [(8.3, 151.4)],
            0.9,
            f"{w} scale: ten dashes (cut) and a solid band (boost); a0 and a1 are the cut ends, square, never rounded past them",
        )
    fill([(16.75 + dx, 176.9), (18.95 + dx, 174.95), (18.95 + dx, 178.85)], "solid triangle left of the toggle")
    fill([(30.75 + dx, 176.95), (28.8 + dx, 174.95), (28.8 + dx, 178.95)], "solid triangle right of the toggle")
    if ch < 4:
        line([(round(59.98 + dx, 2), 41.3), (round(59.98 + dx, 2), 159.5)], 0.5, "divider between two channels, upper part")
        line(
            [(round(59.98 + dx, 2), 194.4), (round(59.98 + dx, 2), 236.4)],
            0.5,
            "divider between two channels, lower part (longer on the Linear 4V)",
            "TOPR",
        )
    if ch < 3:
        say(f"MIC {ch} I/P SELECT", 49.1 + dx, 15.85, 72.35 + dx, 19.3)
        say("(DISABLES RIAA)", 49.6 + dx, 20.9, 71.7 + dx, 24.3)
        line(
            [(49.15 + dx, 25.3), *corner(47.65 + dx, 59.4, 1.5, 90, 180), (29.85 + dx, 60.9)],
            0.45,
            "bracket from the mic words to the RIAA / LINE key",
        )
        fill([(53.0 + dx, 4.8), (54.95 + dx, 8.1), (51.1 + dx, 8.1)], "icon: arrow to the rear")
        line([(53.0 + dx, 8.0), *corner(54.4 + dx, 9.25, 1.4, -90, -180), (57.4 + dx, 10.65)], 0.45, "icon: arrow stem")
        ring(60.88 + dx, 10.5, 2.5, [(0, 360)], 0.45, "icon: XLR plug, ring")
        for u, v in ((59.9, 9.95), (61.9, 9.95), (60.9, 11.45)):
            dot(u + dx, v, 1.25, "icon: XLR plug, pin")
    # fader scale: circle and angles fitted on the Radius picture
    fx, fy = FC[ch - 1]
    for i in range(19):
        t = 121.4 + 15.65 * i
        block(
            fx + 18.38 * math.cos(math.radians(t)),
            fy + 18.38 * math.sin(math.radians(t)),
            t,
            1.6,
            1.6,
            "fader scale square 1.6 x 1.6, turned with the radius",
        )
    block(fx + 9.42, fy + 16.53, 60.3, 3.2, 2.8, "large mark 3.2 x 2.8, long side along the radius: fader fully up")
for t, *b in [
    ("LEFT", 262.65, 4.35, 269.9, 8.65),
    ("(CUE)", 270.65, 5.0, 277.95, 8.65),
    ("RIGHT", 309.65, 3.95, 319.3, 8.1),
    ("(MIX)", 319.95, 4.8, 327.85, 8.15),
    ("4 VALVE PROFESSIONAL DJ MIXER", 266.4, 52.85, 322.95, 57.15),
    ("HIGH", 252.45, 61.0, 260.65, 65.15),
    ("MID", 252.95, 100.1, 260.4, 104.25),
    ("LOW", 252.55, 139.15, 260.75, 143.4),
    ("MASTER EQ/", 260.4, 176.95, 279.4, 181.05),
    ("ISOLATOR", 262.3, 181.2, 277.2, 185.15),
    ("X FADE", 284.4, 194.35, 295.7, 198.15),
    ("CONTOUR", 282.95, 200.15, 298.15, 204.45),
    ("MASTER", 311.7, 65.45, 326.4, 69.8),
    ("BOOTH", 313.45, 104.05, 324.95, 108.45),
    ("SPLIT", 317.7, 139.2, 327.2, 143.45),
    ("PHONES", 311.95, 172.7, 326.45, 177.05),
    ("ADD MIX", 310.95, 212.55, 327.05, 216.8),
    ("∞", 309.35, 89.55, 313.15, 91.55),
    ("+10", 324.95, 88.95, 329.05, 92.3),
    ("∞", 309.45, 128.75, 313.15, 130.8),
    ("+10", 325.05, 128.05, 329.15, 131.3),
    ("∞", 308.7, 167.85, 312.55, 169.8),
    ("MAX", 323.85, 167.2, 329.8, 170.15),
    ("∞", 309.7, 207.0, 313.6, 209.0),
    ("0", 326.7, 206.2, 328.55, 209.55),
    ("X", 264.85, 240.2, 268.3, 246.3),
    ("Y", 325.45, 240.7, 328.8, 246.8),
]:
    say(t, *b)
for i, y in enumerate((81.44, 120.51, 159.58)):
    ring(
        270.2,
        y,
        15.2,
        [(a + 0.3, b) for a, b in DASH] + [(8.8, 151.0)],
        1.07,
        "isolator scale: ten dashes (cut) and a solid band (boost); a0 and a1 are the cut ends, square, never rounded past them",
    )
    say("0", 269.1, y - 17.9, 271.2, y - 14.0)
    say("∞", 256.6, 95.35 + 39.06 * i, 261.65, 97.9 + 39.06 * i)
    say("+12", 278.2, 94.75 + 39.06 * i, 283.65, 98.9 + 39.06 * i)
line([(261.4, 61.3), (263.9, 61.3), *corner(263.2, 64.6, 3.3, 12, 78), (266.45, 65.1)], 0.3, "icon: high band filter curve")
line(
    [
        (261.8, 100.45),
        (263.0, 100.45),
        (263.75, 100.95),
        (264.3, 102.2),
        (264.9, 104.1),
        (265.5, 102.2),
        (266.05, 100.95),
        (266.8, 100.45),
        (268.0, 100.45),
    ],
    0.3,
    "icon: mid band filter curve",
)
line([(261.8, 143.05), (262.4, 141.2), (263.2, 140.05), (264.2, 139.5), (266.85, 139.5)], 0.3, "icon: low band filter curve")
ring(
    270.15,
    198.55,
    11.22,
    [(round(-149.9 + 14.53 * i, 2), round(-140.7 + 14.53 * i, 2)) for i in range(21)],
    0.9,
    "contour scale: 21 dashes; a0 and a1 are the cut ends, square, never rounded past them",
)
line([(260.35, 210.1), (263.95, 212.1)], 0.5, "icon: soft crossfader curve, first bar")
line([(260.35, 212.1), (263.95, 210.1)], 0.5, "icon: soft crossfader curve, second bar")
line([(276.2, 212.15), (276.95, 210.0), (279.35, 210.0), (280.05, 212.15)], 0.5, "icon: sharp crossfader curve")
line([(249.12, 60.6), (249.12, 159.6)], 0.5, "divider between channel 4 and the isolator")
line([(277.6, 185.8), *corner(255.2, 187.8, 2.0, 0, -90), (253.2, 226.9)], 0.45, "bracket round the contour knob")
line([(297.2, 80.7), (297.2, 161.15)], 0.5, "divider between isolator and master")
line([(305.6, 101.4), (332.75, 101.4)], 0.6, "divider between MASTER and BOOTH")
line([(307.75, 141.35), *corner(305.2, 142.85, 1.5, 0, -90), (303.7, 212.6)], 0.5, "bracket from the Split key down to ADD MIX")
line([(337.15, 60.75), (337.15, 226.8)], 0.5, "line at the right of the master section")
for i in range(9):
    h0, h1 = 4.15 - 0.42 * i, 0.9 + 0.42 * i
    P.print(
        "printed_fill",
        [round(270.45 + 2.88 * i, 2), round(247.2 - h0 / 2, 2), round(271.55 + 2.88 * i, 2), round(247.2 + h0 / 2, 2)],
        "TOPL+TOPR",
        color=WHITE,
        corner_r=0.1,
        what="crossfader scale, rear row: grows toward X",
    )
    P.print(
        "printed_fill",
        [round(298.65 + 2.89 * i, 2), round(256.2 - h1 / 2, 2), round(299.75 + 2.89 * i, 2), round(256.2 + h1 / 2, 2)],
        "TOPL+TOPR",
        color=WHITE,
        corner_r=0.1,
        what="crossfader scale, front row: grows toward Y",
    )
fill([(312.6, 276.45), (316.1, 276.45), (314.35, 279.65)], "icon: arrow to the front")
line([(314.35, 276.5), *corner(315.7, 275.6, 1.35, -90, 0), (318.2, 274.25)], 0.45, "icon: arrow stem")
line([*corner(322.3, 276.2, 2.0, -90, 90, 10)], 0.42, "icon: headphones, bow", "TOPL")
fill(
    [(320.7, 275.7), (320.0, 275.9), (319.35, 276.6), (319.15, 277.3), (319.4, 278.0), (320.0, 278.5), (320.7, 278.6)],
    "icon: headphones, left cup",
)
fill(
    [(323.95, 275.7), (324.7, 275.9), (325.35, 276.6), (325.55, 277.3), (325.3, 278.0), (324.7, 278.5), (323.95, 278.6)],
    "icon: headphones, right cup",
)
P.brand([272.8, 213.8, 320.5, 232.5], "TOPL+TOPR", "maker name, script")
P.brand([279.2, 231.6, 315.6, 239.3], "TOPR", "model name")

# ---- printing: meter dials (level = the face of the dial, 7.15 mm below the faceplate) --------------------------------------------------
for x0, y0 in ((270.1, 30.3), (319.1, 30.3)):
    on = lambda q: [round(x0 + q[0], 2), round(y0 + q[1], 2)]
    dial = dict(level=-7.15, src="TOPL")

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
            1.45 * len(t["text"]),
            t["color"],
            "dial: VU scale",
        )
    for t in DIAL["percent"]:
        dword(t["text"], t["centre"], t["height_mm"], 0.85 * len(t["text"]), GREY_, "dial: percent scale")
    dword("VU", DIAL["word"]["centre"], DIAL["word"]["height_mm"], DIAL["word"]["w"], DIAL["word"]["color"], "dial: the word VU")
    xs = [on(v) for v in DIAL["dots"]["points"]]
    P.print(
        "printed_dots",
        [min(v[0] for v in xs) - 0.2, min(v[1] for v in xs) - 0.2, max(v[0] for v in xs) + 0.2, max(v[1] for v in xs) + 0.2],
        points=xs,
        dot_mm=0.28,
        color=GREY_,
        what="dial: marks of the percent scale",
        **dial,
    )
    for k in ("upper", "lower"):
        q = DIAL["brand_zones"][k]
        P.brand([*on(q[:2]), *on(q[2:])], "TOPL", "maker name on the dial")

# ---- printing: rear (x as on the top, z above the desk) ------------------------------------------------------------------------
# read on the flattened rear photo: [x from the viewer's left, height, x, height]; the heights there count from a desk 86 mm below the faceplate top
UP = 86.0 - Hf
rrect = lambda a: [round(xb(a[2]), 2), round(a[1] - UP, 2), round(xb(a[0]), 2), round(a[3] - UP, 2)]
rsay = lambda t, *a, **kw: P.text(
    t,
    box(*rrect(a), "REAR", "photo", 0.3, "word on the flattened rear photo"),
    face="rear",
    color=WHITE,
    style="condensed medium",
    **kw,
)
rline = lambda pts, w, what: line([(xb(x), z - UP) for x, z in pts], w, what, "REAR", "rear")
rfill = lambda pts, what: fill([(xb(x), z - UP) for x, z in pts], what, "REAR", "rear")
for t, *a in [
    ("MASTER OUT", 20.5, 73.75, 42.5, 77.7),
    ("L", 20.0, 64.75, 21.75, 68.6),
    ("R", 20.1, 34.75, 22.1, 38.6),
    ("AUX RETURN / INSERT", 57.85, 73.9, 95.9, 77.9),
    ("L", 93.0, 61.9, 94.6, 65.75),
    ("R", 93.1, 46.4, 95.0, 50.25),
    ("INSERT", 59.6, 63.25, 70.25, 66.5),
    ("RETURN", 59.75, 46.0, 71.4, 49.25),
    ("RING = RETURN", 69.1, 70.5, 85.4, 72.1),
    ("TIP = SEND", 69.1, 67.4, 80.5, 69.0),
    ("N/C", 69.25, 53.25, 72.6, 54.9),
    ("SIG+", 69.1, 50.1, 73.9, 51.75),
    ("INSERT ON", 67.1, 36.5, 83.25, 39.8),
    ("L", 71.1, 29.0, 72.9, 32.9),
    ("R", 85.0, 29.0, 87.0, 32.9),
    ("RECORD OUT", 68.1, 12.3, 89.75, 16.3),
    ("POWER", 106.4, 74.0, 119.0, 77.9),
    ("ON", 110.4, 44.1, 115.1, 47.75),
    ("DC 18-19V", 108.6, 30.5, 119.0, 32.1),
    ("30W MAX", 108.9, 28.5, 118.25, 30.1),
    ("CH FOUR", 130.9, 73.9, 145.9, 77.75),
    ("PHONO", 127.6, 70.3, 136.0, 73.0),
    ("LINE", 143.25, 70.25, 148.5, 72.9),
    ("L", 153.4, 62.1, 155.1, 66.0),
    ("R", 153.5, 48.0, 155.4, 51.9),
    ("BOOTH OUT", 125.4, 26.5, 142.1, 30.0),
    ("L", 153.5, 34.0, 155.1, 37.75),
    ("R", 153.5, 18.9, 155.4, 22.75),
    ("CH THREE", 190.25, 73.9, 206.75, 77.9),
    ("PHONO", 187.75, 70.3, 195.9, 73.0),
    ("LINE", 203.4, 70.3, 208.4, 73.0),
    ("L", 212.6, 62.1, 214.1, 65.9),
    ("R", 212.6, 48.1, 214.5, 51.9),
    ("AUX OUT", 188.25, 26.6, 201.1, 30.0),
    ("L", 213.6, 34.1, 215.1, 37.9),
    ("R", 213.5, 19.1, 215.4, 22.9),
    ("CH TWO", 251.4, 74.1, 265.25, 78.1),
    ("PHONO", 247.9, 70.4, 256.0, 73.1),
    ("LINE", 263.5, 70.5, 268.5, 73.0),
    ("L", 272.6, 62.25, 274.1, 66.0),
    ("R", 272.6, 48.4, 274.5, 52.0),
    ("CH ONE", 312.75, 74.25, 326.1, 78.25),
    ("PHONO", 307.9, 70.5, 316.0, 73.1),
    ("LINE", 323.4, 70.5, 328.4, 73.1),
    ("L", 332.5, 62.4, 334.0, 66.1),
    ("R", 332.5, 48.4, 334.4, 52.25),
    ("MIC 2", 267.75, 36.5, 278.4, 40.5),
    ("MIC 1", 293.9, 36.5, 303.4, 40.5),
    ("MIC ON", 236.0, 14.5, 248.0, 17.9),
    ("MIC ON", 296.1, 14.6, 308.1, 18.0),
    ("SERIAL NUMBER", 169.0, 22.1, 186.25, 23.9),
    ("This device complies with", 218.75, 76.2, 242.75, 78.0),
    ("part 15 of the fcc rules.", 218.75, 73.4, 240.25, 75.5),
    ("Operation is subject to the", 218.75, 70.9, 243.4, 73.0),
    ("following two conditions:", 218.75, 68.3, 241.5, 70.4),
    ("(1) This device may not", 218.75, 65.8, 240.75, 67.9),
    ("cause harmful interference,", 218.75, 63.4, 244.4, 65.3),
    ("and:", 218.75, 61.0, 222.25, 62.6),
    ("(2) This device must", 218.75, 58.1, 237.75, 60.2),
    ("accept any interference", 218.75, 55.5, 240.75, 57.7),
    ("received, including", 218.75, 53.0, 236.25, 55.1),
    ("interference that may", 218.75, 50.5, 238.6, 52.6),
    ("cause undesired operation.", 218.75, 48.0, 243.6, 50.0),
    ("CAN ICES-3 (B)/", 218.75, 45.4, 234.75, 47.5),
    ("NMB-3 (B)", 218.75, 42.9, 228.75, 45.0),
    ("Only use the power supply", 218.75, 37.4, 243.75, 39.5),
    ("shipped with the mixer.", 218.75, 34.9, 239.9, 37.0),
    ("Using any other supply", 218.75, 32.3, 240.25, 34.4),
    ("could cause poor", 218.75, 30.0, 234.9, 31.9),
    ("operation or damage.", 218.75, 27.3, 238.25, 29.4),
]:
    rsay(t, *a)
for x, z0, z1 in (
    (53.44, 12.75, 78.0),
    (101.25, 43.25, 77.6),
    (101.25, 12.6, 28.0),
    (124.2, 12.5, 78.0),
    (169.06, 63.75, 78.0),
    (217.75, 44.7, 78.1),
    (217.75, 20.6, 41.0),
    (244.8, 44.75, 78.1),
    (244.8, 27.1, 41.4),
    (288.9, 64.0, 78.2),
):
    rline([(x, z0), (x, z1)], 0.45, "divider")
for x0, x1, z in ((128.5, 148.75, 42.75), (189.1, 209.4, 42.8), (249.1, 269.4, 43.1), (309.0, 329.4, 43.15)):
    rline([(x0, z), (x1, z)], 0.45, "divider below the phono sockets")
# white bars that link two sockets; their ends are hollow round the collars
for bx, by, flat_lying in [(x + d, 28.98, 0) for x in XL.values() for d in (0, 14.0)] + [
    (85.9, 29.45, 0),
    (145.9, 57.5, 0),
    (205.89, 57.5, 0),
    (78.95, 63.9, 1),
]:
    hollow = [
        [round(7.05 - math.sqrt(5.68**2 - v * v), 3), v] for v in (2.85, 2.4, 1.8, 1.2, 0.6, 0.0, -0.6, -1.2, -1.8, -2.4, -2.85)
    ]
    q = hollow + [[-u, v] for u, v in reversed(hollow)]
    fill(
        [(xb(bx + (u if flat_lying else v)), Hf - (by + (v if flat_lying else u))) for u, v in q],
        "white bar that links two sockets, 5.8 wide; its two ends are hollow round the collars",
        "REAR",
        "rear",
    )
# earth signs under both posts
for x in (168.9, 288.9):
    rline([(x, 49.9), (x, 46.5)], 0.45, "earth sign, stem")
    for half, z in ((3.15, 46.35), (2.15, 45.35), (1.15, 44.4), (0.6, 43.3)):
        rline([(x - half, z), (x + half, z)], 0.4, "earth sign, bar")
# signal-flow icons: plug outline, arrow, two contacts
for z in (0.0, 17.2):
    rline([(56.15, 48.05 + z), (57.75, 48.05 + z), (57.75, 54.8 + z), (56.15, 54.8 + z), (56.15, 48.05 + z)], 0.35, "icon: plug")
    rline([(57.0, 48.0 + z), (57.0, 49.0 + z)], 0.35, "icon: plug, stem")
    rline([(55.95, 48.95 + z), (58.25, 48.95 + z), (57.1, 47.05 + z), (55.95, 48.95 + z)], 0.35, "icon: plug, arrow")
    rline([(59.1, 53.4 + z), (59.6, 53.0 + z), (60.4, 53.95 + z), (69.0, 53.95 + z)], 0.35, "icon: upper contact")
    rline([(61.1, 51.0 + z), (61.7, 50.6 + z), (62.6, 51.3 + z), (63.2, 50.6 + z), (69.0, 50.6 + z)], 0.35, "icon: lower contact")
    rline([(65.5, 53.9 + z), (65.5, 51.6 + z), (64.5, 51.2 + z)], 0.35, "icon: switch contact")
    P.print(
        "printed_dots",
        rrect([64.95, 53.4 + z, 66.05, 54.5 + z]),
        "REAR",
        face="rear",
        points=[[round(xb(65.5), 2), round(53.95 + z - UP, 2)]],
        dot_mm=1.1,
        color=WHITE,
        what="icon: joint",
    )


def rring(x, z, r, a0, a1, w, what):
    """arc on the rear; angles as the viewer behind the unit sees them: 0 = up, clockwise"""
    P.print(
        "printed_arc",
        rrect([x - r - w / 2, z - r - w / 2, x + r + w / 2, z + r + w / 2]),
        "REAR",
        face="rear",
        centre=[round(xb(x), 2), round(z - UP, 2)],
        r_outer=round(r + w / 2, 3),
        arcs=[dict(a0=-a1, a1=-a0, w0=w, w1=w)],
        color=WHITE,
        angles="0 = up, counted toward larger x",
        what=what,
    )


# polarity sign under the DC inlet
rring(113.5, 14.2, 2.6, 107, 426, 0.4, "polarity sign, outer ring, open at the right")
rring(113.5, 14.2, 1.2, 0, 360, 0.3, "polarity sign, inner ring")
for p, q in (
    ((106.4, 14.2), (108.5, 14.2)),
    ((109.1, 14.2), (110.9, 14.2)),
    ((114.7, 14.2), (119.0, 14.2)),
    ((119.6, 14.2), (121.75, 14.2)),
    ((120.7, 13.1), (120.7, 15.25)),
):
    rline([p, q], 0.4, "polarity sign, minus, leads and plus")
# crossed-out bin
for p, q in (((8.0, 77.5), (16.1, 69.3)), ((16.1, 77.5), (8.0, 69.3))):
    rline([p, q], 0.25, "crossed-out bin, cross")
rline([(10.3, 75.8), (10.7, 70.4), (12.4, 70.4)], 0.25, "crossed-out bin, left side and floor")
rline([(13.95, 75.8), (13.55, 71.7)], 0.25, "crossed-out bin, right side")
rline([(10.0, 76.2), (14.3, 76.2)], 0.3, "crossed-out bin, lid")
P.print(
    "printed_dots",
    rrect([12.35, 69.6, 14.15, 71.4]),
    "REAR",
    face="rear",
    points=[[round(xb(13.25), 2), round(70.5 - UP, 2)]],
    dot_mm=1.8,
    color=WHITE,
    what="crossed-out bin, wheel",
)
rfill([(8.88, 67.0), (15.38, 67.0), (15.38, 68.75), (8.88, 68.75)], "bar below the crossed-out bin")
rring(11.44, 32.06, 3.4, 0, 360, 0.4, "altitude sign, ring")
rfill(
    [(8.6, 32.0), (9.9, 34.2), (10.2, 33.9), (11.44, 35.2), (12.7, 33.9), (13.0, 34.2), (14.3, 32.0)], "altitude sign, mountains"
)
rsay("≤2000m", 8.75, 30.1, 14.15, 31.5)
rring(11.19, 17.06, 3.4, 0, 360, 0.4, "steam sign, ring")
rline([(8.7, 19.4), (12.4, 16.1)], 0.35, "steam sign, slash")
for k in (0.0, 1.45, 2.9):
    rline([(9.9 + k, 19.6), (9.5 + k, 18.9), (10.0 + k, 18.0), (10.3 + k, 17.3), (9.9 + k, 16.6)], 0.3, "steam sign, steam")
rfill([(7.8, 16.2), (14.6, 16.2), (14.1, 15.1), (12.9, 14.1), (11.19, 13.7), (9.5, 14.1), (8.3, 15.1)], "steam sign, water")
P.brand(rrect([7.8, 57.4, 15.35, 62.6]), "REAR", "approval mark: CE", face="rear")
P.brand(rrect([6.8, 43.4, 16.6, 50.7]), "REAR", "approval mark: RCM", face="rear")
P.brand(rrect([335.9, 17.8, 338.0, 77.4]), "REAR", "turned maker line at the right edge", face="rear")
P.brand(rrect([339.4, 31.8, 343.2, 61.1]), "REAR", "turned maker name with its sign", face="rear")

# ---- the versions ----------------------------------------------------------------------------------------------------------------
P.extra["variants"] = [
    dict(
        name="Radius 4V, black (2018)",
        measured=True,
        note="this packet; unit of the maker pictures",
        sources=["HERO", "TOPR", "REAR"],
    ),
    dict(
        name="Linear 4V, black (2018)",
        measured="packet mastersounds-linear-4v",
        sources=["TOPL", "B00", "B02"],
        same=["case, faceplate outline, screws, all print and controls apart from the channel faders", "rear panel"],
        differs=[
            "Line faders with a slot, two screws and a printed row of marks in every channel in place of the large knobs.",
            "The dividers between the channels run down to y 263 instead of 236.",
            "Model name LINEAR 4V; CH 1 to CH 4 stand further right.",
        ],
    ),
    dict(
        name="Four Valve MK2 (2023) and Union Audio four.valve",
        measured=False,
        sources=["MS4TOP", "MS4SIDE"],
        differs=[
            "High-pass knob per channel, round vent holes in the side walls, no XLR mic sockets seen on the pictures; another printing."
        ],
    ),
]
P.extra["poses"] = dict(
    note="pointer angles ("
    + CLOCK
    + "); the assembled pose uses R: the front corner photo and the straight Radius picture were taken with the same settings, the crossfader alone stands at X on the front corner photo",
    HERO={k: v["H"][0] if v["H"][0] == v["H"][0] and v["H"][1] > 1.2 * v["H"][2] else None for k, v in POSE.items()},
    TOPR={k: v["R"][0] for k, v in POSE.items()},
    TOPL={k: v["L"][0] for k, v in POSE.items() if k[0] != "f"},
    crossfader_x=dict(HERO=280.0, TOPR=295.3, TOPL=294.4),
    meter_needles=dict(TOPR=[10.9, 11.6], TOPL=[19.7, 19.7]),
)

# ---- checks ---------------------------------------------------------------------------------------------------------------------
P.check(
    "width against depth of the faceplate on the straight Radius picture (depth from the published width)",
    round(350 / 1.2410, 2),
    282,
    "SPEC",
    0.3,
)
P.check("the same on the straight Linear picture", round(350 / 1.2413, 2), 282, "SPEC", 0.3)
P.check("height without feet and knobs, against the printed 80 mm", 78.0, 80, "SPEC", 3)
P.check("faceplate above the desk, against the 84 mm of the later mixer with the same case", H, 84, "BONEDO", 2)
P.check(
    "aluminium disc of the channel faders above the faceplate on the solved photo, against the two.valve knob",
    19.2,
    18.7,
    "SIGF2",
    3,
)
P.check("aluminium disc of the small knobs above the faceplate, against the two.valve knob", 15.1, 14.93, "SIGF2", 2)
P.check("aluminium disc of the isolator knobs above the faceplate, against the two.valve knob", 17.4, 16.97, "SIGF2", 3)
P.check("aluminium disc of the channel faders, diameter, against the two.valve knob", 23.08, 23.0, "SIGTOP", 1)
P.check("channel spacing of the phono sockets on the rear, against the channel spacing of the knobs", 60.0, 60.03, "TOPL", 0.3)

# ---- proof and words -------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{WORK}/flat.json"):
    P.flat_file("TOPR", "work/flat.json")
for key, f in (("HERO", "hero"), ("TOPR", "topr"), ("TOPL", "topl"), ("REAR", "rear")):
    if os.path.exists(f"{WORK}/cam-{f}.json"):
        P.camera_file(key, f"work/cam-{f}.json")
P.gaps = [
    "Bottom picture: none found (maker, shops, reviews, used units). Vents or labels in the base are not known; how far the feet stand from the front and rear edges is taken from the maker's drawing of the elara.6.",
    "Inside picture: none found.",
    "Left side picture: none found. The left wall is drawn as the mirror image of the right one, which the front corner photo shows with three slots.",
    "Right side picture straight on: none found; the wall was laid flat from the solved front corner photo (2.6 px per mm), its last 30 mm at the rear and the lower front corner lie outside that photo: relief slot and side screws come from the two.valve.",
    "Front picture straight on: none found; the front wall was read on the solved front corner photo and on two bonedo photos of the Linear 4V, which has the same case.",
    "Height: the guide prints 80 mm. Case and faceplate measure 78 mm; with the feet as the solved rear photo shows them (6.6 mm) the faceplate stands 84.6 mm above the desk. The same foot is drawn 8 mm high for later mixers, then it would be 86. The knobs reach 19 mm higher.",
    "Side shapes of knobs, keys, toggle, cue key and sockets are the ones fitted on big pictures of the two.valve. On this mixer they were compared on the solved photo and on the straight pictures: aluminium discs lie 0.2 to 0.5 mm higher here, everything else within the picture's limit of 0.2 to 0.4 mm.",
    "RIAA / Line and Split keys: height out (5.9) and pressed (3.3) come from one test photo of the Two Valve MK2.",
    "Female XLR sockets: measured from the front only; how far collar and tab stand out is an estimate.",
    "Crossfader: the guide says Penny & Giles; type and size of the body are not known, only the slot, the screws 61 mm apart and the cap.",
    "The perforated sheet behind the vents: pitch and hole size from the two.valve; the place of its holes differs between units and is not measured here.",
    "The LinearPOWER supply (sold separately) is on maker pictures but no size of it was found: left out.",
    "Shop and auction pages that turn the tool away (thomann, reverb, eBay, djmag, ra.co) were left alone.",
]
P.brief = dict(
    summary="A flat black desktop mixer, 350 x 282 mm: a folded sheet case with three long slots in the side wall, a 2 mm fine-grained black faceplate, 32 gloss black scooped knobs with spun aluminium discs, two round VU meters and four seven-slot valve vents.",
    start_from="mastersounds-two-valve-mk2: the same knobs, cue key, meters, toggles, LEDs, vents, crossfader cap, screws, sockets, earth post and case construction. New here: the printing, the 350 mm case, the slotted side walls, white keys, female XLR sockets. mastersounds-linear-4v shares everything but the channel faders.",
    new_shapes=[
        "Case side wall with three long slots (case_side).",
        "Female XLR socket with a metal push tab (xlr_female).",
        "350 mm faceplate, tray and rear panel (top_cover, case, rear_panel).",
        "Opal key used for RIAA / Line and Split (key_white).",
    ],
)
P.play = [
    "AUX (each channel): sends the channel to an outside effect; PRE key pressed = before the fader.",
    "TRIM: input gain, up to +10. RIAA / LINE key: out = turntable, pressed and lit = line.",
    "Channels 1 and 2: MIC ON at the rear swaps the phono input for the microphone.",
    "HIGH, MID, LOW: -20 to +6 dB at 5 kHz, 1 kHz, 100 Hz.",
    "X / Y toggle: sends the channel to one side of the crossfader; middle = off.",
    "Level LEDs: channel level from -25 to peak.",
    "CUE: sends the channel to the headphones, ring lights red.",
    "Large knobs: rotary channel faders, fully left = off, large mark = full level.",
    "Isolator HIGH, MID, LOW: cut a band completely or lift it up to +12 dB, on the whole mix; crossover at 350 Hz and 3.5 kHz.",
    "MASTER and BOOTH: output levels. PHONES: headphone level. ADD MIX: blends cue and master in the headphones. SPLIT: cue on one ear, master on the other.",
    "Crossfader blends X and Y; X FADE CONTOUR changes its curve from soft to sharp.",
    "VU meters: left (cue) and right (mix); their light turns red over +6 VU.",
]
if __name__ == "__main__":
    OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ok = P.write(OUT)
    sys.exit(0 if ok else 1)
