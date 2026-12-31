"""MasterSounds Radius 2 packet (launch edition, November 2016).
Run:  /home/user/envs/measure/bin/python tools/packet.py [out folder]      (needs the private raw folder; see sources.json)

Measured unit: the black launch edition as the maker photographed it in 2016. The silver launch unit, the later MK1 units (2017 to 2022),
the blue edition of 2023 and the MK2 are kept apart in dossier.json under "variants".
Places: mm on the faceplate, origin rear-left corner, x right, y toward the player. Heights of pieces count from the faceplate."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
import kit as _kit

ID = "mastersounds-radius-2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
WORK = f"{P.raw}/work"
read = lambda name: json.load(open(f"{WORK}/{name}"))


# ---- sources -------------------------------------------------------------------------------------------------------------
def pic(key, part, title, tol=None):
    f = [x for x in sorted(os.listdir(f"{P.raw}/photo")) if part in x][0]
    P.source(key, "photo/" + f, title=title, **(dict(tag="photo", tol=tol) if tol else {}))


pic("TOP", "Radius-2-BLACK-Final", "Maker picture 2016, black launch unit straight from above, 5175 px (12.3 px per mm)", 0.15)
pic("TOPS", "Radius-2-SILVER-Final", "Maker picture 2016, silver launch unit straight from above, 5175 px", 0.2)
pic(
    "REAR",
    "djworx_Radius-2-Rear-Final",
    "Maker picture 2016, rear panel of the launch unit, straight, 5175 px (14.5 px per mm)",
    0.2,
)
pic(
    "CLOSE",
    "Black-Closeup",
    "Maker picture 2016, black launch unit close from the front left, 1200 px: left wall, front wall, sides of knobs and keys",
    0.3,
)
pic("REARS", "Rear-Finalsmall", "Maker picture 2016, rear, smaller copy")
pic("DTT", "djtechtools_radius2-analog", "DJ TechTools, launch unit from above, 1280 px")
pic("AFSI", "256738", "Audiofanzine, silver launch unit from above")
pic(
    "BSTOCK",
    "radius-2-black-mk1-b-stock",
    "Maker shop photo, later black MK1 unit straight from above, 3000 px: phones socket stands out at the front",
    0.3,
)
pic("PLBK", "radius-2-mk1-black-faceplate", "Maker shop picture, bare black MK1 faceplate, 1080 px: every hole", 0.25)
pic("PLSI", "radius-2-mk1-silver-faceplate", "Maker shop picture, bare silver MK1 faceplate, 1080 px: every hole", 0.25)
pic("PLMK2", "radius-2-mk2-grey-faceplate", "Maker shop picture, bare faceplate of the Radius 2 MK2: another layout")
pic("UNDER", "6493445", "Audiofanzine, photo of an owner, blue unit of 2023 from below, 4032 px: feet, vent field, screws", 1.0)
pic("BLUE", "6493446", "Audiofanzine, photo of an owner, blue unit of 2023 from above, switched on")
pic(
    "USEDREAR",
    "6785432",
    "Audiofanzine, photo of an owner, later black unit from behind and above, 4032 px: folded rear panel, sockets, knobs from the side",
)
pic("USEDREAR2", "7018054", "Audiofanzine, photo of an owner, later black unit, rear with leads plugged in")
pic("USEDVU", "6785434", "Audiofanzine, photo of an owner, later black unit, meters and master knobs close")
pic("USEDCH", "6785433", "Audiofanzine, photo of an owner, later black unit, channel knobs close")
pic("USEDTOP", "6785430", "Audiofanzine, photo of an owner, later black unit from above")
pic(
    "V3",
    "Radius-group",
    "djworx, third series of 2020: Radius 2 and Radius 4 from above, 2048 px; phones socket stands out at the front",
)
pic(
    "SIS4V",
    "factmag_mastersounds-radius-4v",
    "Maker picture 2018 of the sister Radius 4V from the front right: right wall with the same three slots, front wall, phones socket",
    3.0,
)
pic(
    "SIGF2",
    "signaturetwo.valvefront2",
    "Maker picture of the sister two.valve, low front view, 4391 px: the same small and medium knobs from the side",
    0.2,
)
pic(
    "SIGL2",
    "signaturetwo.valveleft2",
    "Maker picture of the sister two.valve from the front left, close, 5112 px: the same small and medium knobs from the side",
    0.2,
)
pic("SIGTOP2", "signaturetwo.valvetop2", "Maker picture of the sister two.valve, cue keys and toggles close, 4924 px", 0.2)
pic("SIGREAR", "signature_two.valve_rear", "Maker picture of the sister two.valve, rear sockets close, 3613 px", 0.3)
pic("E6UNDER", "elara_6-2048", "bonedo test photo, sister elara.6 from below: the later 38 mm foot with recess and screw")
pic("KNOBPIC_F", "33d21119", "RN-99F knob on its own, close (type of the small knob)")
pic("KNOBPIC_D", "4df8ad30", "RN-99D knob on its own, close (type of the medium knob)")
pic("KNOBPIC_C", "dd4c4bf7", "RN-99C knob on its own, close (type of the large knob)")
P.source(
    "CUEDRW",
    "photo/sparkfun_SPDTLEDRingPushbutton-Dimensions.png",
    title="Drawing with sizes of a 16 mm ring-lit metal push button: bezel 17.97, thread 15.86, 30.98 long",
    tag="drw",
    tol=0.2,
)
page = lambda k, u, t: P.source(k, url=u, title=t, kind="page")
page(
    "MANUAL",
    "https://manuals.online/mastersounds/mixer/union-audio-radius-2/user-manual/1flj5",
    "User manual of the Radius 2 (Union Audio): 230 x 190 x 83 mm, 2.5 kg, sockets, filter and isolator data",
)
page(
    "DJWORX", "https://djworx.com/mastersounds-radius-2-rotary/", "djworx, launch report with the maker's text and pictures, 2016"
)
page(
    "DTTPAGE",
    "https://djtechtools.com/2016/11/01/radius-2-new-boutique-2-channel-analog-dj-mixer/",
    "DJ TechTools, launch report, 1 November 2016",
)
page("SHOPB", "https://www.mastersounds.co.uk/products/radius-2-black-mk1-b-stock", "Maker shop, used MK1 unit")
page(
    "SHOPPL",
    "https://www.mastersounds.co.uk/products/mastersounds-mixer-fx-faceplates",
    "Maker shop, loose faceplates: aluminium, powder coated, printed",
)
page("V3PAGE", "https://djworx.com/mastersounds-radius-v3-mixers-better-and-cheaper/", "djworx, report on the third series, 2020")
page(
    "KNOBSCI",
    "https://www.rapidonline.com/sci-rn-99-series-control-knobs-for-6-35mm-in-shafts-screw-fixing-549225",
    "SCI RN-99 knob series: the same knob type in 19.5, 26.8 and 33 mm (phenolic, spun aluminium inlay, white line)",
)
page(
    "KNOB_F",
    "https://united-automation.com/product/rn-99f-pointer-knob-for-1-4-dia-spindle/",
    "RN-99F knob, 19.5 mm wide, 11.5 high: type of the small knob",
)
page(
    "KNOB_D",
    "https://pro.maplin.co.uk/products/rn-99d-aluminium-inlay-6-4mm-control-knob-26-8mm",
    "RN-99D knob, 26.8 mm wide, 15.8 high: type of the medium knob",
)
page(
    "KNOB_C",
    "https://pro.maplin.co.uk/products/rn-99c-aluminium-inlay-6-4mm-control-knob-33mm",
    "RN-99C knob, 33 mm wide, 16 high: type of the large knob",
)
page(
    "KNOBTE",
    "https://www.farnell.com/datasheets/3980373.pdf",
    "TE Alcoswitch PKES60 data sheet: phenolic, fluted, with skirt, white line, spun aluminium inlay",
)
page(
    "CUESHOP",
    "https://www.sparkfun.com/metal-pushbutton-momentary-16mm-red-1.html",
    "16 mm metal push button with ring light: type of the cue key",
)
page(
    "CUEPDF",
    "http://cdn.sparkfun.com/datasheets/Components/Switches/com-11966.pdf",
    "Data sheet of a 16 mm ring-lit metal push button",
)
page(
    "VUTYPE",
    "https://hackaday.io/project/17596-pga2311-diy-preamp/log/48533-vu-meter-dimensions",
    "TR-35 round VU meter: a similar type, slightly smaller",
)
page(
    "XLRD",
    "https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf",
    "Neutrik connector guide p.19: A series male XLR for circuit boards, collar 22 mm",
)
page(
    "HIDJAX",
    "https://images.static-thomann.de/pics/atg/atgdata/document/specs/211750_datasheet.pdf",
    "Switchcraft Hi-D Jax data sheet: 6.35 mm jack with threaded metal bush",
)
page(
    "ROCKER",
    "https://www.we-online.com/catalog/datasheet/471016264142.pdf",
    "Wurth rocker switch, 15 x 21 mm frame: type of the power switch",
)
page(
    "DCJ",
    "https://www.we-online.com/components/products/datasheet/694106106102.pdf",
    "Wurth DC socket data sheet: type of the power inlet",
)
page(
    "RCAJ",
    "https://www.sameskydevices.com/product/resource/rcj-04.pdf",
    "Same Sky RCJ-04 phono socket data sheet: type of the RCA sockets",
)
page(
    "GNDSCREW",
    "https://cdn.shopify.com/s/files/1/0585/4419/3741/files/DS_24790_0096__en.pdf",
    "Knurled thumb screw DIN 464: type of the earth post",
)
page(
    "ISO14581",
    "https://cdn.standards.iteh.ai/samples/56219/1ae60f07e2a24bb691e8e71ff0a064f4/ISO-14581-2013.pdf",
    "ISO 14581 countersunk screw with Torx socket, table 1",
)
page(
    "ISO14583",
    "https://cdn.standards.iteh.ai/samples/56457/0bac81ddea0f4a65ac3ef4f2233e35e0/ISO-14583-2011.pdf",
    "ISO 14583 pan head screw with Torx socket, table 1",
)
page(
    "TOGGLE",
    "https://raw.githubusercontent.com/nophead/NopSCADlib/master/vitamins/toggles.scad",
    "Sizes of miniature toggle switches (bush 6.1 mm, C&K 7000 type, 12.5 degrees)",
)

# ---- small helpers ---------------------------------------------------------------------------------------------------------
top = lambda v, how=None, tol=0.15: photo(v, "TOP", how, tol)
plate = lambda v, how=None, tol=0.25: photo(v, "PLBK+PLSI", how, tol)
rear = lambda v, how=None, tol=0.2: photo(v, "REAR", how, tol)
close = lambda v, how=None, tol=0.3: photo(v, "CLOSE", how, tol)
SISK = "SIGF2+SIGL2"
sis = lambda v, how=None, tol=0.2: photo(
    v, SISK, (how + "; " if how else "") + "measured on the sister two.valve, the outline lies on this mixer's own close-up", tol
)
own = lambda v, how=None, tol=0.25: photo(v, "CLOSE+TOP", how, tol)
xb = lambda v: 230.0 - v  # the rear is measured from behind: x counted from the viewer's left


def box(x0, y0, x1, y1, src="TOP", tag="photo", tol=0.15, name="word box"):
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
W = pub(230, "MANUAL", "printed as 230 x 190 x 83 mm")
D = pub(190, "MANUAL", "the launch picture gives 190.1 on the width of 230", 0.3)
PLATE = photo(2.0, "REAR+CLOSE", "edge of the faceplate; 1.9 on the rear picture, 2.0 on the close-up", 0.15)
CASE = rear(76.2, "case below the faceplate", 0.4)
FOOT = rear(3.5, "small feet of the launch unit, seen from behind", 0.6)
H = PLATE + CASE + FOOT
P.identity = dict(
    brand="MasterSounds",
    model="Radius 2 (first edition)",
    maker="designed with and built by Union Audio, Cornwall, England",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=tp(2016, "DTTPAGE", "launch report of 1 November 2016"),
    status="replaced; the MK2 has another layout",
    measured_version="black launch edition, November 2016",
    naming='Show as "in the style of a 2-channel rotary mixer"; never as the maker\'s product.',
    colours=["black", "silver"],
)
FEET = [(30.5, 24.5), (199.5, 24.5), (30.5, 160.0), (199.5, 160.0)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(1.8, "corner of the faceplate", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(83, "MANUAL", "with the feet of the later units"),
        weight_kg=pub(2.5, "MANUAL"),
        packed_mm="350 x 260 x 180, 3.2 kg",
    ),
    measured=dict(
        faceplate_mm=PLATE,
        case_mm=CASE,
        depth_mm=top(190.1, "four corners of the faceplate on the width of 230", 0.3),
        overall_height_with_fader_knobs_mm=H + own(17.0, "top of the channel fader knob", 0.3),
        rear_sockets_stand_out_mm=rear(6.6, "RCA shells", 0.4),
    ),
    feet=dict(
        count=4,
        diameter_mm=19.6,
        centres_mm=[list(f) for f in FEET],
        note="launch unit: the rear pair is seen from behind, the front pair on no picture. Later units have four 38 mm feet, see variants",
    ),
    engine=dict(
        body_color="#1c1b1f",
        face_color="#1c1b1f",
        top_color="#1a191e",
        legend_color="#e6e8ee",
        legend_dim_color="#e6e8ee",
        top_roughness=0.6,
        top_metalness=0.0,
        body_roughness=0.5,
        top_plate_mm=2.0,
        top_plate_color="#1a191e",
    ),
)
P.materials = [
    dict(
        part="faceplate",
        material="aluminium, 2 mm",
        finish="black powder coat with a fine grain, white print",
        color="#1a191e",
        src="SHOPPL+TOP",
    ),
    dict(
        part="case",
        material="sheet metal, about 1.2 mm, folded; steel or aluminium is not stated",
        finish="satin black coat, smoother than the plate",
        color="#1c1b1f",
        src="CLOSE+REAR",
    ),
    dict(
        part="knobs",
        material="phenolic plastic, high gloss black, spun aluminium inlay",
        finish="gloss",
        color="#0e0e10",
        src="KNOBSCI+CLOSE",
    ),
]
P.specs = dict(
    power="external supply; the launch panel prints DC 15V 18W MAX, later units DC 15-18V 18W MAX",
    weight_kg=pub(2.5, "MANUAL"),
    packed="350 x 260 x 180 mm, 3.2 kg",
    high_pass="10 Hz to 1.5 kHz, 12 dB per octave",
    isolator="350 Hz and 3.5 kHz, off to +12 dB",
    headphones="800 mW into 32 ohm",
)
P.io = [
    dict(panel="rear", what="MASTER OUT, XLR male", count=2),
    dict(panel="rear", what="AUX RETURN, 6.35 mm", count=2),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm", count=2),
    dict(panel="rear", what="AUX OUT, 6.35 mm", count=2),
    dict(panel="rear", what="PHONO and LINE in for two channels, RCA", count=8),
    dict(panel="rear", what="RECORD OUT, RCA", count=2),
    dict(panel="rear", what="15 V DC inlet", count=1),
    dict(panel="rear", what="earth post", count=1),
    dict(panel="front", what="phones, 6.35 mm", count=1),
]

# ---- case pieces -----------------------------------------------------------------------------------------------------------
Wf, Df, Hf, Zf = float(W), float(D), float(H), float(FOOT)
ZT = Hf - float(PLATE)
T, YE, ZW = 1.2, 187.9, round(ZT - 0.3, 2)  # sheet; front end of the side walls; top of the walls (0.3 mm below the faceplate)
SLOT_X = (10.95, 219.05)  # relief slots in the front wall
NOTCH_Y = 93.6  # small notch in the side wall
SLOTS = [15.3, 21.4, 27.5]  # vent slots, below the top of the faceplate
SY0, SY1, SW = 45.5, 112.0, 1.9
VX = [98.2 + 4.99 * i for i in range(9)]
VENTS_LOW = [(round(x, 2), round((82.1 if i % 2 == 0 else 84.6) + 4.98 * k, 2)) for i, x in enumerate(VX) for k in range(8)]
LOW_SCREWS = [(45.0, 6.3), (185.0, 6.3), (118.4, 27.2)]
u_outside = [[0.0, ZW]] + arc_pts(2.4, Zf + 2.4, 2.4, 180, 270) + arc_pts(Wf - 2.4, Zf + 2.4, 2.4, -90, 0) + [[Wf, ZW]]
u_inside = [[Wf - T, ZW]] + arc_pts(Wf - 2.4, Zf + 2.4, 1.2, 0, -90) + arc_pts(2.4, Zf + 2.4, 1.2, 270, 180) + [[T, ZW]]
zs = round(Hf - 5.8, 2)  # foot of the relief slots
front_sheet = [
    [0.0, Zf + 2.7],
    [2.35, Zf + 2.7],
    [2.35, Zf + 2.4],
    [Wf - 2.35, Zf + 2.4],
    [Wf - 2.35, Zf + 2.7],
    [Wf, Zf + 2.7],
] + arc_pts(Wf - 1.4, ZW - 1.4, 1.4, 0, 90)
front_sheet += [
    [219.6, ZW],
    [219.6, zs],
    [218.5, zs],
    [218.5, ZW - 2.4],
    [11.5, ZW - 2.4],
    [11.5, zs],
    [10.4, zs],
    [10.4, ZW],
] + arc_pts(1.4, ZW - 1.4, 1.4, 90, 180)
P.part(
    "case",
    "Case tray: base, front wall and folds",
    "chassis",
    dict(w=W, d=D, h=CASE),
    dims=dict(
        sheet=est(T, "usual for this case family; the edge is not seen on the launch pictures", 0.4),
        lower_edge_outer_r=rear(2.4, "fold between base and walls", 0.4),
        lower_edge_inner_r=est(1.2, "outer radius less the sheet", 0.5),
        upper_fold_r=close(2.4, "bright line along the upper edge of front and left wall", 0.8),
        upper_fold_depth=est(11.5, "the faceplate screws stand 6 mm from the edge, in the middle of the folded strip", 2),
        gap_under_faceplate=close(0.3, "dark line between faceplate and case", 0.2),
        front_sheet_from_y=est(188.8, "front face less the sheet", 0.5),
        front_corner_joint_w=close(1.0, "open dark joint between the end of the left wall and the front wall", 0.5),
        front_lower_corner_cut_w=photo(2.35, "SIS4V", "sister unit; not seen on the launch pictures", 1.0),
        relief_slot_w=close(1.1, "small slot beside the fold, x 10.4 to 11.5", 0.2),
        relief_slot_h=close(3.8, "from the faceplate down, 5.8 mm below the top face", 0.3),
        front_slot_x_left=close(SLOT_X[0], "slot centre", 0.3),
        front_slot_x_right=est(SLOT_X[1], "mirror image of the left one; the sister Radius 4V shows it on the right too", 1.0),
        inside_w=est(227.6, "230 less two sheets", 0.8),
        inside_d=est(187.4, "from the rear panel to the front wall", 1),
        inside_h=est(74.7, "from the base to the folds", 0.8),
        rear_opening_w=rear(225.6, "opening for the rear panel, x 2.2 to 227.8", 0.4),
        front_socket_hole_dia=est(9.6, "hole for a 9.5 mm threaded bush", 0.4),
        base_vent_hole_dia=photo(2.7, "UNDER", "round holes; 2.2 is the black core, the lit rim adds to it", 0.4),
        base_vent_holes=photo(72, "UNDER", "nine columns of eight, every second column shifted by half a pitch", 0),
        base_vent_pitch=photo(4.98, "UNDER", "along y; the columns stand 4.99 apart", 0.05),
        base_vent_field="x 98.2 to 138.1, y 82.1 to 119.5 (seen from above), +-1",
        base_screw_places="(45, 6.3), (185, 6.3), (118.4, 27.2), +-1",
    ),
    profile=dict(
        kind="solids",
        what="x from the left edge, z from the desk",
        seen_from_front=front_sheet,
        seen_from_behind=u_outside + u_inside,
        c="photo",
        src="CLOSE+REAR+UNDER",
        tol=0.5,
    ),
    look=dict(type="chassis"),
    material="painted sheet metal (steel or aluminium is not stated)",
    colour="#1c1b1f",
    finish="satin black coat, smoother than the faceplate; the later units have a grain like the plate",
    detail=[
        "One folded sheet: base, front wall and both side walls. The side walls are a piece of their own (case_side) because of their slots.",
        "The faceplate lies on top and covers the case to its outer edge; a thin dark gap runs round under it.",
        "The upper edges are folded inward, so a soft highlight runs along under the faceplate.",
        "Two small upright slots end the upper fold of the front wall, 11 mm from both corners.",
        "The front wall is plain: only the phones socket, no printing.",
        "Underside as photographed on a unit of 2023: a staggered field of 72 round vent holes a little in front of the middle and three countersunk Torx screws, two at the rear edge and one behind the middle.",
        "The rear is open; the rear panel closes it.",
    ],
    refs=[
        ("CLOSE", "front wall, gap, slot, front corner"),
        ("REAR", "outline from behind"),
        ("UNDER", "base from below, unit of 2023"),
        ("SIS4V", "front wall of the sister, whole"),
        ("USEDREAR", "folds and edges of a later unit from behind"),
    ],
    build=[
        "Base 1.2 mm with lower folds r 2.4 outside, 1.2 inside.",
        "Cut the 72 holes of the base and three countersunk screw holes.",
        "Front wall from its outline with the lower and upper fold.",
        "Two case_side pieces, the right one mirrored.",
        "Keep the dark gap under the faceplate and the slots: they make it look real.",
    ],
    unknown=[
        "underside of a launch unit: the only photo from below shows a unit of 2023",
        "metal and true sheet thickness",
        "inside",
    ],
)
zc = round((Zf + 2.4 + ZW) / 2, 2)
P.part(
    "case_side",
    "Case side wall with three vent slots (left; the right one is its mirror image)",
    "panel",
    dict(
        w=close(YE, "from the rear edge to the open joint at the front", 0.8),
        d=close(ZW - Zf - 2.4, "from the lower fold to the gap under the faceplate", 0.5),
        hgt=close(ZW - Zf - 2.4, "from the lower fold to the gap under the faceplate", 0.5),
        h=est(T, "sheet", 0.4),
    ),
    dims=dict(
        vent_slots=close(3, "counted; nothing more down to 48 mm below the top face", 0),
        vent_slot_w=close(SW, "height of one slot, round ends", 0.3),
        vent_slot_pitch=close(6.1, "slot to slot", 0.15),
        vent_slot_front_end_y=close(SY1, "111.7 to 112.0 measured", 0.4),
        vent_slot_first_below_top=close(SLOTS[0], "centre of the upper slot below the top face", 0.3),
        vent_slot_length=photo(
            66.5,
            "SIS4V",
            "whole slots are seen only on the sister Radius 4V; on this unit at least 49 mm show, the rest is outside the picture",
            4,
        ),
        relief_notch_y=close(NOTCH_Y, "small notch just under the faceplate", 0.5),
        relief_notch_w=close(0.9, "", 0.4),
        relief_notch_h=close(1.0, "visible below the faceplate", 0.5),
        upper_fold_depth=est(10.5, "reaches past the faceplate screws at x 6", 2),
    ),
    look=dict(type="panel"),
    material="painted sheet metal, one sheet with the base",
    colour="#1c1b1f",
    finish="satin black coat",
    detail=[
        "Three long vent slots with round ends lie under each other, 15.3, 21.4 and 27.5 mm below the top face, from y 45.5 to 112.",
        "The left wall was laid flat from the solved close-up. The right wall is on no picture of this mixer; the sister Radius 4V has the same three slots there.",
        "No screws were seen in the part of the wall that shows (y 65 to 190).",
    ],
    refs=[("CLOSE", "left wall, laid flat"), ("SIS4V", "right wall of the sister with whole slots")],
    build=[
        "Flat sheet with three slots, r 0.95 at the ends, dark inside behind them.",
        "Upper fold along the whole edge with the small notch.",
        "Mirror it for the right side.",
    ],
    unknown=["rear end of the slots on this unit", "screws near the rear edge", "right wall"],
)
P.part(
    "top_cover",
    "Faceplate (top cover)",
    "plate",
    dict(w=W, d=D, h=PLATE),
    dims=dict(
        corner_r=top(1.8, "corners of the faceplate", 0.4),
        edge_round=close(0.4, "upper edge all round", 0.2),
        plate_screw_hole_dia=photo(6.1, "PLBK+PLSI", "countersunk holes at the surface", 0.2),
        pot_hole_dia=plate(7.75, "small and medium knobs, hidden under the knob"),
        pot_locating_hole_dia=plate(3.4, "8 mm behind each pot hole, hidden under the knob"),
        fader_pot_hole_dia=plate(8.5, "channel faders; their locating hole is 10 mm behind"),
    ),
    look=dict(type="plate"),
    material="aluminium",
    colour="#1a191e",
    finish="matt black powder coat with a fine grain, white print",
    detail=[
        "Flat plate, no folds, held by eight black countersunk Torx screws that sit flush.",
        "Hole pattern checked on the two bare plates of the maker's shop: the holes lie within 0.3 mm of the centres read on the launch pictures.",
        "Every opening is given with its control in assembly.json.",
    ],
    refs=[
        ("TOP", "outline, finish, print, screws"),
        ("PLBK", "the bare black plate"),
        ("PLSI", "the bare silver plate"),
        ("TOPS", "the silver launch plate"),
        ("CLOSE", "edge and thickness"),
        ("SHOPPL", "says aluminium"),
    ],
    build=[
        "Flat 2 mm plate with 1.8 mm corner radius, upper edge rounded 0.4 mm.",
        "Cut every opening from assembly.json.",
        "Fine-grain bump on the top, white print from the printing list.",
    ],
    unknown=["alloy"],
)
P.part(
    "rear_panel",
    "Rear panel (shallow tray)",
    "panel",
    dict(
        w=rear(225.6, "x 2.2 to 227.8", 0.4),
        d=rear(73.6, "height on the wall", 0.4),
        hgt=rear(73.6, "height on the wall", 0.4),
        h=est(T, "same sheet as the case", 0.4),
    ),
    dims=dict(
        corner_cut_w=rear(2.0, "all four corners are notched", 0.4),
        corner_cut_h=rear(3.0, "all four corners are notched", 0.6),
        edge_bend_r=photo(1.75, "SIGREAR+USEDREAR", "all four edges are folded into the case", 0.5),
        fold_depth=est(11.0, "the screws of the faceplate and of the base stand 6 mm from the rear edge and hold these folds", 2),
        sunk=est(0.2, "face behind the rear edge of the faceplate", 0.4),
    ),
    look=dict(type="panel"),
    material="painted sheet metal",
    colour="#1f1e23",
    finish="black coat with a fine grain, white print",
    detail=[
        "Lies flush with the rear edge of the faceplate; a fine dark joint runs round it, the four corners are cut out.",
        "Held by three Torx pan screws of its own (panel_screw); the XLR sockets add four more of the same look.",
        "The DC inlet has no frame of its own: a plain round hole in the panel with a printed white frame round it.",
    ],
    refs=[
        ("REAR", "outline, holes and print"),
        ("USEDREAR", "later unit from behind and above: folded edges and corner cuts"),
        ("SIGREAR", "the same construction on the sister, close"),
    ],
    build=[
        "Flat sheet with cut corners, all four edges folded into the case.",
        "Cut the holes: RCA 10.2, jacks 10.6, XLR 22.2, DC 6.4, power switch as its frame.",
        "Print the white words.",
    ],
    unknown=["how deep the folded edges go"],
)
P.part(
    "foot",
    "Small round foot of the launch unit",
    "foot",
    dict(dia=rear(19.6, "outline of both rear feet against the white ground, corrected for their depth", 0.4), h=FOOT),
    dims=dict(edge_r=est(0.8, "rounded lower edge", 0.5)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [8.4, 0], [9.2, 0.35], [9.6, 1.0], [9.8, 3.5], [0, 3.5]],
        base="the desk",
        c="photo",
        src="REAR",
        tol=0.6,
    ),
    look=dict(type="foot"),
    material="black rubber or plastic",
    colour="#101012",
    finish="matt",
    detail=["Low and narrow. Later units have other feet: 38 mm wide with a recess and a glossy screw (variants)."],
    refs=[("REAR", "both rear feet from behind"), ("REARS", "the same picture, smaller")],
    build=["Revolve the profile."],
    unknown=["underside of the foot and how it is fixed", "front pair"],
)
P.part(
    "plate_screw",
    "Countersunk Torx screw, black (faceplate and base)",
    "screw",
    dict(dia=top(5.25, "head", 0.2), h=pub(1.65, "ISO14581", "M3")),
    dims=dict(
        thread=pub(3.0, "ISO14581", "M3"),
        torx_point_to_point=pub(2.8, "ISO14581", "T10"),
        torx_depth=pub(0.83, "ISO14581", "largest"),
        opening_dia=top(5.9, "ring round the head", 0.25),
    ),
    profile=dict(
        kind="revolve",
        rz=[[1.5, 0], [2.6, 1.45], [2.62, 1.65], [1.4, 1.65], [1.25, 0.85]],
        base="lowest point of the head; the top of the head is level with the faceplate",
        c="pub",
        src="ISO14581",
        tol=0.2,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#131316",
    finish="black, satin",
    detail=[
        "Eight hold the faceplate, three sit in the base.",
        "The heads sit flush; a thin ring shows round them.",
        "The silver launch unit has bright cross-head screws instead.",
    ],
    standard="screw_countersunk_torx_iso14581",
    refs=[
        ("TOP", "all eight from above"),
        ("CLOSE", "the two at the front left, close"),
        ("UNDER", "three in the base"),
        ("ISO14581", "sizes of the head"),
    ],
    build=["Revolve the head, cut a six-lobe T10 socket 0.8 mm deep."],
)
P.part(
    "panel_screw",
    "Rear panel screw, pan head Torx",
    "screw",
    dict(dia=rear(5.0, "head; 4.9 to 5.2 measured", 0.25), h=est(1.95, "usual for a head of this size", 0.4)),
    dims=dict(
        thread=pub(3.0, "ISO14583", "M3"),
        torx_point_to_point=pub(2.8, "ISO14583", "T10"),
        torx_depth=pub(1.27, "ISO14583", "largest"),
    ),
    profile=dict(
        kind="revolve",
        rz=[[2.5, 0], [2.5, 1.1], [2.25, 1.5], [1.8, 1.77], [1.4, 1.9], [1.4, 1.95], [1.35, 0.9]],
        base="the rear panel",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1a1a1e",
    finish="black, glossy: a bright rim shows round the dome",
    detail=["Seven on the rear: two at each XLR socket, three between the phono sockets. All have a Torx star."],
    standard="screw_pan_torx_iso14583",
    refs=[("REAR", "all seven"), ("USEDREAR", "on a later unit"), ("ISO14583", "sizes of the head")],
    build=["Revolve the head, cut a six-lobe T10 socket."],
)


# ---- exact shapes: helpers ---------------------------------------------------------------------------------------------------
# On the walls: x = to the right as the viewer in front of that wall sees it, y = down, z = out of the wall.
def shape(id, *solids, **more):
    q = P.parts[id]
    q["profile"] = dict(q["profile"] or dict(kind="solids", c="photo", src="TOP", tol=0.3), solids=list(solids), **more)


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
]  # T10
ring_of = lambda r0, r1, z0, z1: [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]


def sunk(pts, by):
    """the same outline, moved inward by that much (used for the inlaid lines)"""
    out = []
    for i, p in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        u = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
        out.append([round(p[0] - by * (b[1] - a[1]) / u, 3), round(p[1] + by * (b[0] - a[0]) / u, 3)])
    return out


# ---- knobs ------------------------------------------------------------------------------------------------------------------
KNOB_MAT, KNOB_FIN = (
    "phenolic plastic, one piece, with a glued aluminium disc",
    "high gloss black, sharp edges on the scoops; white line inlaid",
)
KNOB_NOTE = "Type: skirted knob with scooped grip as sold in the SCI RN-99 and TE Alcoswitch PKES60 / 90 / 120 series; the maker of the knobs on this mixer is not printed anywhere."


def knob(
    id,
    name,
    skirt,
    body_rz,
    dia,
    h,
    cap_dia,
    body,
    axis_top,
    axis_base,
    base_z,
    top_z,
    cutter,
    junction,
    pointer,
    under,
    opening,
    count_txt,
    shop,
    pub_dia,
    pub_h,
    src,
    m,
):
    """skirt: outline of the skirt up to the foot of the grip, then its dome inward (it closes the scoops); body_rz: outline of the grip through two crests"""
    cap_h = 0.5
    phi = math.degrees(math.acos((body**2 + axis_top**2 - cutter**2) / (2 * body * axis_top)))
    foot = max(i for i, p in enumerate(skirt) if p[0] >= body - 0.1)
    top_r = 10.1 if id == "knob_medium" else 0  # the line of the medium knob stops short of the disc
    line_ = (
        [p for p in skirt[1 : foot + 1]]
        + [p for p in body_rz if p[1] > skirt[foot][1] + 0.3 and p[0] >= top_r]
        + ([[10.1, 16.42]] if top_r else [])
    )
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=m(dia, "skirt, widest point"),
            h=own(h, "top of the knob above the faceplate: the disc laid over the solved close-up", 0.3),
        ),
        look=dict(type="knob", style="cap", cap_color="#dcdbe0", body_color="#0e0e10", ribs=7),
        dims=dict(
            opening_dia=opening,
            underside_above_faceplate=m(under, "the knob floats: gap under the skirt", 0.3),
            body_dia_at_grip=m(2 * body, "across two crests, half way up"),
            cap_dia=own(cap_dia, "aluminium disc", 0.15),
            foot_of_grip_z=m(junction, "the grip meets the sloped skirt here", 0.3),
            scoop_count=close(7, "counted; the openings follow each other every 51.4 degrees", 0),
            scoop_cutter_r=sis(cutter, "each scoop is a piece of a cylinder with this radius"),
            scoop_axis_from_centre_top=sis(axis_top, f"centre of that cylinder {top_z:g} mm above the faceplate"),
            scoop_axis_from_centre_base=sis(axis_base, f"centre of that cylinder {base_z:g} mm above the faceplate"),
            scoop_floor_r_top=sis(round(axis_top - cutter, 2), "smallest radius in the middle of a scoop, top"),
            scoop_opening_deg=own(round(2 * phi, 1), "width of one scoop at the crest radius", 2.0),
            pointer_w=own(pointer, "white line", 0.15),
            pointer_total=(
                "starts 10.1 mm from the centre, 2.1 mm outside the aluminium disc, then over the crest, down the body and across the skirt to its lower edge"
                if id == "knob_medium"
                else "runs from the aluminium disc over the crest, down the body and across the skirt to its lower edge"
            ),
            shaft_dia=tp(6.0, "KNOBSCI", "6.1 or 6.4 mm bore for a 6 mm shaft", 0.4),
        ),
        profile=dict(
            kind="revolve",
            what="outline through two crests (the widest shape); cut the scoops out of it",
            rz=skirt[: foot + 1]
            + [p for p in body_rz if p[1] > skirt[foot][1] + 0.3]
            + [[cap_dia / 2, h - cap_h], [0, h - cap_h]],
            base="top face of the faceplate; the skirt starts above it",
            c="photo",
            src=src,
            tol=0.25,
        ),
        material=KNOB_MAT,
        colour="#0e0e10",
        finish=KNOB_FIN,
        detail=[
            f"Seven concave scoops, {360 / 7:.2f} degrees apart, leave seven crests; the white line runs down the middle of one crest.",
            "The scoops end in a crisp arch on the sloped skirt; the skirt itself is round.",
            "The rim round the aluminium disc is slightly domed; the disc lies level with it (piece " + id + "_disc).",
            "No knob stands perfectly straight: a random lean of 0.5 to 1 degree looks right.",
            KNOB_NOTE,
            f"Published for that type: {pub_dia} mm across, {pub_h} mm high; here it measures {dia:g} across and {h - under:.1f} from skirt to top.",
            count_txt,
        ],
        motion=dict(
            kind="rotate", axis="z", range_deg=top(290, "from the infinity sign to the end mark of the printed scale", 8)
        ),
        mount="set screw on a 6 mm shaft",
        refs=[
            ("CLOSE", "side of the knob on this mixer, outline checked on it"),
            ("TOP", "from above"),
            ("USEDREAR", "from behind, later unit"),
            (shop, "the knob type, shop page"),
            ("KNOBPIC_" + shop[-1], "the knob type on its own, close"),
            ("KNOBTE", "data sheet of the same type"),
        ]
        + ([("SIGL2", "the same knob on the sister, side and scoops close")] if id != "knob_large" else []),
        build=[
            "Turn the grip, cut seven scoops with a cylinder of scoop_cutter_r whose axis leans from scoop_axis_from_centre_base to scoop_axis_from_centre_top.",
            "Add the skirt with its dome: it closes the scoops from below and gives the arches.",
            "Sink the 0.5 mm seat for the aluminium disc.",
            "Inlay the white line along the middle of one crest.",
            "Round the scoop edges 0.2 mm for the gloss highlight.",
        ],
        unknown=["set screw place", "knob maker"],
    )
    P.part(
        id + "_disc",
        "Aluminium disc of the " + name.lower(),
        "other",
        dict(dia=own(cap_dia, "bright disc", 0.15), h=est(cap_h, "thin sheet let into the knob", 0.2)),
        dims=dict(edge_line_w=est(0.15, "dark joint round the disc", 0.1)),
        look=dict(type="disc"),
        material="aluminium",
        colour="#dcdbe0",
        finish="spun: fine circles, bright fans that turn with the light",
        detail=[
            "Flat, level with the black rim round it.",
            "The fans come from the circular grain: use an anisotropic finish round the centre.",
        ],
        refs=[("CLOSE", "disc close"), ("TOP", "all discs from above"), ("KNOBPIC_" + shop[-1], "the knob type on its own")],
        build=["Flat disc, radial anisotropic metal."],
    )
    lean = (axis_top - axis_base) / (top_z - base_z)
    z0 = round(junction - 0.8, 2)
    at_z0 = axis_base + (z0 - base_z) * lean
    scoops = []
    for i in range(7):
        u, v = polar(1.0, 360 / 7 * (i + 0.5))
        scoops.append(
            dict(
                cyl=[2 * cutter, round(h + 3 - z0, 2)],
                at=[round(at_z0 * u, 3), round(at_z0 * v, 3), z0],
                axis=[round(lean * u, 4), round(lean * v, 4), 1.0],
                cut=True,
            )
        )
    shape(
        id,
        dict(rz=[[0, body_rz[0][1]]] + body_rz + [[cap_dia / 2, h - cap_h], [0, h - cap_h]]),
        *scoops,
        dict(rz=[[0, skirt[0][1]]] + skirt),
        dict(pts=sunk(line_, -0.02) + sunk(line_, 0.4)[::-1], d=pointer, turn=-90, colour="#e9e9ea"),
    )


PO = plate(7.75, "shaft hole in the plate, hidden under the knob")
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
        [8.35, 6.1],
        [7.4, 6.8],
        [6.8, 7.0],
        [0, 7.0],
    ],
    [
        [8.3, 5.4],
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
        [4.92, 14.93],
    ],
    19.8,
    14.93,
    9.84,
    8.1,
    11.47,
    11.6,
    5.85,
    14.24,
    4.42,
    6.1,
    1.08,
    2.5,
    PO,
    "Seven on the mixer: aux and trim on both channels, Master, Booth, Phones. On the soft far part of the close-up their discs read 14.7 to 14.9.",
    "KNOB_F",
    19.5,
    11.5,
    "CLOSE+" + SISK,
    sis,
)
knob(
    "knob_medium",
    "Medium knob (high pass, isolator)",
    [[12.95, 1.0], [13.15, 1.6], [13.17, 3.3], [13.05, 3.7], [12.6, 4.0], [11.9, 4.5], [11.0, 5.2], [10.4, 5.5], [0, 5.5]],
    [
        [11.88, 3.8],
        [11.86, 11.0],
        [11.88, 14.6],
        [11.88, 15.4],
        [11.65, 15.95],
        [11.1, 16.25],
        [10.12, 16.45],
        [9.0, 16.57],
        [7.9, 16.62],
    ],
    26.34,
    16.62,
    15.9,
    11.86,
    19.34,
    19.5,
    5.25,
    16.17,
    8.44,
    4.5,
    1.35,
    1.0,
    PO,
    "Five on the mixer: high pass on both channels, isolator High, Mid, Low.",
    "KNOB_D",
    26.8,
    15.8,
    "CLOSE",
    own,
)
knob(
    "knob_large",
    "Large knob (channel fader)",
    [[16.1, 1.0], [16.35, 1.3], [16.38, 2.1], [16.25, 2.45], [15.6, 2.95], [14.66, 3.8], [13.5, 4.7], [12.6, 5.2], [0, 5.2]],
    [
        [14.64, 3.0],
        [14.62, 6.0],
        [14.58, 10.0],
        [14.7, 14.9],
        [14.77, 15.7],
        [14.7, 16.1],
        [14.45, 16.4],
        [14.0, 16.6],
        [13.0, 16.87],
        [11.5, 17.0],
    ],
    32.76,
    17.0,
    23.0,
    14.6,
    20.54,
    20.7,
    5.4,
    17.96,
    7.11,
    3.8,
    1.35,
    1.0,
    plate(8.5, "shaft hole in the plate, hidden under the knob"),
    "Two on the mixer: the rotary channel faders. The left one read 17.2, the right one 16.8. The large knobs of the sister two.valve are 1.7 mm taller with a thicker skirt: do not take them.",
    "KNOB_C",
    33,
    16,
    "CLOSE",
    own,
)
P.part(
    "pot_nut",
    "Hex nut of the small potentiometers",
    "other",
    dict(dia=sis(13.9, "across the corners", 0.6), h=sis(2.0, "seen in the gap under the small knobs", 0.5)),
    dims=dict(across_flats=sis(12.0, "nut", 0.6)),
    look=dict(type="nut"),
    material="nickel plated steel or brass",
    colour="#8d8d8f",
    finish="satin nickel, in deep shadow",
    detail=["Shows as a bright hint under the floating skirt of the small knobs: seen on the owner's photo from behind."],
    refs=[
        ("USEDREAR", "bright nuts under the aux and trim knobs of a later unit"),
        ("SIGF2", "gap under the small knobs of the sister"),
    ],
    build=["Hexagon 12 mm across flats, 2 mm high, on the faceplate round the shaft hole."],
    unknown=["thread size"],
)
shape("pot_nut", dict(xy=hexagon(12.0), h=2.0), dict(rz=ring_of(3.0, 4.4, 0.0, 4.5)))
shape("foot", dict(rz=P.parts["foot"]["profile"]["rz"]))
shape(
    "plate_screw",
    dict(rz=[[0, 0], [1.5, 0], [2.6, 1.45], [2.62, 1.65], [0, 1.65]]),
    dict(xy=torx, h=2, at=[0, 0, 0.82], cut=True),
)
shape(
    "panel_screw",
    dict(rz=[[0, 0], [2.5, 0], [2.5, 1.1], [2.25, 1.5], [1.8, 1.77], [1.2, 1.92], [0, 1.95]]),
    dict(xy=torx, h=2, at=[0, 0, 0.9], cut=True),
)

# ---- keys -------------------------------------------------------------------------------------------------------------------
P.part(
    "key_pre",
    "Pre key (aux before or after the fader)",
    "button",
    dict(
        dia=top(4.8, "black cap; 4.7 on the sister", 0.2),
        h=photo(
            6.2,
            "TOP+SIGL2",
            "standing out (post fader): its shift against the hole gives 6 to 7.5 on this unit, 6.2 on the sister",
            1.0,
        ),
    ),
    dims=dict(opening_dia=plate(6.25, "hole in the faceplate"), dish_depth=est(0.3, "shading of the top", 0.15)),
    profile=dict(
        kind="revolve",
        rz=[[2.4, 0], [2.4, 5.95], [2.3, 6.15], [2.15, 6.2], [2.0, 6.15], [1.85, 5.92], [0, 5.88]],
        base="top face of the faceplate",
        c="photo",
        src="TOP+SIGL2",
        tol=0.6,
    ),
    look=dict(type="button", style="unlit", shape="round", cap_color="#36353b", hole_dia=6.25),
    material="black plastic",
    colour="#36353b",
    finish="satin black, not lit",
    detail=["Push-push switch: out = post fader, pressed = pre fader.", "Slightly dished top with a thin rim."],
    motion=dict(
        kind="press", axis="z", travel_mm=est(2.5, "latching switch; the pressed key is on no picture", 1.0), latching=True
    ),
    mount="cap of a push-push switch on the circuit board",
    refs=[
        ("TOP", "from above"),
        ("BSTOCK", "from above, later unit, its side shows"),
        ("SIGL2", "side of the same key on the sister"),
        ("PLBK", "hole"),
    ],
    build=["Revolve the profile."],
    unknown=["height when pressed"],
)
P.part(
    "key_split",
    "Split key",
    "button",
    dict(
        dia=photo(6.0, "TOP+BSTOCK", "white cap, 5.9 to 6.2", 0.25),
        h=photo(
            3.3,
            "TOP",
            "pressed and lit: the shift of the cap against its hole gives 2.4 +-1; 3.3 was measured on the sister",
            1.0,
        ),
    ),
    dims=dict(
        opening_dia=plate(6.7, "hole in the faceplate"),
        h_not_pressed=photo(5.0, "SIGTOP2", "sister unit", 0.6),
        edge_r=est(0.4, "rounded top edge", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.0, 0], [3.0, 2.9], [2.88, 3.18], [2.6, 3.3], [0, 3.3]],
        base="top face of the faceplate",
        c="photo",
        src="TOP+SIGTOP2",
        tol=0.8,
    ),
    look=dict(type="button", style="lit_full", shape="round", cap_color="#e6e4ee", light="#ff4a5c", hole_dia=6.7),
    material="opal white translucent plastic",
    colour="#e6e4ee",
    finish="glossy",
    light=dict(
        colour="#ff4a5c",
        where="the whole cap when split cue is on: on the launch pictures the middle is burnt out to white with a red rim",
        off="opal white #e6e4ee",
    ),
    detail=["Out = off, white (photo of a later unit). Pressed = split cue on, lit red.", "The launch pictures show it lit."],
    motion=dict(kind="press", axis="z", travel_mm=est(1.7, "difference of the two heights", 0.8), latching=True),
    refs=[
        ("TOP", "lit, from above"),
        ("BSTOCK", "white, not lit, later unit"),
        ("USEDVU", "later unit"),
        ("SIGTOP2", "the same key on the sister at an angle"),
    ],
    build=["Revolve the profile in opal plastic.", "Lit state: red glow through the whole cap; not lit: 1.7 mm higher."],
)
P.part(
    "cue_key",
    "Cue key: 16 mm metal push button with ring light",
    "button",
    dict(
        dia=top(17.9, "bezel, outer edge", 0.2), h=close(3.5, "top of the button in the middle; two keys read 3.3 and 3.7", 0.4)
    ),
    dims=dict(
        opening_dia=plate(16.7, "hole in the faceplate, hidden under the bezel"),
        bezel_edge_h=photo(0.35, "SIGTOP2+CLOSE", "thin straight edge", 0.2),
        bezel_cone_top_dia=top(13.9, "end of the cone", 0.4),
        bezel_flat_h=close(1.5, "flat ring", 0.3),
        ring_outer_dia=top(12.1, "ring light", 0.2),
        ring_inner_dia=top(9.8, "ring light; the glow widens it: 9.4 on the later unit", 0.4),
        button_dia=close(9.6, "middle button", 0.3),
        button_above_bezel=close(2.0, "middle button", 0.4),
        body_dia_below=tp(16.0, "CUESHOP", "thread through the faceplate"),
        body_length_below=tp(31.0, "CUEPDF", "from the bezel down, with terminals", 1.0),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [8.95, 0],
            [8.95, 0.35],
            [6.95, 1.5],
            [6.05, 1.5],
            [6.05, 1.2],
            [4.85, 1.2],
            [4.85, 1.5],
            [4.8, 3.35],
            [4.65, 3.5],
            [0, 3.5],
        ],
        base="top face of the faceplate",
        c="photo",
        src="CLOSE+TOP",
        tol=0.35,
    ),
    look=dict(
        type="button",
        style="halo metal_bezel",
        shape="round",
        cap_color="#222126",
        ring_light=dict(inner_dia=9.7, outer_dia=12.1, color="#ff2f45", lit=True),
        light="#ff2f45",
        hole_dia=16.7,
    ),
    material="black anodised or plated metal",
    colour="#222126",
    finish="bezel polished black metal with soft fan-like reflections, middle button satin black",
    light=None,
    detail=[
        "Stands on the faceplate: a cone rises from a thin edge to a flat ring, then the light ring (piece cue_ring), then the round middle button.",
        "The launch pictures show both rings lit red.",
        "The middle button stands 0.8 mm higher here than on the sister two.valve.",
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
        ("CLOSE", "both keys lit, at an angle"),
        ("TOP", "both lit, from above"),
        ("BSTOCK", "later unit, from above"),
        ("CUESHOP", "the button type on its own"),
        ("CUEPDF", "sizes of the type"),
        ("CUEDRW", "drawing with sizes of the type"),
    ],
    build=["Revolve the profile.", "Set the light ring into its groove."],
    unknown=["maker of the button"],
)
P.part(
    "cue_ring",
    "Light ring of the cue key",
    "light",
    dict(dia=top(12.1, "outer edge", 0.2), h=est(0.5, "only its top shows", 0.2)),
    dims=dict(
        inner_dia=top(9.7, "inner edge", 0.4), top_above_faceplate=close(1.45, "just below the flat ring of the bezel", 0.3)
    ),
    profile=dict(
        kind="revolve",
        rz=[[4.85, 0], [6.05, 0], [6.05, 0.5], [4.85, 0.5]],
        base="groove of the cue key",
        c="photo",
        src="TOP+CLOSE",
        tol=0.2,
    ),
    look=dict(type="light"),
    material="milky translucent plastic",
    colour="#656366",
    finish="satin",
    light=dict(
        colour="#ff2f45",
        where="the whole ring; core pink white #ffb3c4, edge deep red #c80f24",
        off="milky grey #656366 (sister)",
    ),
    refs=[("CLOSE", "lit ring close"), ("TOP", "lit, from above"), ("USEDTOP", "later unit, not lit")],
    build=["Flat ring, 1.2 mm wide, emissive red."],
)
shape("key_pre", dict(rz=[[0, -3], [2.4, -3]] + P.parts["key_pre"]["profile"]["rz"][1:]))
shape("key_split", dict(rz=[[0, -1], [3.0, -1]] + P.parts["key_split"]["profile"]["rz"][1:], colour="#ffc6d2", glow=0.8))
shape(
    "cue_key",
    dict(rz=[[6.05, 0], [8.95, 0], [8.95, 0.35], [6.95, 1.5], [6.05, 1.5], [6.05, 0]], colour="#2a292e", metal=True),
    dict(rz=[[0, 0], [4.85, 0], [4.85, 1.5], [4.8, 3.35], [4.65, 3.5], [0, 3.5]], colour="#242328"),
)
shape("cue_ring", dict(rz=ring_of(4.85, 6.05, 0.0, 0.5), colour="#ff3a50", glow=1.0))

# ---- toggle ----------------------------------------------------------------------------------------------------------------
LEAN = 12.5
P.part(
    "toggle",
    "Input toggle LINE / RIAA",
    "switch",
    dict(w=top(6.25, "round threaded bush", 0.2), d=top(6.25, "round threaded bush", 0.2), h=close(9.6, "tip of the lever", 0.5)),
    dims=dict(
        opening_dia=plate(6.7, "hole in the faceplate"),
        bush_dia=top(6.25, "end face", 0.2),
        bush_h=close(1.6, "the bush stands above the plate on the launch unit; level with it on the later unit", 0.4),
        bush_bore_dia=top(3.6, "dark hole round the lever", 0.3),
        key_notch_w=photo(0.9, "BSTOCK", "notch at the rear side of the bush", 0.25),
        lever_dia=close(2.7, "round lever", 0.3),
        ball_centre_z=close(8.3, "round tip", 0.5),
        tip_behind_bush=top(
            1.45, "middle of the tip behind the middle of the bush, LINE position, corrected for its height", 0.3
        ),
        throw_deg=tp(LEAN, "TOGGLE", "to each side; the lever measured here leans 11 to 13", 1.5),
    ),
    profile=dict(
        kind="revolve",
        what="lever upright; tilt it",
        rz=[
            [3.12, 0],
            [3.12, 1.5],
            [3.0, 1.6],
            [1.8, 1.6],
            [1.35, 1.6],
            [1.35, 8.3],
            [1.2, 8.9],
            [0.9, 9.35],
            [0.5, 9.6],
            [0, 9.65],
        ],
        base="top face of the faceplate",
        c="photo",
        src="CLOSE+TOP",
        tol=0.45,
    ),
    look=dict(type="switch", style="toggle metal", positions=["LINE", "RIAA"], position=0),
    material="nickel plated brass bush, steel lever",
    colour="#b8b5b0",
    finish="bright nickel",
    detail=[
        "Two positions: lever toward the rear = LINE, toward the player = RIAA (print of the launch unit; later units have RIAA on top).",
        "The launch pictures show both levers toward the rear.",
        "No nut on top: only the threaded bush shows.",
    ],
    motion=dict(kind="tilt", axis="x", positions_deg=[-LEAN, LEAN]),
    standard="toggle_mini_6mm",
    refs=[
        ("CLOSE", "both levers from the front left"),
        ("TOP", "from above"),
        ("BSTOCK", "later unit, other position, notch at the rear"),
        ("PLBK", "hole"),
        ("TOGGLE", "sizes of the type"),
    ],
    build=[
        "Bush: tube 6.25 / 3.6 mm, 1.6 mm above the plate, notch at the rear.",
        "Lever: 2.7 mm rod with a round tip, turned about a point 1 mm above the plate.",
    ],
    unknown=["maker of the switch"],
)
ta = math.radians(LEAN)
shape(
    "toggle",
    dict(rz=[[1.8, -2.0], [3.12, -2.0], [3.12, 1.45], [2.97, 1.6], [1.8, 1.6], [1.8, -2.0]]),
    dict(box=[0.9, 0.7, 5], at=[0, -2.95, -2.0], cut=True),
    dict(cyl=[3.6, 0.3], at=[0, 0, -2.0], colour="#0a0a0b"),
    dict(
        rz=[[0, 0], [1.35, 0], [1.35, 7.4], [1.2, 8.0], [0.92, 8.42], [0.5, 8.7], [0, 8.78]],
        at=[0, 0, 1.0],
        axis=[0, round(-math.sin(ta), 4), round(math.cos(ta), 4)],
    ),
)

# ---- meters ----------------------------------------------------------------------------------------------------------------
# The dial lies 7.8 mm below the faceplate: laid under the solved close-up it fits there at 7.5 to 8, and only at that depth both dials stand in the middle
# of their windows on the straight picture, which sees them from a point 830 mm above (103.8, 96.1). Every reading on the dial is moved to its true place.
VC, VR, SEEN_FROM, D_DIAL, D_NEEDLE, D_MASK = (149.97, 30.55), (199.1, 30.55), (103.8, 96.1, 830.0), 7.8, 6.2, 3.8


def seen(px, py, d=D_DIAL):
    """a pixel of the enlarged picture of the left meter (24 px per mm, window centre at 480, 480) to mm from the window centre, at that depth"""
    v = (VC[0] + (px - 480) / 24, VC[1] + (py - 480) / 24)
    return [round(SEEN_FROM[i] + (v[i] - SEEN_FROM[i]) * (1 + d / SEEN_FROM[2]) - VC[i], 2) for i in (0, 1)]


BK, RD = "#24231f", "#d23a2e"
DIAL = dict(
    origin="centre of the window, x right, y toward the player, mm; read on the black launch unit, left meter, and corrected for the depth of the dial",
    card=dict(top_edge="reaches past the window", mask_edge_y=seen(480, 545, D_MASK)[1], color="#e4deba", color_dim="#8f8a68"),
    scale_arc=dict(
        points=[seen(*p) for p in ((238, 376), (282, 356), (330, 338), (400, 328), (470, 325), (511, 327), (550, 332))],
        line_mm=0.32,
        color=BK,
    ),
    red_band=dict(points=[seen(*p) for p in ((568, 332), (610, 340), (660, 354), (715, 380))], line_mm=0.75, color=RD),
    ticks=[
        dict(at=n, outer=seen(*a), inner=seen(*b), color=RD if red else BK, line_mm=w)
        for n, a, b, w, red in [
            ("stop", (203, 326), (238, 378), 0.45, 0),
            ("20", (232, 326), (249, 364), 0.35, 0),
            ("10", (305, 302), (320, 340), 0.35, 0),
            ("7", (365, 289), (374, 328), 0.35, 0),
            (None, (395, 287), (400, 326), 0.18, 0),
            ("5", (424, 283), (427, 325), 0.35, 0),
            (None, (453, 283), (456, 325), 0.18, 0),
            ("3", (484, 282), (481, 325), 0.35, 0),
            (None, (511, 284), (507, 325), 0.35, 0),
            (None, (541, 286), (534, 328), 0.35, 0),
            ("0", (584, 291), (574, 330), 0.35, 1),
            (None, (607, 297), (600, 330), 0.35, 1),
            (None, (635, 304), (627, 338), 0.35, 1),
            (None, (668, 313), (658, 350), 0.35, 1),
            (None, (690, 323), (683, 360), 0.18, 1),
            (None, (715, 333), (703, 370), 0.18, 1),
            ("3", (741, 343), (718, 382), 0.4, 1),
        ]
    ],
    numbers=[
        dict(text=t, centre=seen(x, y), height_mm=h, w=round(w / 24, 2), color=RD if red else BK)
        for t, x, y, w, h, red in [
            ("-", 164, 336, 30, 0.35, 0),
            ("20", 205, 282, 88, 1.35, 0),
            ("10", 296, 259, 70, 1.35, 0),
            ("7", 362, 251, 36, 1.35, 0),
            ("5", 421, 243, 38, 1.35, 0),
            ("3", 487, 243, 38, 1.35, 0),
            ("0", 594, 249, 40, 1.35, 1),
            ("3", 686, 273, 38, 1.35, 1),
            ("+", 775, 342, 28, 1.2, 1),
        ]
    ],
    lettering="wide sans serif figures without a slash in the zero; they stand upright, not along the arc",
    dots=dict(
        points=[
            seen(*p)
            for p in (
                (241, 397),
                (266, 384),
                (299, 372),
                (333, 363),
                (375, 355),
                (412, 350),
                (446, 347),
                (480, 347),
                (508, 349),
                (532, 351),
                (564, 357),
            )
        ],
        dot_mm=0.36,
        color=BK,
        what="marks of the percent scale, 0 to 100 in tens",
    ),
    percent=[
        dict(text=t, centre=seen(x, y), height_mm=0.72, w=round(w / 24, 2))
        for t, x, y, w in [
            ("0", 257, 413, 22),
            ("20", 313, 393, 48),
            ("40", 382, 377, 48),
            ("60", 447, 369, 48),
            ("80", 509, 371, 48),
            ("100%", 590, 380, 92),
        ]
    ],
    word=dict(text="VU", centre=seen(469, 449), w=3.75, height_mm=1.25, color=BK),
    brand_zones=[[*seen(127, 513), *seen(251, 545)], [*seen(632, 515), *seen(809, 547)]],
    brand_note="two tiny words just above the mask, left the type of the meter, right its maker: leave blank",
)
deep = lambda v, how=None, tol=0.5: photo(v, "TOP+CLOSE", how, tol)
P.part(
    "vu_window",
    "VU meter window: clear round housing",
    "lens",
    dict(
        dia=top(36.0, "outer edge of the clear housing; 36.2 on the sister", 0.3),
        h=deep(7.8, "from the front of the window down to the dial", 0.6),
    ),
    dims=dict(
        inner_dia=top(33.6, "inside of the clear wall", 0.4),
        wall=top(1.2, "clear wall round the dial", 0.3),
        front_above_faceplate=close(0.4, "the front rim stands 0 to 0.8 mm above the faceplate", 0.4),
        edge_r=est(0.5, "bright rounded front edge", 0.3),
        front_thickness=est(1.2, "usual moulded window", 0.4),
    ),
    profile=dict(
        kind="revolve",
        what="a cup upside down: wall and front; the thickness of the front is an estimate",
        rz=[[16.8, 0], [18.0, 0], [18.0, 7.7], [17.88, 8.05], [17.5, 8.2], [0, 8.2], [0, 7.0], [16.8, 7.0], [16.8, 0]],
        base="level of the dial, 7.8 mm below the faceplate",
        c="photo",
        src="TOP+CLOSE",
        tol=0.6,
    ),
    look=dict(type="led_meter", style="analogue vu, clear round window"),
    material="clear acrylic",
    colour="#d8dade",
    finish="polished, strong reflections on the round edge",
    detail=[
        "A clear cup stands in the round hole of the faceplate; its wall shows as two bright rings.",
        "Behind it, from the front: the dark mask 3.8 mm, the needle about 6, the dial 7.8 mm below the faceplate.",
        "Below the plate the meter body is wider than the window.",
    ],
    standard="similar: TR-35 round VU meter (33.9 mm round part, 35 x 35 mm body)",
    refs=[
        ("TOP", "both windows from above"),
        ("TOPS", "both windows on the silver unit"),
        ("CLOSE", "left window at an angle: rim, mask, dial"),
        ("USEDVU", "later unit, close"),
        ("PLBK", "hole"),
        ("VUTYPE", "a similar meter with its body"),
    ],
    build=["Clear cup 36 mm outside, 33.6 mm inside, rounded front edge."],
    unknown=["depth of the body", "true thickness of the front"],
)
P.part(
    "vu_dial",
    "VU meter dial",
    "display",
    dict(dia=top(33.6, "the part that shows inside the clear wall", 0.4), h=est(0.3, "printed card", 0.2)),
    dims=dict(
        opening_dia=plate(36.7, "hole in the faceplate for the clear housing"),
        below_faceplate=deep(7.8, "face of the dial under the top of the faceplate", 0.6),
        card_w=est(38.0, "wider than the window", 2.0),
        mask_line_from_centre=deep(DIAL["card"]["mask_edge_y"], "lower edge of the visible field, corrected for its depth", 0.3),
    ),
    look=dict(type="display", style="analogue vu round", accent=RD, screen_color="#e4deba"),
    printed=DIAL,
    material="printed card, lit from behind or from the edge",
    colour="#e4deba",
    finish="matt pale yellow, black and red print",
    light=dict(
        colour="#e4deba", where="the whole pale field, darker toward the upper left edge #8f8a68", off="not seen on a launch unit"
    ),
    detail=[
        "Pale upper field with the VU scale; everything in front of the mask line is covered by the dark mask (piece vu_mask).",
        "All ticks, numbers and the arc are listed under printed, measured from the window centre on the left meter; in the right window the whole dial sits 0.2 mm further left and further back.",
        "Later units have another print: a script name on top, a maker line below, slashed zeros, warmer light.",
    ],
    refs=[
        ("TOP", "both dials, 5175 px"),
        ("TOPS", "both dials on the silver unit: the same print"),
        ("CLOSE", "depth of dial and mask"),
        ("BSTOCK", "the later print"),
        ("BLUE", "later dial lit"),
    ],
    build=[
        "Pale card about 38 mm wide, 7.8 mm below the plate; it runs on below the mask.",
        "Draw arc, ticks and numbers from the list.",
        "Light it evenly, a little weaker at the upper left.",
    ],
    unknown=["true outline of the card"],
)
MY = DIAL["card"]["mask_edge_y"]
P.part(
    "vu_mask",
    "VU meter mask",
    "other",
    dict(
        w=deep(33.2, "chord of the window at the mask line", 0.5),
        d=deep(round(16.8 - MY, 2), "from the mask line to the inside of the clear wall", 0.4),
        h=est(2.0, "covers the needle bearing", 0.8),
    ),
    dims=dict(
        round_edge_r=top(16.8, "follows the inside of the clear housing", 0.3),
        mask_line_from_centre=deep(MY, "straight rear edge", 0.3),
        top_below_faceplate=deep(3.8, "upper face: laid under the close-up it fits at 3.5 to 4", 0.5),
    ),
    look=dict(type="mask"),
    material="dark plastic",
    colour="#1f1e24",
    finish="satin black",
    detail=[
        "A circle segment: straight rear edge, round front edge.",
        "On the left meter the line leans 0.3 degrees, on the right one 0.6.",
    ],
    refs=[("TOP", "black lower part of both meters"), ("CLOSE", "height of the mask above the dial")],
    build=["Circle segment, radius 16.8 mm, cut along the mask line."],
)
NA = -37.2
P.part(
    "vu_needle",
    "VU meter needle",
    "other",
    dict(
        w=top(0.3, "black line", 0.1),
        d=est(21.5, "from the hidden pivot to the tip at the stop mark", 1.5),
        h=est(0.2, "thin strip", 0.1),
    ),
    dims=dict(
        below_faceplate=est(6.2, "between mask and dial", 0.8),
        pivot_from_centre_y=top(
            8.6, "where the line of the needle at rest crosses the middle line of the scale, hidden by the mask", 1.5
        ),
        pivot_from_centre_x=top(0.0, "middle of the word VU", 0.3),
        rest_angle_deg=top(NA, CLOCK, 1.0),
        full_angle_deg=est(37, "mirror image of the rest angle, end of the red band", 4),
    ),
    look=dict(type="needle"),
    material="thin metal or plastic",
    colour="#1d1c1a",
    finish="matt black",
    detail=["At rest it lies on the stop mark left of 20.", "Black on the launch unit, orange-red on the sister two.valve."],
    motion=dict(kind="rotate", axis="z", range_deg=est(74, "from rest to the end of the red band", 5)),
    refs=[("TOP", "at rest, both meters"), ("TOPS", "at rest, both meters"), ("BSTOCK", "later unit, at rest")],
    build=["Thin strip turning round the pivot."],
)
seg = math.degrees(math.acos(MY / 16.8))
shape(
    "vu_window",
    dict(rz=[[16.8, 0], [18.0, 0], [18.0, 7.7], [17.88, 8.05], [17.5, 8.2], [16.8, 8.2], [16.8, 0]], alpha=0.45),
    dict(cyl=[33.6, 1.2], at=[0, 0, 7.0], alpha=0.06),
)
shape("vu_dial", dict(xy=[[-19, -18.0], [19, -18.0], [19, 17.0], [-19, 17.0]], h=0.3, colour="#e4deba", glow=0.35))
shape(
    "vu_mask",
    dict(
        xy=[[u, round(v - MY - (16.8 - MY) / 2, 3)] for u, v in (polar(16.8, 180 - seg + 2 * seg * i / 24) for i in range(25))],
        h=2.0,
    ),
)
shape("vu_needle", dict(box=[0.3, 21.5, 0.2]))

# ---- front socket ----------------------------------------------------------------------------------------------------------
P.part(
    "phones_jack",
    "Phones socket, 6.35 mm, with hex nut",
    "socket",
    dict(
        dia=photo(14.5, "SIGF2", "nut, across the corners, on the sister two.valve", 0.5),
        protrude=est(
            4.8,
            "the launch pictures from above show nothing in front of the faceplate, so it stands out less than about 5 mm; on later units the straight photo gives 8 mm",
            2.0,
        ),
    ),
    dims=dict(
        nut_across_flats=est(
            12.6,
            "no photo of a Radius 2 shows the nut; on the front picture of the sister two.valve (SIGF2) the nut is 1.58 times as wide over its corners as the 9.0 mm barrel, which gives 12.3 to 12.6",
            0.6,
        ),
        nut_h=est(2.4, "no photo of a Radius 2 shows the nut; 2.4 is the reading of the sister two.valve packet", 0.5),
        protrude_later_units=photo(
            8.0, "BSTOCK+V3", "3.3 mm show in front of the plate from above, corrected for the depth of the socket", 1.2
        ),
        barrel_dia=photo(9.0, "SIGF2+SIS4V", "threaded barrel", 0.4),
        bore_dia=photo(6.7, "SIGF2", "plug hole", 0.3),
    ),
    look=dict(type="socket", style="jack_6_35_hex"),
    material="nickel plated brass",
    colour="#b9b5ad",
    finish="bright nickel, slightly warm",
    detail=[
        "Not seen on any picture of a launch unit. The type is taken from later units and from the sister Radius 4V: hex nut on a round washer, threaded barrel.",
        "The printed arrow at the front right of the faceplate points to it.",
    ],
    standard="jack_6_35_enclosed_switchcraft_hidjax",
    refs=[
        ("BSTOCK", "from above, later unit"),
        ("V3", "from above, third series"),
        ("SIS4V", "socket on the sister"),
        ("SIGF2", "socket close on the sister"),
        ("HIDJAX", "data sheet of the type"),
    ],
    build=[
        "Washer 14.2 mm, 0.6 thick.",
        "Hexagon 12.6 mm across flats, 2.4 thick, front corners chamfered (both estimates).",
        "Barrel, end ring, dark bore.",
    ],
    unknown=["exact look and stand-out on a launch unit"],
)
shape(
    "phones_jack",
    dict(rz=ring_of(4.45, 7.1, 0.0, 0.6)),
    dict(
        xy=hexagon(12.6),
        h=2.4,
        at=[0, 0, 0.6],
        turn=-14,
        within=dict(rz=[[0, 0.6], [7.35, 0.6], [7.35, 2.45], [6.4, 3.0], [0, 3.0]]),
    ),
    dict(cyl=[8.9, 10], at=[0, 0, -6.4], cut=True),
    dict(
        rz=[
            [3.35, -6.4],
            [4.5, -6.4],
            [4.5, 3.0],
            [4.2, 3.4],
            [4.5, 3.8],
            [4.1, 4.0],
            [4.1, 4.65],
            [3.95, 4.8],
            [3.35, 4.8],
            [3.35, -6.4],
        ]
    ),
    dict(cyl=[6.7, 0.3], at=[0, 0, -6.4], colour="#050505"),
)

# ---- rear pieces -----------------------------------------------------------------------------------------------------------
P.part(
    "xlr_male",
    "XLR male socket (Master Out)",
    "socket",
    dict(dia=rear(21.8, "round black collar"), protrude=est(1.2, "collar in front of the panel, as drawn for the sister", 0.6)),
    dims=dict(
        bore_dia=rear(16.9, "dark cavity", 0.4),
        pin_count=rear(3, "counted", 0),
        pin_dia=rear(2.2, "gold pins; 1.8 to 2.35 read", 0.4),
        pin_circle_r=photo(4.05, "REAR+SIGREAR", "pins at the top, the bottom and the right, seen from behind", 0.3),
        key_notch_w=photo(4.4, "REAR+SIGREAR", "white-lit window in the left wall of the cavity", 0.6),
        cavity_depth=est(13.8, "read on the sister", 2),
        screw_dx=rear(9.9, "screw to centre, both ways", 0.2),
    ),
    profile=dict(
        kind="revolve",
        what="collar and cavity, heights count outward from the panel",
        rz=[[10.9, 0], [10.9, 0.95], [10.7, 1.17], [9.0, 1.17], [8.9, 0.6], [8.55, 0.4], [8.45, 0.0], [0, 0.0]],
        base="rear panel",
        c="photo",
        src="REAR",
        tol=0.6,
    ),
    look=dict(type="socket", style="xlr_male"),
    material="black plastic housing, gold plated pins",
    colour="#232228",
    finish="satin black; pins gold #c8a25c",
    detail=[
        "Turned 90 degrees: the key notch points left (seen from behind), pins at the top, the bottom and the right.",
        "Held by two Torx pan screws, upper right and lower left.",
    ],
    standard="xlr_male_pcb_neutrik_a",
    refs=[
        ("REAR", "both sockets"),
        ("USEDREAR", "later unit, at an angle"),
        ("SIGREAR", "the same type close"),
        ("XLRD", "data sheet of the type"),
    ],
    build=["Collar ring, dark round cavity 13 mm deep.", "Three gold pins with round tips.", "Notch at the left."],
    unknown=["exact pin tip depth"],
)


def rca(id, name, ins, ins_name, count):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=rear(8.3, "gold shell"),
            protrude=rear(6.6, "shell in front of the panel, from its shift against the hole; 6.55 on the sister", 0.4),
        ),
        dims=dict(
            recess_dia=rear(10.1, "hole in the panel", 0.3),
            insulator_dia=rear(6.1, ins_name + " insulator", 0.2),
            bore_dia=rear(2.7 if id == "rca_white" or id == "rca_red" else 3.2, "contact hole", 0.4),
            shell_edge_r=est(0.8, "rounded front edge of the shell", 0.3),
        ),
        profile=dict(
            kind="revolve",
            what="gold shell, heights count outward from the panel",
            rz=[[4.15, 0], [4.15, 5.75], [3.95, 6.25], [3.5, 6.6], [3.15, 6.45], [3.05, 5.9], [1.6, 5.9], [1.6, 5.5], [0, 5.5]],
            base="rear panel",
            c="photo",
            src="REAR+SIGREAR",
            tol=0.4,
        ),
        look=dict(type="socket", style="rca_gold_black"),
        material="gold plated shell, plastic insulator, black collar",
        colour=f"#dac38f shell, {ins} insulator",
        finish="polished gold (light #edd9a8, dark #54442c)",
        detail=[count, "A black collar shows round the foot of the shell."],
        standard="rca_jack_pcb_single",
        refs=[
            ("REAR", "all ten"),
            ("USEDREAR", "later unit, at an angle"),
            ("SIGREAR", "the same type close"),
            ("RCAJ", "data sheet of the type"),
        ],
        build=["Revolve the shell, add the insulator with the contact hole, black collar ring round the foot."],
    )
    shape(
        id,
        dict(rz=[[3.05, -2.0], [4.95, -2.0], [4.95, 0.15], [4.8, 0.4], [4.6, 0.5], [3.05, 0.5], [3.05, -2.0]], colour="#232324"),
        dict(
            rz=[[3.05, 0], [4.15, 0], [4.15, 5.75], [3.95, 6.25], [3.5, 6.6], [3.15, 6.45], [3.05, 5.9], [3.05, 0]],
            colour="#cfae6c",
            metal=True,
        ),
        dict(rz=[[1.5, -2.0], [3.07, -2.0], [3.07, 5.8], [2.0, 5.85], [1.5, 5.4], [1.5, -2.0]], colour=ins),
        dict(cyl=[3.1, 0.2], at=[0, 0, -2.0], colour="#050505"),
    )


rca(
    "rca",
    "RCA (phono) socket, gold with black middle",
    "#242328",
    "black",
    "Eight on the rear: phono and line of both channels, no colour coding.",
)
rca(
    "rca_white",
    "RCA socket of Record Out, white middle",
    "#f0eff2",
    "white",
    "One on the rear: Record Out left. Later units have black middles.",
)
rca(
    "rca_red",
    "RCA socket of Record Out, red middle",
    "#c8383c",
    "red",
    "One on the rear: Record Out right. Later units have black middles.",
)
P.part(
    "jack_rear",
    "6.35 mm jack socket, tall black collar, gold bush",
    "socket",
    dict(
        dia=rear(10.4, "black collar"),
        protrude=rear(5.7, "collar in front of the panel, from its shift against the hole on all six sockets", 0.4),
    ),
    dims=dict(
        recess_dia=rear(10.6, "round hole in the panel", 0.25),
        bush_dia=rear(9.1, "gold bush, 9.0 to 9.2"),
        bore_dia=rear(6.5, "plug hole"),
        bush_front=est(5.6, "level with the collar", 0.4),
    ),
    profile=dict(
        kind="revolve",
        what="collar and bush, heights count outward from the panel",
        rz=[[5.2, 0], [5.2, 5.45], [5.0, 5.7], [4.6, 5.7], [4.5, 5.6], [3.9, 5.5], [3.25, 5.1], [3.25, 0.1], [0, 0.1]],
        base="rear panel",
        c="photo",
        src="REAR+USEDREAR",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_6_35 gold"),
    material="black plastic collar, gold plated bush",
    colour="#2c2c2e collar, #d2b368 bush",
    finish="satin black collar, polished gold bush",
    detail=[
        "No nut: a black collar with a gold bush inside; the springs and the light inside of the socket show in the hole.",
        "The collars stand 5.7 mm out: much more than the 2 mm of the sister two.valve. The owner's photo of a later unit shows tall collars too, there with nickel bushes.",
    ],
    refs=[("REAR", "all six"), ("USEDREAR", "later unit, at an angle: tall collars"), ("SIGREAR", "the same family close")],
    build=["Black tube 10.4 / 9.1 mm, 5.7 mm out, rounded edge.", "Gold bush with a sloped mouth down to 6.5 mm, dark inside."],
    unknown=["maker and part number"],
)
P.part(
    "power_switch",
    "Power rocker switch",
    "switch",
    dict(
        w=rear(14.9, "frame"),
        d=rear(20.9, "frame, height on the wall"),
        hgt=rear(20.9, "frame, height on the wall"),
        protrude=rear(6.4, "crest of the rocker, from its shift", 0.7),
    ),
    dims=dict(
        frame_h=est(0.9, "frame in front of the panel", 0.4),
        opening_w=rear(9.7, "opening in the frame, in the middle"),
        rocker_w=rear(9.35, "widest, 1.9 mm above the middle; seen from above its flanks span 9.6", 0.3),
        rocker_w_crest=rear(8.2, "along the bend line; from above the crest spans 8.3", 0.25),
        rocker_w_ends=rear(8.2, "at the O end: the sides are bowed", 0.4),
        rocker_l=rear(15.8, "height on the wall", 0.3),
        crest_from_centre=rear(-4.4, "bend line below the bar mark", 0.4),
        mark_o_from_centre=rear(5.0, "white ring, 2.9 mm outside, above the centre", 0.3),
        mark_bar_from_centre=rear(-2.8, "white bar 3.1 x 0.45 mm, below the centre", 0.3),
        mark_line_w=rear(0.45, "white marks", 0.12),
    ),
    profile=dict(
        kind="outlines",
        what="wide = seen from above (x from the middle), narrow = seen from the side (up from the middle); heights count outward from the panel; O pressed (off)",
        wide=[
            [-7.45, 0],
            [7.45, 0],
            [7.45, 0.6],
            [7.15, 0.88],
            [4.8, 0.88],
            [4.1, 6.4],
            [-4.1, 6.4],
            [-4.8, 0.88],
            [-7.15, 0.88],
            [-7.45, 0.6],
        ],
        narrow=[
            [-10.45, 0],
            [10.45, 0],
            [10.45, 0.6],
            [10.15, 0.88],
            [7.9, 0.88],
            [7.9, 1.6],
            [-4.4, 6.4],
            [-7.9, 4.6],
            [-7.9, 0.88],
            [-10.15, 0.88],
            [-10.45, 0.6],
        ],
        c="photo",
        src="REAR",
        tol=0.6,
    ),
    look=dict(type="switch", style="power_rocker", position=0, positions=["O", "-"]),
    material="black nylon",
    colour="#26252b",
    finish="satin, fine grain; white O and bar",
    detail=[
        "The picture shows it off: the O end is pressed in, the bar end stands out.",
        "Below the crest a short face falls back to the frame.",
        "Printed POWER above, ON below.",
    ],
    motion=dict(kind="rocker", axis="x", positions=["O", "-"], angle_deg=est(20, "from the stand-out", 5)),
    standard="rocker_13x19",
    refs=[("REAR", "frame, rocker, marks"), ("USEDREAR", "later unit, at an angle"), ("ROCKER", "data sheet of the type")],
    build=[
        "Frame 14.9 x 20.9 mm with sloped edges.",
        "Rocker with bowed sides, long face from the O end up to the crest, short face below it.",
        "White ring and bar.",
    ],
)
P.part(
    "dc_socket",
    "DC power inlet",
    "socket",
    dict(dia=rear(6.4, "round hole in the panel"), protrude=est(0.0, "nothing stands out", 0.2)),
    dims=dict(
        recess_dia=rear(6.4, "round hole in the panel"),
        pin_dia=rear(1.4, "bright tip of the centre pin", 0.4),
        inner_ring_dia=rear(3.3, "ring round the pin, deep inside", 0.4),
        bore_depth=est(9.0, "usual 5.5 mm DC plug", 1.5),
    ),
    look=dict(type="socket", style="dc"),
    material="black plastic, metal pin",
    colour="#151518",
    finish="satin",
    detail=[
        "Only a round hole shows, with the pin inside and a bright contact spring at the right.",
        "A printed white frame stands round it, DC 15V / 18W MAX above it, the polarity sign (plus in the middle) below.",
    ],
    standard="dc_jack_pcb_5_5x2_1",
    refs=[
        ("REAR", "hole, pin, print"),
        ("USEDREAR", "later unit: another inlet with a square face"),
        ("DCJ", "data sheet of the type"),
    ],
    build=["Round bore 6.4 mm, 9 mm deep, pin in the middle."],
    unknown=["2.1 or 2.5 mm plug"],
)
P.part(
    "ground_post",
    "Earth post, knurled",
    "terminal",
    dict(dia=rear(12.0, "knurled head"), protrude=rear(8.2, "outer face of the head, from its shift", 0.6)),
    dims=dict(
        head_h=est(2.65, "head, as drawn for the sister; about 2 plus a small cone on the top picture", 0.7),
        neck_dia=photo(5.7, "DTT+TOP", "neck, seen from above behind the faceplate", 0.4),
        knurl_pitch=rear(0.75, "coarse straight knurl, about 50 teeth", 0.15),
    ),
    profile=dict(
        kind="revolve",
        rz=[[2.85, 0], [2.85, 4.9], [5.5, 5.55], [6.0, 5.75], [6.0, 7.9], [5.7, 8.2], [0, 8.2]],
        base="rear panel",
        c="photo",
        src="REAR+TOP",
        tol=0.5,
    ),
    look=dict(type="terminal", style="ground"),
    material="nickel plated brass or steel",
    colour="#c4c2c4",
    finish="turned face with fine circles and a small centre mark, straight knurl",
    detail=[
        "Flat thumb screw; the cable fork goes behind the head.",
        "Seen from above it stands out behind the faceplate: head, short cone, neck.",
    ],
    motion=dict(kind="unscrew", axis="y"),
    standard="ground_terminal_knurled_din464",
    refs=[
        ("REAR", "turned face and knurl"),
        ("TOP", "side of the post behind the plate"),
        ("USEDREAR", "later unit"),
        ("USEDREAR2", "in use, with a fork behind it"),
        ("GNDSCREW", "sizes of the type"),
    ],
    build=["Revolve the profile, straight knurl round the head."],
)
P.part(
    "serial_label",
    "Serial number field",
    "label",
    dict(
        w=rear(27.3, "white field"),
        d=rear(6.4, "height on the wall"),
        hgt=rear(6.4, "height on the wall"),
        protrude=est(0.05, "print or sticker", 0.05),
    ),
    look=dict(type="label", color="#e8eaf2"),
    material="white print or sticker",
    colour="#e8eaf2",
    finish="satin white",
    detail=["Empty on the launch picture; later units carry a sticker with a number. Leave it blank."],
    refs=[("REAR", "the empty field"), ("USEDREAR", "with a sticker on a later unit")],
    build=["Thin white rectangle."],
)
P.parts["xlr_male"]["dims"]["recess_dia"] = est(22.2, "hole in the panel, hidden by the collar", 0.4)

pin = [[0, 0], [1.1, 0], [1.1, 11.3], [0.9, 11.9], [0.5, 12.2], [0, 12.25]]
shape(
    "xlr_male",
    dict(
        rz=[
            [8.45, -13.8],
            [10.9, -13.8],
            [10.9, 0.95],
            [10.7, 1.17],
            [9.0, 1.17],
            [8.9, 0.6],
            [8.55, 0.4],
            [8.45, 0.0],
            [8.45, -13.8],
        ]
    ),
    dict(box=[2.6, 4.4, 10.5], at=[-8.9, 0, -13.4], cut=True),
    dict(cyl=[17.0, 0.5], at=[0, 0, -13.8], colour="#1c1c1e"),
    *[dict(rz=pin, at=[x, y, -13.8], colour="#c8a25c", metal=True) for x, y in ((0, -4.05), (0, 4.05), (4.05, 0))],
)
shape(
    "jack_rear",
    dict(rz=[[4.55, -4.0], [5.2, -4.0], [5.2, 5.45], [5.0, 5.7], [4.6, 5.7], [4.55, 5.6], [4.55, -4.0]], colour="#2c2c2e"),
    dict(rz=[[3.25, -8.0], [4.55, -8.0], [4.55, 5.6], [3.9, 5.5], [3.25, 5.1], [3.25, -8.0]], colour="#d2b368", metal=True),
    dict(cyl=[6.5, 0.3], at=[0, 0, -8.0], colour="#0c0b0d"),
    dict(box=[1.7, 2.6, 5.0], r=0.2, at=[2.0, 0, -7.6], colour="#6d6860"),
)
bow = lambda g: [
    [round(u * (1 - g / 5.0), 3), round(v * (1 - g / 7.9), 3)]
    for u, v in (
        [-4.2, -7.9],
        [4.2, -7.9],
        [4.5, -7.2],
        [4.85, -2.5],
        [4.9, 0],
        [4.85, 2.5],
        [4.5, 7.2],
        [4.2, 7.9],
        [-4.2, 7.9],
        [-4.5, 7.2],
        [-4.85, 2.5],
        [-4.9, 0],
        [-4.85, -2.5],
        [-4.5, -7.2],
    )
]
ROCK_W = [
    (-7.85, 8.1),
    (-7.4, 8.4),
    (-4.5, 9.1),
    (-1.9, 9.35),
    (1.0, 9.05),
    (4.4, 8.2),
    (5.6, 8.7),
    (7.2, 8.75),
    (7.85, 8.2),
]  # width of the rocker at each height; positive = down
ROCK = [[-w / 2, v] for v, w in ROCK_W][::-1] + [[w / 2, v] for v, w in ROCK_W]
ROCK = ROCK[::-1]
face = lambda y: round(1.6 + (7.9 + y) * 4.8 / 12.3, 3)  # height of the long face at y (down from the middle)
lean = [0, -0.3636, 0.9316]
shape(
    "power_switch",
    dict(inset=[[0, 0], [0, 0.38], [0.5, 0.88]], w=14.9, d=20.9, r=0.6),
    dict(xy=bow(0), h=6, at=[0, 0, -3], cut=True),
    dict(
        pts=[[7.9, -4], [7.9, 1.6], [-4.4, 6.4], [-7.9, 4.6], [-7.9, -4]],
        d=12,
        turn=-90,
        within=dict(xy=ROCK, h=14, at=[0, 0, -4]),
    ),
    dict(rz=ring_of(1.0, 1.45, 0.0, 0.06), at=[0, -5.0, face(-5.0)], axis=lean, colour="#e9ecef"),
    dict(box=[3.1, 0.45, 0.06], at=[0, 2.8, face(2.8)], axis=lean, colour="#e9ecef"),
)
shape(
    "dc_socket",
    dict(rz=ring_of(3.0, 3.6, -9.0, -1.25), colour="#1b1b1e"),
    dict(cyl=[7.2, 0.3], at=[0, 0, -9.3], colour="#0a0a0b"),
    dict(rz=ring_of(0.9, 1.65, -9.0, -6.0), colour="#3a3a3f"),
    dict(rz=[[0, -9.0], [0.7, -9.0], [0.7, -4.6], [0.5, -4.2], [0, -4.1]], colour="#c9c6c0", metal=True),
    dict(box=[0.4, 3.0, 5.0], at=[2.7, 0, -7.0], colour="#b9b6b0", metal=True),
)
teeth = [polar(6.0 - 0.28 * (i % 2), 360 * (i + 0.5 * (j - 0.5)) / 100) for i in range(100) for j in (0, 1)]
shape(
    "ground_post",
    dict(rz=[[0, 0], [2.85, 0], [2.85, 4.9], [5.4, 5.55], [0, 5.55]]),
    dict(
        xy=teeth,
        h=2.65,
        at=[0, 0, 5.55],
        within=dict(rz=[[0, 5.55], [5.7, 5.55], [6.1, 5.85], [6.1, 7.85], [5.7, 8.2], [0, 8.2]]),
    ),
)
shape("serial_label", dict(box=[27.3, 6.4, 0.05]))

# ---- case shapes -------------------------------------------------------------------------------------------------------------
arc = lambda cu, cv, r, a0, a1, n=6: arc_pts(cu, cv, r, a0, a1, n)
strip = lambda outer, inner: outer + inner[::-1]  # a folded strip: outer line there, inner line back
fx = lambda pts: [[round(x - Wf / 2, 3), round(z, 3)] for x, z in pts]
fy = lambda pts: [[round(y - Df / 2, 3), round(z, 3)] for y, z in pts]
low_left = fx(strip(arc(2.4, Zf + 2.4, 2.4, 180, 270), arc(2.4, Zf + 2.4, T, 180, 270)))
low_right = fx(strip(arc(Wf - 2.4, Zf + 2.4, 2.4, -90, 0), arc(Wf - 2.4, Zf + 2.4, T, -90, 0)))
low_front = fy(strip(arc(Df - 2.4, Zf + 2.4, 2.4, -90, 0), arc(Df - 2.4, Zf + 2.4, T, -90, 0)))
up_front = fy(
    strip(arc(Df - 2.4, ZW - 2.4, 2.4, 0, 90) + [[Df - 11.5, ZW]], arc(Df - 2.4, ZW - 2.4, T, 0, 90) + [[Df - 11.5, ZW - T]])
)
base_y1 = Df - 2.4
base_ = [[2.4 - Wf / 2, -Df / 2], [Wf / 2 - 2.4, -Df / 2], [Wf / 2 - 2.4, base_y1 - Df / 2], [2.4 - Wf / 2, base_y1 - Df / 2]]
low_holes = [circle(1.35, round(x - Wf / 2, 2), round(y - Df / 2, 2), 16) for x, y in VENTS_LOW] + [
    circle(2.7, x - Wf / 2, y - Df / 2, 24) for x, y in LOW_SCREWS
]
JX, JZ = 192.3, 31.3 + Zf  # phones socket
shape(
    "case",
    dict(xy=base_, holes=low_holes, h=T, at=[0, 0, Zf]),
    dict(pts=low_left, d=YE, at=[0, round(YE / 2 - Df / 2, 2), 0]),
    dict(pts=low_right, d=YE, at=[0, round(YE / 2 - Df / 2, 2), 0]),
    dict(pts=[[round(x - Wf / 2, 3), round(z, 3)] for x, z in front_sheet], d=T, at=[0, round(Df / 2 - T / 2, 2), 0]),
    dict(cyl=[9.6, 6], at=[round(JX - Wf / 2, 2), Df / 2 - 3, JZ], axis=[0, 1, 0], cut=True),
    dict(pts=low_front, d=Wf - 4.7, turn=90),
    dict(pts=up_front, d=207.0, at=[0, 0, 0], turn=90),
)
P.parts["case"]["profile"]["base"] = "the desk"

# side wall as one looks at the left wall: x toward the player from the middle of the wall, y down from WZ, outer face at height 0
WY, WZ = YE / 2, zc
wy, wz = lambda y: round(y - WY, 3), lambda z: round(WZ - z, 3)
wall = [[wy(y), wz(z)] for y, z in ((0, Zf + 2.4), (YE, Zf + 2.4), (YE, ZW - 2.4), (0, ZW - 2.4))]


def slot_(y0, y1, z, w, n=8):
    r = w / 2
    a = [
        (y1 - r + r * math.sin(math.radians(180 * i / n)), z + r * math.cos(math.radians(180 * i / n))) for i in range(n + 1)
    ] + [(y0 + r - r * math.sin(math.radians(180 * i / n)), z - r * math.cos(math.radians(180 * i / n))) for i in range(n + 1)]
    return [[wy(u), wz(v)] for u, v in a]


fold = [
    [round(WZ - z, 3), round(-x, 3)]
    for x, z in strip(arc(2.4, ZW - 2.4, 2.4, 180, 90) + [[10.5, ZW]], arc(2.4, ZW - 2.4, T, 180, 90) + [[10.5, ZW - T]])
]
fold_at = lambda a, b: dict(pts=fold, d=round(b - a, 2), at=[wy((a + b) / 2), 0, 0], turn=90)
shape(
    "case_side",
    dict(xy=wall, holes=[slot_(SY0, SY1, Hf - s, SW) for s in SLOTS], h=T, at=[0, 0, -T]),
    fold_at(0, NOTCH_Y - 0.45),
    fold_at(NOTCH_Y + 0.45, YE),
    base="outer face of the wall",
)

# rear panel with its holes: x and y from the middle of the panel (39.0 mm below the top face)
hole_at = lambda x, y, r: circle(r, round(x - 115.0, 2), round(y - 39.0, 2))
XLR = [(30.96, 29.5), (30.96, 59.5)]
JACKS = dict(
    aux_return=[(85.9, 22.0), (85.9, 37.0)], booth=[(146.2, 50.2), (146.2, 65.2)], aux_out=[(206.0, 50.0), (206.0, 65.0)]
)
REC = [(71.9, 63.0), (85.95, 63.1)]
PHONO = {2: 131.94, 1: 191.94}
rear_holes = [hole_at(x, y, 11.1) for x, y in XLR] + [hole_at(x, y, 5.3) for q in JACKS.values() for x, y in q]
rear_holes += [
    hole_at(x, y, 5.05) for x, y in REC + [(x0 + dx, y) for x0 in PHONO.values() for dx in (0, 14.0) for y in (22.0, 36.0)]
] + [hole_at(112.7, 62.7, 3.2)]
square = lambda x, y, w, h: [
    [round(x + a * w / 2 - 115.0, 2), round(y + b * h / 2 - 39.0, 2)] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))
]
rear_holes += [square(113.15, 26.1, 13.2, 19.2)]
a, b = 225.6 / 2, 73.6 / 2
c_, e_, n_ = 2.0, 1.75, 3.0  # width of the corner cuts; outer radius of the folds; height of the cuts
face_ = [
    [-a + c_, -b + e_],
    [a - c_, -b + e_],
    [a - c_, -b + n_],
    [a - e_, -b + n_],
    [a - e_, b - n_],
    [a - c_, b - n_],
    [a - c_, b - e_],
    [c_ - a, b - e_],
    [c_ - a, b - n_],
    [e_ - a, b - n_],
    [e_ - a, n_ - b],
    [c_ - a, n_ - b],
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
    dict(pts=edge_(a), d=2 * b - 2 * n_),
    dict(pts=back(edge_(a)), d=2 * b - 2 * n_),
    dict(pts=edge_(b), d=2 * a - 2 * c_, turn=90),
    dict(pts=back(edge_(b)), d=2 * a - 2 * c_, turn=90),
)

# ---- places: case ----------------------------------------------------------------------------------------------------------
cx, cy = Wf / 2, Df / 2
P.place("case", "body", cx, cy, 0.0, note="the outline counts its heights from the desk")
P.place("top_cover", "faceplate", cx, cy, rear(round(ZT, 2), "underside of the faceplate", 0.7))
P.place(
    "rear_panel",
    "rear_panel",
    cx,
    est(0.2 + T, "inner side of the panel; its outer face lies about level with the rear edge of the faceplate", 0.4),
    rear(round(Hf - 39.0, 2), "centre of the panel", 0.4),
    parent="body",
    note="x and z are the centre of the panel on the rear wall",
    face="rear",
)
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{('rear_left', 'rear_right', 'front_left', 'front_right')[i]}",
        rear(x, "seen from behind", 1.0) if i < 2 else est(x, "in line with the rear foot", 4),
        (
            rear(y, "from the size of the foot on the picture; the later feet stand at y 30.5", 7)
            if i < 2
            else photo(y, "UNDER", "places of the front feet of the unit of 2023; the launch unit is not seen from below", 4)
        ),
        0.0,
        parent="body",
    )
SCREWS = [(6, 41), (224, 41), (6, 157.5), (224, 157.5), (45, 6), (185, 6), (45, 184), (185, 184)]
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "plate_screw",
        f"plate_screw_{i + 1}",
        top(float(x), "screw centre", 0.12),
        top(float(y), "screw centre", 0.12),
        Hf - 1.65,
        parent="faceplate",
        face="top",
        note="flush: the head ends level with the faceplate",
    )
for i, (x, y) in enumerate(LOW_SCREWS):
    P.place(
        "plate_screw",
        f"base_screw_{i + 1}",
        photo(x, "UNDER", "unit of 2023 from below", 1.0),
        photo(y, "UNDER", "unit of 2023 from below", 1.0),
        Zf + 1.65,
        parent="body",
        axis=(0, 0, -1),
        note="flush with the underside",
    )
SX = [(40.7, 19.5), (20.8, 39.4), (40.7, 49.5), (20.7, 69.4), (139.2, 29.0), (199.2, 29.1), (79.0, 54.2)]
for i, (x, y) in enumerate(SX):
    P.place(
        "panel_screw",
        f"rear_screw_{i + 1}",
        rear(round(xb(x), 2), "screw centre"),
        0.0,
        rear(round(Hf - y, 2), "screw centre", 0.3),
        parent="rear_panel",
        face="rear",
        rot=(20, 5, 40, 15, 25, 10, 30)[i],
        note="XLR socket" if i < 4 else "rear panel",
    )
for side, x in (("left", 0.0), ("right", Wf)):
    P.place(
        "case_side",
        f"case_{side}",
        x,
        (
            close(round(WY, 2), "middle of the wall", 0.5)
            if side == "left"
            else est(round(WY, 2), "mirror image of the left wall", 1.5)
        ),
        close(WZ, "middle of the wall", 0.5) if side == "left" else est(WZ, "mirror image of the left wall", 1.0),
        parent="body",
        face=side,
        mirror=side == "right" or None,
        note="outer face level with the edge of the faceplate",
    )

# ---- places: top -----------------------------------------------------------------------------------------------------------
TURN = read("turns.json")  # pointer angles read on the straight picture of the black launch unit
TURN.update(hpf1=210, hpf2=210, high=1, mid=1, low=1)  # read by eye on the 5175 px picture, +-3 degrees
KNOBS = dict(small="knob_small", medium="knob_medium", large="knob_large")
DISC = dict(small=14.93, medium=16.62, large=17.0)


def put_knob(kind, id, x, y, section, name, pose, label=None, **kw):
    P.put(
        KNOBS[kind],
        id,
        (x, y),
        section,
        name,
        rot_deg=round((TURN[pose] + 180) % 360 - 180, 1),
        label=label,
        scale=dict(dots=0),
        **kw,
    )
    P.place(KNOBS[kind] + "_disc", id + ".disc", x, y, round(Hf + DISC[kind] - 0.5, 2), parent=id, face="top")
    if kind == "small":
        P.place("pot_nut", id + ".nut", x, y, Hf, parent="faceplate", face="top")


HOLES = "TOP+PLBK+PLSI"
for ch, word in ((1, "ONE"), (2, "TWO")):
    c, dx = f"ch{ch}", (ch - 1) * 60.0
    kx = photo(30.0 + dx, HOLES, "knob column", 0.15)
    ky = lambda y: photo(y, HOLES, "hole and knob centre", 0.15)
    put_knob("small", f"{c}.aux", kx, ky(19.7), c, f"Aux send, channel {ch}", f"aux{ch}", "AUX")
    P.put(
        "key_pre",
        f"{c}.pre",
        (photo(23.9 + dx, HOLES, "key centre", 0.25), photo(33.1, HOLES, "key centre", 0.25)),
        c,
        f"Aux pre / post fader, channel {ch}",
        label="PRE",
    )
    put_knob("small", f"{c}.trim", kx, ky(47.8), c, f"Trim, channel {ch}", f"trim{ch}", "TRIM")
    P.put(
        "toggle",
        f"{c}.input",
        (photo(23.3 + dx, HOLES, "bush centre", 0.2), photo(63.6, HOLES, "bush centre", 0.25)),
        c,
        f"Input select LINE / RIAA, channel {ch}",
        side_labels=["LINE", "RIAA"],
        pose="LINE, lever toward the rear",
    )
    put_knob("medium", f"{c}.hpf", kx, ky(87.8), c, f"High pass filter, channel {ch}", f"hpf{ch}", "HPF")
    P.put(
        "cue_key",
        f"{c}.cue",
        (photo(29.8 + dx, HOLES, "bezel centre", 0.2), photo(120.75, HOLES, "bezel centre", 0.2)),
        c,
        f"Cue, channel {ch}",
        label="CUE",
        pose="lit",
    )
    P.place("cue_ring", f"{c}.cue.ring", 29.8 + dx, 120.75, Hf + 0.95, parent=f"{c}.cue", face="top")
    put_knob("large", f"{c}.fader", kx, ky(159.7), c, f"Channel fader (rotary), channel {ch}", f"ch{ch}", f"CH {word}")
for nm, y in (("high", 81.7), ("mid", 120.7), ("low", 159.7)):
    put_knob(
        "medium",
        f"isolator.{nm}",
        photo(150.0, HOLES, "ring and hole centre", 0.15),
        photo(y, HOLES, "ring and hole centre", 0.2),
        "isolator",
        f"Isolator {nm}",
        nm,
        nm.upper(),
        group_label="MASTER EQ/ISOLATOR",
    )
for nm, y in (("master", 81.7), ("booth", 120.7), ("phones", 159.7)):
    put_knob(
        "small",
        f"master.{nm}",
        photo(199.05, HOLES, "hole centre", 0.15),
        photo(y, HOLES, "hole centre", 0.2),
        "master",
        {"master": "Master level", "booth": "Booth level", "phones": "Headphone level"}[nm],
        nm,
        nm.upper(),
    )
P.put(
    "key_split",
    "master.split",
    (photo(192.0, HOLES, "hole centre", 0.2), photo(141.6, HOLES, "hole centre", 0.2)),
    "master",
    "Split cue",
    side_label="(SPLIT)",
    pose="pressed and lit",
)
OFF = dict(left=(0.0, 0.0), right=(-0.2, -0.17))
for nm, (x, y), l in (("left", VC, "LEFT"), ("right", VR, "RIGHT")):
    P.put(
        "vu_dial",
        f"meters.{nm}",
        (photo(x, HOLES, "window centre", 0.2), photo(y, HOLES, "window centre", 0.2)),
        "meters",
        f"VU meter {nm}",
        label=l,
        sublabel="(CUE)" if nm == "left" else "(MIX)",
        z_base=round(Hf - D_DIAL - 0.3, 2),
        needle_deg=NA,
        dial_offset_mm=list(OFF[nm]),
    )
    P.place("vu_window", f"meters.{nm}.window", x, y, round(Hf - D_DIAL, 2), parent=f"meters.{nm}", face="top")
    P.place(
        "vu_mask",
        f"meters.{nm}.mask",
        x,
        round(y + MY + (16.8 - MY) / 2, 2),
        round(Hf - D_MASK - 2.0, 2),
        parent=f"meters.{nm}",
        face="top",
        rot=0.3 if nm == "left" else 0.6,
    )
    q = math.radians(NA)
    P.place(
        "vu_needle",
        f"meters.{nm}.needle",
        round(x + OFF[nm][0] + 7.6 * math.sin(q), 2),
        round(y + OFF[nm][1] + 8.6 - 7.6 * math.cos(q), 2),
        round(Hf - D_NEEDLE - 0.2, 2),
        rot=NA,
        parent=f"meters.{nm}",
        face="top",
        note="middle of the needle; it turns round a pivot 8.6 mm in front of the window centre",
    )

# ---- places: front and rear -------------------------------------------------------------------------------------------------
P.put(
    "phones_jack",
    "front.phones",
    (
        photo(
            JX,
            "BSTOCK+V3",
            "socket centre on later units, corrected for its depth; the arrow printed on the launch plate points at x 192.7",
            0.8,
        ),
        est(round(JZ, 2), "31.3 mm above the underside of the case, as on the sister two.valve", 4),
    ),
    "front",
    "Headphones, 6.35 mm",
    face="front",
)
Z = lambda y, tol=0.3: rear(round(Hf - y, 2), "centre", tol)
X = lambda v, tol=0.2: rear(round(xb(v), 2), "centre", tol)
for nm, (x, y) in zip("lr", XLR):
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
for k, l in (("aux_return", "AUX RETURN"), ("booth", "BOOTH OUT"), ("aux_out", "AUX OUT")):
    for nm, (x, y) in zip("lr", JACKS[k]):
        P.put(
            "jack_rear",
            f"rear.{k}_{nm}",
            (X(x), Z(y)),
            "rear",
            f"{l.title()} {nm.upper()}",
            face="rear",
            label=l,
            sublabel=nm.upper(),
        )
for nm, (x, y), pt in zip("lr", REC, ("rca_white", "rca_red")):
    P.put(
        pt,
        f"rear.record_{nm}",
        (X(x), Z(y)),
        "rear",
        f"Record Out {nm.upper()}",
        face="rear",
        label="RECORD OUT",
        sublabel=nm.upper(),
    )
for ch, word in ((2, "TWO"), (1, "ONE")):
    for kind, dx in (("PHONO", 0.0), ("LINE", 14.0)):
        for nm, y in (("l", 22.0), ("r", 36.0)):
            P.put(
                "rca",
                f"rear.ch{ch}_{kind.lower()}_{nm}",
                (X(PHONO[ch] + dx), Z(y)),
                "rear",
                f"Channel {ch} {kind.lower()} {nm.upper()}",
                face="rear",
                label=f"CH {word}",
                sublabel=kind,
            )
P.put("ground_post", "rear.ground", (X(66.6, 0.3), Z(29.45)), "rear", "Earth post", face="rear")
P.put("power_switch", "rear.power", (X(113.15), Z(26.1)), "rear", "Power", face="rear", label="POWER", sublabel="ON")
P.put("dc_socket", "rear.dc", (X(112.7), Z(62.7)), "rear", "DC inlet, 15 V", face="rear", label="DC 15V", sublabel="18W MAX")
P.put("serial_label", "rear.serial", (X(171.05), Z(70.1)), "rear", "Serial number", face="rear", label="SERIAL NUMBER")

# ---- printing: top ----------------------------------------------------------------------------------------------------------
WHITE = "#e6e8ee"
line = lambda pts, w, what, src="TOP", face="top": P.print(
    "printed_line",
    [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
    src,
    face=face,
    points=[[round(p[0], 2), round(p[1], 2)] for p in pts],
    line_mm=w,
    color=WHITE,
    what=what,
)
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
        "TOP",
        centre=[round(x, 2), round(y, 2)],
        r_outer=round(r + w / 2, 3),
        arcs=[dict(a0=a, a1=b, w0=w, w1=w) for a, b in arcs],
        color=WHITE,
        angles=CLOCK,
        what=what,
    )


def icon(key, what, dx=0.0, biggest=True):
    """the true outline of a printed sign, traced on the 5175 px picture"""
    q = [p["pts"] for p in ICONS[key] if not p["hole"]]
    if biggest:
        q = [max(q, key=lambda p: max(u for u, _ in p) - min(u for u, _ in p) + max(v for _, v in p) - min(v for _, v in p))]
    us, vs = [u for p in q for u, _ in p], [v for p in q for _, v in p]
    P.print(
        "printed_icon",
        [round(min(us) + dx, 2), min(vs), round(max(us) + dx, 2), max(vs)],
        "TOP",
        icon=what,
        outline=[[round(u + dx, 2), v] for u, v in q[0]],
        color=WHITE,
        what=what,
    )


ICONS = read("icons.json")
LETTERS = "narrow upright grotesque capitals, bowls like rounded rectangles, one even stroke (0.54 mm; 0.72 mm in CH ONE and CH TWO), slightly soft corners; every zero has a slash; fit each word to its box"
word = lambda t, x0, y0, x1, y1, **kw: P.text(t, box(x0, y0, x1, y1), color=WHITE, style="bold", lettering=LETTERS, **kw)
DASH = [
    (210.6, 219.8),
    (225.2, 234.4),
    (239.8, 249.0),
    (254.3, 263.5),
    (269.0, 278.1),
    (283.5, 292.6),
    (298.1, 307.4),
    (312.8, 322.0),
    (327.5, 336.6),
    (342.3, 351.3),
]
for ch in (1, 2):
    dx = 60.0 * (ch - 1)
    word("AUX", 26.9 + dx, 5.0, 32.6 + dx, 8.3)
    icon(f"aux{ch}", "bracket from the word AUX down to the word PRE: a line 0.45 mm wide with one round corner")
    word("∞", 19.0 + dx, 28.0, 22.75 + dx, 29.9)
    word("+10", 35.8 + dx, 28.4, 39.75 + dx, 31.5)
    word("PRE", 14.5 + dx, 31.3, 19.75 + dx, 34.7)
    word("TRIM", *((37.8, 33.95, 45.15, 37.25) if ch == 1 else (98.35, 33.85, 105.65, 37.05)))
    word("0", 29.1 + dx, 34.9, 30.7 + dx, 37.6)
    word("∞", 19.75 + dx, 57.75, 23.5 + dx, 59.7)
    word("+10", 35.7 + dx, 57.3, 39.7 + dx, 60.3)
    word("LINE", 12.4 + dx, 59.9, 18.75 + dx, 63.25)
    word("RIAA", 12.4 + dx, 63.9, 18.9 + dx, 67.25)
    word("HPF", 38.6 + dx, 67.8, 44.7 + dx, 71.6)
    word("CUE", *((38.1, 108.9, 47.0, 114.2) if ch == 1 else (98.65, 108.8, 107.5, 114.05)))
    word("CH ONE" if ch == 1 else "CH TWO", 19.7 if ch == 1 else 79.6, 179.05, 39.2 if ch == 1 else 99.75, 184.85)
    ring(
        29.8 if ch == 1 else 89.84,
        48.03 if ch == 1 else 47.96,
        11.22,
        [(8.8, 151)] + DASH,
        0.87,
        "Trim scale: ten dashes (less) and a solid band (more); every end is cut square along the radius",
    )
    # both scales: 21 marks every 15 degrees; the step in size is printed that way (width along the circle, length along the radius)
    for (mx, my), mr, steps, name_ in (
        (
            (29.92, 87.58) if ch == 1 else (89.85, 87.52),
            15.6,
            ((0, 0, 2.26, 2.6), (1, 4, 1.1, 1.44), (5, 14, 0.86, 1.19), (15, 19, 0.77, 1.1), (20, 20, 1.02, 1.32)),
            "high pass scale",
        ),
        (
            (29.9, 159.62) if ch == 1 else (89.88, 159.63),
            19.23,
            ((0, 0, 1.24, 1.66), (1, 15, 0.94, 1.36), (16, 19, 1.17, 1.6), (20, 20, 2.64, 3.04)),
            "fader scale",
        ),
    ):
        for i in range(21):
            wide, long = next((w, l) for a, b, w, l in steps if a <= i <= b)
            u, v = polar(mr, 210 + 15 * i)
            block(
                mx + u,
                my + v,
                120 + 15 * i,
                long,
                wide,
                f"{name_}: {'large ' if wide > 2 else ''}block, long side along the radius",
            )
for t, a in (
    ("LEFT", (142.75, 4.75, 149.9, 8.8)),
    ("(CUE)", (150.6, 5.75, 157.75, 8.8)),
    ("RIGHT", (189.75, 4.3, 199.8, 8.4)),
    ("(MIX)", (200.1, 5.3, 207.7, 8.4)),
    ("HIGH", (132.2, 60.7, 140.4, 64.7)),
    ("MID", (132.25, 99.25, 139.4, 103.25)),
    ("LOW", (132.25, 140.2, 140.3, 144.2)),
    ("MASTER", (191.75, 65.75, 206.2, 69.75)),
    ("BOOTH", (193.2, 104.2, 204.4, 108.25)),
    ("(SPLIT)", (196.1, 139.2, 208.1, 143.2)),
    ("PHONES", (191.5, 172.6, 205.75, 176.6)),
    ("MASTER EQ/", (139.3, 176.7, 160.4, 181.0)),
    ("ISOLATOR", (141.3, 181.6, 157.4, 185.6)),
    ("+10", (204.9, 90.8, 208.75, 93.75)),
    ("+10", (204.9, 130.25, 208.75, 133.2)),
    ("MAX", (204.9, 168.7, 210.5, 171.3)),
    ("∞", (189.35, 91.2, 193.1, 93.0)),
    ("∞", (189.5, 130.9, 193.2, 132.7)),
    ("∞", (189.65, 169.4, 193.35, 171.2)),
):
    word(t, *a)
for (x, y), y0, yi, yp in (
    ((149.97, 81.51), 65.8, 96.0, 94.25),
    ((149.92, 120.49), 104.75, 135.0, 133.25),
    ((149.84, 159.44), 143.7, 173.9, 172.1),
):
    ring(
        x,
        y,
        15.2,
        [(9, 150.6)] + DASH,
        1.03,
        "isolator scale: ten dashes (cut) and a solid band (boost); every end is cut square along the radius",
    )
    word("0", x - 1.0, y0 - 2.0, x + 1.0, y0 + 2.0)
    word("∞", x - 13.6, yi - 1.2, x - 8.6, yi + 1.2)
    word("+12", 158.2, yp, 163.3, yp + 3.85)
icon("curve_high", "icon: shelf for the high band, flat then falling")
icon("curve_mid", "icon: dip for the middle band")
icon("curve_low", "icon: shelf for the low band, rising then flat")
line([(60.84, 20.0), (60.84, 159.8)], 0.5, "divider between the channels")
line([(128.87, 60.9), (128.87, 160.8)], 0.5, "divider left of the isolator")
line([(176.92, 80.9), (176.92, 160.8)], 0.5, "divider right of the isolator")
line([(216.9, 60.9), (216.9, 160.8)], 0.5, "divider at the right edge")
line([(183.4, 101.37), (210.4, 101.37)], 0.42, "line between Master and Booth")
icon("split", "bracket from the split key down to the phones knob: a line 0.4 mm wide with one round corner")
line([(208.9, 141.3), (210.3, 141.3)], 0.5, "dash behind (SPLIT)")
icon("arrow", "bent arrow that points down to the phones socket in the front")
icon("phones", "headphones")
P.brand([158.9, 44.5, 192.2, 57.4], "TOP", "maker's name in script letters")
P.brand([164.4, 55.8, 186.5, 63.0], "TOP", "model name")

# ---- printing: meter dials (level = the face of the dial, 7.8 mm below the faceplate) ----------------------------------------------------
for nm, (x0, y0) in (("left", VC), ("right", VR)):
    x0, y0 = x0 + OFF[nm][0], y0 + OFF[nm][1]
    on = lambda q: [round(x0 + q[0], 2), round(y0 + q[1], 2)]
    dial = dict(level=-D_DIAL, src="TOP")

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
    dline(DIAL["red_band"]["points"], DIAL["red_band"]["line_mm"], RD, "dial: red band from 0 to +3")
    for t in DIAL["ticks"]:
        dline([t["outer"], t["inner"]], t["line_mm"], t["color"], "dial: tick" + (f" {t['at']}" if t["at"] else ""))
    for t in DIAL["numbers"]:
        dword(t["text"], t["centre"], t["height_mm"], t["w"], t["color"], "dial: VU scale")
    for t in DIAL["percent"]:
        dword(t["text"], t["centre"], t["height_mm"], t["w"], BK, "dial: percent scale")
    dword("VU", DIAL["word"]["centre"], DIAL["word"]["height_mm"], DIAL["word"]["w"], BK, "dial: the word VU")
    P.print(
        "printed_dots",
        [round(x0 - 9.9, 2), round(y0 - 6.6, 2), round(x0 + 4.4, 2), round(y0 - 3.4, 2)],
        points=[on(v) for v in DIAL["dots"]["points"]],
        dot_mm=DIAL["dots"]["dot_mm"],
        color=BK,
        what="dial: marks of the percent scale",
        **dial,
    )

# ---- printing: rear (x as on the top, z above the desk) ------------------------------------------------------------------------
rrect = lambda a: [round(xb(a[2]), 2), round(Hf - a[3], 2), round(xb(a[0]), 2), round(Hf - a[1], 2)]
rbox = lambda a: box(*rrect(a), "REAR", "photo", 0.2, "word on the rear picture")
FCC = [
    "This device complies with",
    "part 15 of the fcc rules.",
    "Operation is subject to the",
    "following two conditions:",
    "(1) This device may not",
    "cause harmful interferance,",
    "and:",
    "(2) This device must",
    "accept any interference",
    "revieved, including",
    "interference that may",
    "cause undesired operation.",
    "CAN ICES-3 (B)/",
    "NMB-3 (B)",
]
FW = [23.8, 21.35, 24.45, 22.6, 21.9, 25.5, 4.0, 19.0, 21.9, 17.4, 19.8, 25.4, 15.9, 10.0]
REAR_WORDS = [
    ("MASTER OUT", (20.0, 8.3, 42.2, 12.0)),
    ("L", (19.4, 17.3, 21.0, 21.0)),
    ("R", (19.4, 47.3, 21.3, 51.0)),
    ("AUX RETURN", (66.3, 8.2, 88.1, 12.0)),
    ("L", (93.1, 20.3, 94.7, 24.0)),
    ("R", (93.1, 35.8, 95.0, 39.5)),
    ("RECORD OUT", (68.0, 45.8, 89.7, 49.6)),
    ("L", (71.0, 52.3, 72.7, 56.0)),
    ("R", (85.2, 52.3, 87.0, 56.0)),
    ("POWER", (106.6, 8.1, 119.2, 12.0)),
    ("ON", (110.7, 39.7, 115.3, 43.2)),
    ("CH TWO", (131.6, 8.1, 145.5, 12.0)),
    ("PHONO", (128.0, 13.1, 136.1, 15.7)),
    ("LINE", (143.6, 13.1, 148.7, 15.7)),
    ("L", (153.8, 20.2, 155.5, 24.0)),
    ("R", (153.8, 34.2, 155.7, 37.9)),
    ("L", (153.8, 48.2, 155.5, 51.9)),
    ("R", (153.8, 63.2, 155.7, 66.9)),
    ("BOOTH OUT", (125.7, 55.6, 142.3, 59.0)),
    ("CH ONE", (192.2, 8.1, 205.3, 12.0)),
    ("PHONO", (188.0, 13.1, 196.0, 15.7)),
    ("LINE", (203.5, 13.1, 208.5, 15.7)),
    ("L", (212.75, 20.15, 214.15, 23.85)),
    ("R", (212.75, 34.15, 214.5, 37.8)),
    ("L", (213.8, 48.15, 215.25, 51.7)),
    ("R", (213.9, 63.1, 215.6, 66.7)),
    ("AUX OUT", (187.6, 55.6, 200.2, 59.0)),
    ("SERIAL NUMBER", (162.4, 64.6, 179.3, 66.2)),
    ("DC 15V", (109.1, 52.4, 117.2, 54.1)),
    ("18W MAX", (107.7, 54.8, 118.0, 56.5)),
]
REAR_WORDS += [
    (t, (158.5, round(8.1 + 2.55 * i, 2), 158.5 + w, round(9.8 + 2.55 * i, 2))) for i, (t, w) in enumerate(zip(FCC, FW))
]
REAR_WORDS += [
    (t, (158.5, round(46.6 + 2.55 * i, 2), 158.5 + w, round(48.3 + 2.55 * i, 2)))
    for i, (t, w) in enumerate(
        (
            ("Only use the power supply", 24.9),
            ("shipped with the mixer.", 21.4),
            ("Using any other supply", 21.55),
            ("could cause poor", 16.2),
            ("operation or damage.", 20.1),
        )
    )
]
for t, a in REAR_WORDS:
    P.text(t, rbox(a), face="rear", color=WHITE, style="bold")


def rline(pts, w, what):
    line([(xb(x), Hf - y) for x, y in pts], w, what, "REAR", "rear")


def rarc(x, y, r, a0, a1, w, what):
    """arc on the rear; angles as the viewer behind the unit sees them: 0 = up, clockwise"""
    P.print(
        "printed_arc",
        rrect([x - r - w / 2, y - r - w / 2, x + r + w / 2, y + r + w / 2]),
        "REAR",
        face="rear",
        centre=[round(xb(x), 2), round(Hf - y, 2)],
        r_outer=round(r + w / 2, 3),
        arcs=[dict(a0=-a1, a1=-a0, w0=w, w1=w)],
        color=WHITE,
        angles="0 = up, counted toward larger x",
        what=what,
    )


for x, y0, y1 in (
    (53.2, 8.1, 73.4),
    (101.4, 8.1, 73.4),
    (124.4, 8.1, 73.4),
    (157.5, 8.1, 41.2),
    (157.5, 45.0, 65.2),
    (184.5, 8.1, 41.2),
    (184.5, 45.0, 65.2),
):
    rline([(x, y0), (x, y1)], 0.4, "divider")
for x0, x1 in ((129.3, 149.5), (189.3, 209.4)):
    rline([(x0, 43.1), (x1, 43.1)], 0.35, "line under the phono and line sockets")
P.print(
    "printed_frame",
    rrect([106.35, 57.55, 119.1, 68.1]),
    "REAR",
    face="rear",
    line_mm=0.27,
    corner_r=0.1,
    color=WHITE,
    what="frame round the DC inlet; the rectangle is the middle of the line",
)
# earth sign below the post
rline([(66.7, 35.4), (66.7, 37.5)], 0.25, "earth sign, stem")
for x0, x1, y in ((63.65, 69.8, 37.5), (64.6, 68.8, 38.5), (65.6, 67.8, 39.5), (66.1, 67.3, 40.5)):
    rline([(x0, y), (x1, y)], 0.3, "earth sign, bar")
# polarity sign below the DC inlet: minus on the outer ring, plus in the middle
rarc(112.8, 72.0, 2.75, 110, 430, 0.27, "polarity sign, outer ring, open at the right")
rarc(112.8, 72.0, 1.3, 0, 360, 0.27, "polarity sign, inner ring")
for p, q in (
    ((104.8, 72.0), (107.0, 72.0)),
    ((107.8, 72.0), (109.9, 72.0)),
    ((114.1, 72.0), (118.4, 72.0)),
    ((119.3, 72.0), (121.5, 72.0)),
    ((120.4, 70.9), (120.4, 73.1)),
):
    rline([p, q], 0.3, "polarity sign, minus, leads and plus")
# crossed-out bin, simplified strokes at its measured place (7.2 to 15.4, 8.3 to 16.4)
B_ = lambda x, y: (11.3 + (x - 8.34) * 1.138, 12.35 + (y - 16.74) * 1.128)
for pts, w, t in (
    ([(4.75, 13.15), (11.93, 20.33)], 0.22, "cross"),
    ([(11.93, 13.15), (4.75, 20.33)], 0.22, "cross"),
    ([(6.8, 14.7), (7.15, 19.28), (8.63, 19.28)], 0.18, "left side and floor"),
    ([(9.97, 14.7), (9.6, 18.3)], 0.18, "right side"),
    ([(6.6, 14.6), (10.4, 14.6)], 0.2, "rim"),
    ([(7.75, 14.08), (7.75, 13.78), (8.85, 13.78), (8.85, 14.08)], 0.12, "handle"),
    ([(7.75, 16.08), (7.75, 15.76), (8.97, 15.76), (8.97, 16.08), (7.75, 16.08)], 0.12, "label"),
):
    rline([B_(*p) for p in pts], w, "crossed-out bin, " + t)
wx, wy_ = B_(9.38, 19.13)
P.print(
    "printed_dots",
    rrect([wx - 0.85, wy_ - 0.85, wx + 0.85, wy_ + 0.85]),
    "REAR",
    face="rear",
    points=[[round(xb(wx), 2), round(Hf - wy_, 2)]],
    dot_mm=1.7,
    color=WHITE,
    what="crossed-out bin, wheel",
)
P.print(
    "printed_fill",
    rrect([8.1, 17.0, 14.6, 18.8]),
    "REAR",
    face="rear",
    color=WHITE,
    corner_r=0.05,
    what="bar below the crossed-out bin",
)
# altitude sign and steam sign: rings measured, the small drawing inside simplified
rarc(10.6, 53.8, 3.35, 0, 360, 0.33, "altitude sign, ring")
A_ = lambda x, y: (10.6 + (x - 8.35) * 1.12, 53.8 + (y - 55.08) * 1.12)
for q in ([5.85, 53.4, 7.75, 55.4], [7.15, 52.55, 9.5, 55.4], [8.8, 53.4, 10.75, 55.4]):
    (u0, v0), (u1, v1) = A_(q[0], q[1]), A_(q[2], q[3])
    P.print(
        "printed_text",
        rrect([u0, v0, u1, v1]),
        "REAR",
        face="rear",
        text="▲",
        size_mm=round(v1 - v0, 2),
        color=WHITE,
        what="altitude sign, mountain: solid triangle",
    )
(u0, v0), (u1, v1) = A_(5.87, 55.52), A_(10.68, 56.66)
P.print(
    "printed_text",
    rrect([u0, v0, u1, v1]),
    "REAR",
    face="rear",
    text="≤2000m",
    size_mm=round(v1 - v0, 2),
    color=WHITE,
    what="altitude sign, words",
)
rarc(10.3, 68.8, 3.35, 0, 360, 0.33, "steam sign, ring")
S_ = lambda x, y: (10.3 + (x - 8.33) * 1.12, 68.8 + (y - 64.47) * 1.12)
rline([S_(6.32, 62.33), S_(9.27, 65.17)], 0.35, "steam sign, slash")
for q in (
    [(7.23, 62.3), (6.93, 62.83), (7.43, 63.58), (7.68, 64.17), (7.5, 64.67), (7.18, 64.92)],
    [(8.43, 62.3), (8.02, 62.75), (8.18, 63.33), (8.6, 63.83), (8.77, 64.25), (8.6, 64.83)],
    [(9.55, 62.3), (9.18, 62.75), (9.35, 63.33), (9.77, 63.92), (9.85, 64.33), (9.52, 64.92)],
):
    rline([S_(*p) for p in q], 0.2, "steam sign, steam")
for k in range(9):
    y = 65.28 + 0.26 * k
    u = math.sqrt(max(0.01, 2.96**2 - (y - 64.47) ** 2))
    rline([S_(8.33 - u, y), S_(8.33 + u, y)], 0.33, "steam sign, water: the ring is filled in its lower third")
P.brand(rrect([7.0, 23.3, 14.5, 28.3]), "REAR", "approval mark: CE", face="rear")
P.brand(rrect([6.0, 35.2, 15.7, 42.3]), "REAR", "approval mark: RCM", face="rear")
P.brand(
    rrect([217.2, 11.3, 224.6, 71.0]),
    "REAR",
    "turned maker lines at the right edge: place of making, maker name and badge",
    face="rear",
)

# ---- the versions ----------------------------------------------------------------------------------------------------------------
P.extra["variants"] = [
    dict(
        name="Launch edition 2016, black",
        measured=True,
        note="this packet; maker's pictures of October and November 2016",
        sources=["TOP", "REAR", "CLOSE", "DTT"],
    ),
    dict(
        name="Launch edition 2016, silver",
        measured="laid over the black unit by its print: every hole, ring and word within 0.1 to 0.2 mm",
        sources=["TOPS", "AFSI", "PLSI"],
        same=["hole pattern, knobs, keys, meters, print layout", "black case and black rear panel"],
        differs=[
            "Silver grey faceplate (#a9a9b6 to #b3b3bd) with a coarse sparkling grain, black print.",
            "Bright cross-head screws instead of black Torx screws.",
        ],
    ),
    dict(
        name="Later MK1 units, black or silver (after the launch, up to the third series of 2020 and the units the maker sells as B stock)",
        measured="faceplate laid over the launch unit; rear, feet and base read on owners' photos",
        sources=["BSTOCK", "USEDTOP", "USEDREAR", "USEDREAR2", "USEDVU", "USEDCH", "V3", "PLBK", "UNDER"],
        same=["size, hole pattern, knob types, meters' place, toggles, cue keys", "place of all rear sockets"],
        differs=[
            "Print: RIAA stands above LINE; SPLIT without brackets; printed scales also round Master, Booth and Phones.",
            "Meter dial with a script name on top, a maker line below, slashed zeros and warmer light.",
            "Rear: AUX RETURN / INSERT with an Insert On key (black, about 5 mm) between the aux return and record sockets, signal-flow icons, white bars that link left and right.",
            "Rear: jacks with nickel bushes, all RCA middles black, DC inlet with a square face and the print DC 15-18V 18W MAX, cable clip, serial number sticker, UKCA mark on the newest units.",
            "Toggle bush level with the faceplate.",
            "Four 38 mm rubber feet with a recess and a glossy screw, centres near x 30 and 200, y 30.5 and 160.",
            "Phones socket stands about 8 mm out of the front wall.",
        ],
        feet=dict(
            dia=photo(38.5, "UNDER+E6UNDER", "outer edge, corrected for its height", 1.0),
            centres=[[30.5, 30.5], [200.0, 30.5], [30.5, 160.0], [200.0, 160.0]],
            tol=1.5,
            recess_dia=photo(27.0, "UNDER", "", 1.0),
            screw_head_dia=photo(8.3, "UNDER", "", 1.0),
        ),
        note="The maker's shop calls its B stock unit a first edition of November 2016, but it carries the later print and dial.",
    ),
    dict(
        name="15 Years Deep, blue (2023)",
        measured="looked at; base and feet measured",
        sources=["BLUE", "UNDER"],
        differs=[
            "Midnight blue faceplate with gold print and an edition number at the right edge.",
            "Black grained case, underside with 72 vent holes, three screws and a small label behind the vent field.",
            "Otherwise as the later MK1 units.",
        ],
    ),
    dict(
        name="Radius 2 MK2",
        measured="not measured",
        sources=["PLMK2"],
        differs=["Another faceplate with a band of extra knobs at the top and other hole places: a device of its own."],
    ),
]
P.extra["poses"] = dict(
    note="pointer angles ("
    + CLOCK
    + ") as on the straight picture of the black launch unit; isolator and high pass read by eye, +-3 degrees",
    knobs=TURN,
    toggles="lever toward the rear (LINE)",
    lit=["both cue rings", "split key", "both meters"],
    needles_deg=NA,
)

# ---- checks ---------------------------------------------------------------------------------------------------------------------
P.check("depth of the faceplate, measured on the published width of 230", 190.1, 190, "MANUAL", 0.6)
P.check("faceplate above the desk with the small feet, against the published height", H, 83, "MANUAL", 3)
P.check("height with the 8 mm feet of the later units", 2.0 + 76.2 + 7.6, 83, "MANUAL", 4)
P.check("large knob, height from skirt to top, against the same knob type", 16.0, 16, "KNOB_C", 2)
P.check("medium knob, height from skirt to top, against the same knob type", 15.62, 15.8, "KNOB_D", 2)
P.check("large knob, width, against the same knob type", 32.76, 33, "KNOB_C", 2)
P.check("medium knob, width, against the same knob type", 26.34, 26.8, "KNOB_D", 2)
P.check("small knob, width, against the same knob type", 19.8, 19.5, "KNOB_F", 2)
P.check("cue key bezel, against the drawing of that button type", 17.9, 17.97, "CUEDRW", 1)
P.check("XLR collar, against the data sheet", 21.8, 22.0, "XLRD", 1.5)
P.check("power switch frame height, against that switch type", 20.9, 21.0, "ROCKER", 1.5)

# ---- proof and words -------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{WORK}/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note="Black gloss knobs on a black plate: the search can lock on a reflection inside a knob. Holes, rings, words and screws were also read one by one.",
    )
for key, f in (("CLOSE", "cam-close"), ("TOP", "cam-top"), ("REAR", "cam-rear")):
    if os.path.exists(f"{WORK}/{f}.json"):
        P.camera_file(key, f"work/{f}.json")
P.gaps = [
    "Bottom picture of a launch unit: none found. The base with its vent field and three screws and the places of the front feet are read on an owner's photo of a unit of 2023; the launch unit may differ there. The launch feet (19.6 mm) are seen only from behind.",
    "Right side picture: none found of any Radius 2. The right wall is the mirror image of the left one; the sister Radius 4V shows the same three slots in its right wall.",
    "Left side picture: only the front two thirds of the left wall show on the close-up. The rear ends of the slots (y 45.5 +-4) come from the length of the slots on the sister Radius 4V. Screws near the rear edge would not be seen.",
    "Front picture: only the left part of the front wall shows on the close-up. The phones socket of a launch unit is on no picture; its type, height and stand-out are taken from later units and from sister mixers and are estimates here. The hex nut shows on no photo of any Radius 2: its 12.6 mm across flats and 2.4 mm thickness are estimates after the sister two.valve.",
    "Inside picture: none found.",
    "Height: 81.7 mm from the desk to the faceplate with the small launch feet; the manual prints 83 mm and belongs to the later units with thicker feet.",
    "Large knobs: here 16.0 mm from skirt to top like the published RN-99C; on the sister two.valve the same diameter is 17.7 mm tall. The numbers here come from this mixer's own close-up.",
    "Meter: the depth of dial and mask is read through the clear window; with real refraction in a render set them about 0.4 mm lower.",
    "Small signs on the rear (bin, altitude, steam) stand at their measured place and size; their inner strokes are simplified.",
    "Pages of reverb, eBay and Resident Advisor turn the tool away; their links are kept.",
    "The faceplate shops call the plate aluminium; the metal of the case is not stated anywhere.",
]
P.brief = dict(
    summary="A small flat black desktop mixer, 230 x 190 mm: a folded sheet case with three long vent slots in each side wall, a 2 mm fine-grained black faceplate on top, 14 gloss black scooped knobs with spun aluminium discs in three sizes, two round VU meters, two ring-lit cue keys.",
    start_from="The finished packet mastersounds-two-valve-mk2 has the same small and medium knobs, cue keys, meters housings, XLR and RCA sockets and case construction. Other here: large knob (lower), jack sockets (tall collars), toggle (bush stands out), meter dial, side walls (slots), feet, DC inlet, red and white record sockets.",
    new_shapes=[
        "Large knob of 16 mm height with a thin skirt (knob_large).",
        "Jack socket with a 5.7 mm tall black collar and a gold bush (jack_rear).",
        "Side wall with three long slots (case_side).",
        "VU dial with its own print list (vu_dial).",
        "Small flat foot (foot).",
    ],
)
P.play = [
    "Aux (channel one / two): sends the channel to an outside effect; Pre key pressed = before the fader, out = after it.",
    "Trim: input gain. Toggle to the rear = LINE, to the front = RIAA (turntable).",
    "HPF: high pass filter of the channel, 10 Hz to 1.5 kHz.",
    "Cue: sends the channel to the headphones, its ring lights red; each press toggles it.",
    "Large knobs: rotary channel faders, fully left = off, fully right = full level.",
    "Isolator High, Mid, Low: cut a band completely or lift it up to +12 dB, on the whole mix.",
    "Master, Booth, Phones: output levels. Split: cue on one ear, master on the other.",
    "Left meter shows the cue level, right meter the mix.",
]
if __name__ == "__main__":
    OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ok = P.write(OUT)
    sys.exit(0 if ok else 1)
