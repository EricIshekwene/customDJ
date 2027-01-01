"""Union Audio elara.4 Mk2 packet.
Run:  /home/user/envs/measure/bin/python tools/packet.py [out folder]      (needs the private raw folder; see sources.json)

Measured unit: the black elara.4 Mk2 (2025), a four channel desktop mixer with linear channel faders. The first elara.4 (2023) and the
elara.6 are described in dossier.json under "variants".
Many small pieces (sockets, crossfader cap, Split key, feet, earth post, screws) are the same as on the maker's two.valve, which was measured
before; every one of them was compared with the pictures of the elara.4 Mk2.
Places: mm on the faceplate, origin rear-left corner, x right, y toward the player. Heights of pieces count from the level they stand on.
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
import kit as _kit

ID = "union-audio-elara"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
WORK = f"{P.raw}/work"
read = lambda name: json.load(open(f"{WORK}/{name}"))

# ---- sources -------------------------------------------------------------------------------------------------------------
M2, M1, M6 = (
    "manual/Elara.4_MK2_User_guide_Issue_1.pdf",
    "manual/elara.4-User-Guide-Issue-1.pdf",
    "manual/Elara_6_User_Guide_Iss_1.pdf",
)
P.source(
    "ETOP",
    M2,
    page=8,
    title="elara.4 Mk2 user guide p.8: top view drawing (a picture inside the pdf, 5.65 px per mm)",
    tag="drw",
    tol=0.15,
)
P.source("EREARD", M2, page=8, title="elara.4 Mk2 user guide p.8: rear view drawing (6.44 px per mm)", tag="drw", tol=0.2)
P.source("EFRONTD", M2, page=8, title="elara.4 Mk2 user guide p.8: front view drawing (5.65 px per mm)", tag="drw", tol=0.2)
P.source(
    "M2TXT",
    M2,
    page=7,
    title="elara.4 Mk2 user guide p.7: Cerakoted and silkscreened front panel of solid aluminium plate, aluminium knobs, 1.2 mm Zintec chassis",
)
P.source("G9", M2, page=9, title="elara.4 Mk2 user guide p.9 and following: channel controls")
P.source("G12", M2, page=12, title="elara.4 Mk2 user guide p.12 to 14: isolator, master section, crossfader, rear panel")
P.source("SPEC", M2, page=18, title="elara.4 Mk2 user guide p.18: size and weight (p.17: technical data)")
P.source("SPEC1", M1, page=17, title="elara.4 (first issue) user guide p.17: specification, size and weight")
P.source("G1", M1, page=8, title="elara.4 (first issue) user guide p.8: line drawings of top, front and rear")
P.source("E6D", M6, page=8, title="elara.6 user guide p.8: line drawings")
P.source("E6S", M6, page=18, title="elara.6 user guide p.18: dimension drawing with numbers", tag="drw", tol=0.2)
S = "photo/shopify_elara.4mk2"
P.source(
    "EFLAT",
    S + "top2048.png",
    title="Maker picture, elara.4 Mk2 straight from above, 2048 px (7.0 px per mm)",
    tag="photo",
    tol=0.2,
)
P.source(
    "EFRONT",
    S + "front12048.png",
    title="Maker picture, elara.4 Mk2 from the front and a little above, 2048 px",
    tag="photo",
    tol=0.3,
)
P.source("ELEFT", S + "left12048.png", title="Maker picture, elara.4 Mk2, left wall and front, 2048 px", tag="photo", tol=0.3)
P.source("ELEFT2", S + "left22048.png", title="Maker picture, elara.4 Mk2 from the front left and above, 2048 px")
P.source(
    "EHERO",
    "photo/bonedo_Union-Audio-elara.4-mk2-left-2.jpg",
    title="The same maker picture from the front left and above at 5261 px: every knob, key and cap close",
    tag="photo",
    tol=0.2,
)
P.source("ERIGHT", S + "right12048.png", title="Maker picture, elara.4 Mk2, right wall and front, 2048 px", tag="photo", tol=0.3)
P.source(
    "ERIGHT2",
    S + "right22048.png",
    title="Maker picture, elara.4 Mk2 from the front right and above, 2048 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "EREAR",
    S + "rear2048.png",
    title="Maker picture, elara.4 Mk2, rear panel, straight, 2048 px (8.5 px per mm)",
    tag="photo",
    tol=0.3,
)
BO = "photo/bonedo_"
P.source("B1ON", BO + "01_Union_Audio_elara.4_Teaser_II-116650.jpg", title="bonedo test photo, elara.4 (first issue) switched on")
P.source(
    "B1ANG",
    BO + "02_Union_Audio_elara.4_Seitlich_Vorn.jpg",
    title="bonedo test photo, elara.4 (first issue) from the front corner",
)
P.source("B1SIDE", BO + "07_Union_Audio_elara.4_Seite.jpg", title="bonedo test photo, elara.4 (first issue), left wall")
P.source("B1FRONT", BO + "06_Union_Audio_elara.4_Vorn.jpg", title="bonedo test photo, elara.4 (first issue), front wall")
P.source("B1REAR", BO + "08_Union_Audio_elara.4_Back.jpg", title="bonedo test photo, elara.4 (first issue), rear")
P.source("B1TOP", BO + "05_Union_Audio_elara.4_Top.jpg", title="bonedo test photo, elara.4 (first issue) from above")
P.source("B1FAD", BO + "11_Union_Audio_elara.4_Fader.jpg", title="bonedo test photo, elara.4 (first issue): faders close")
P.source("B1XF", BO + "12_Union_Audio_elara.4_Crossfader.jpg", title="bonedo test photo, elara.4 (first issue): crossfader close")
P.source(
    "B1EQ",
    BO + "13_Union_Audio_elara.4_EQs.jpg",
    title="bonedo test photo, elara.4 (first issue): knobs, nuts and keys close, the same knobs as on the Mk2",
)
P.source(
    "B1LED", BO + "14_Union_Audio_elara.4_LED-Level.jpg", title="bonedo test photo, elara.4 (first issue): level LEDs lit, close"
)
P.source("B1COL", BO + "Elara_4_MC.jpg", title="Maker picture, elara.4 (first issue) in red, black, grey and blue")
P.source("AFLIT", "photo/audiofanzine_union-audio-elara-4-5911753.jpg", title="Maker picture, elara.4 (first issue), lit meters")
P.source("E6TOP", "photo/shopify_Elara6lineartop2048.png", title="Maker picture, elara.6 Linear from above, 2048 px")
P.source(
    "E6TOPR",
    "photo/shopify_Elara6rotarytop_87463a1c-1def-4a8b-b689-0677a97b0574.png",
    title="Maker picture, elara.6 Rotary from above",
)
P.source(
    "E6PAN",
    "photo/shopify_elara.6_linear_fader_panel_top.png",
    title="Maker picture, elara.6 linear fader panel on its own, 4474 px",
)
P.source(
    "E6PANR",
    "photo/shopify_elara.6_rotary_fader_panel_top.png",
    title="Maker picture, elara.6 rotary fader panel on its own, 4920 px",
)
P.source("E6REAR", "photo/shopify_Elara6rear2048.png", title="Maker picture, elara.6 rear")
P.source(
    "E6UNDER",
    "photo/bonedo_10_Union_Audio_elara_6.jpg",
    title="bonedo test photo, elara.6 (sister mixer) from below: feet with recess and screw, a field of vent holes in the base",
)
P.source(
    "PAGE2", url="https://www.unionaudio.co.uk/products/elara-4-mk2", title="Maker's product page of the elara.4 Mk2", kind="page"
)
P.source(
    "PAGE6",
    url="https://www.unionaudio.co.uk/products/elara-6",
    title="Maker's product page of the elara.6 (Linear and Rotary, spare fader panels)",
    kind="page",
)
P.source(
    "BONE4", url="https://www.bonedo.de/artikel/union-audio-elara-4-test/", title="bonedo review of the elara.4", kind="page"
)
SISTER = dict(  # pieces that were measured on the maker's two.valve: key = (link, what it shows, kind, page)
    REARD=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/Orbit_LE_User_Guide_Issue_1.pdf",
        "orbit LE user guide p.8: rear view drawing, the same rear panel as the two.valve (12.19 px per mm)",
        "manual",
        8,
    ),
    LEFX=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/Orbit_LE_fx_User_Guide_Issue_1.pdf",
        "orbit LE fx user guide p.8: top view drawing with the rear parts and the same three knob sizes (12.2 px per mm)",
        "manual",
        8,
    ),
    REAR=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/Two-ValveRear.png",
        "sister two.valve: Maker picture, black two.valve, rear panel, 2048 px",
        "photo",
        None,
    ),
    SIGREAR=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signature_two.valve_rear.png",
        "sister two.valve: Maker picture, signature edition, rear, 3613 px",
        "photo",
        None,
    ),
    HERO=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/two-valve_front34.png",
        "sister two.valve: Maker picture, black two.valve, three-quarter view from the front left, 2048 px",
        "photo",
        None,
    ),
    FLAT=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/two_valve.png",
        "sister two.valve: Maker picture, black two.valve straight from above, 2048 px",
        "photo",
        None,
    ),
    THREAR=(
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/21636823.jpg",
        "sister two.valve: Shop studio photo, black two.valve, rear, 3000 px: edge of the sheet, folds and corner cuts",
        "photo",
        None,
    ),
    SIGTOP2=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valvetop2.png",
        "sister two.valve: Maker picture, signature edition, close view of faders, cue keys and crossfader, 4924 px",
        "photo",
        None,
    ),
    SIGL=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valveleft.png",
        "sister two.valve: Maker picture, signature edition from the left, 4686 px",
        "photo",
        None,
    ),
    SIGL2=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valveleft2.png",
        "sister two.valve: Maker picture, signature edition from the front left, close, 5112 px",
        "photo",
        None,
    ),
    SIGF=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valvefront.png",
        "sister two.valve: Maker picture, signature edition, front view from above, 4124 px",
        "photo",
        None,
    ),
    SIGF2=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valvefront2.png",
        "sister two.valve: Maker picture, signature edition, low front view, 4391 px",
        "photo",
        None,
    ),
    SIGR=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valveright.png",
        "sister two.valve: Maker picture, signature edition from the right, 4682 px",
        "photo",
        None,
    ),
    SIGR2=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valveright2.png",
        "sister two.valve: Maker picture, signature edition from the front right, close, 5311 px",
        "photo",
        None,
    ),
    BO26F=(
        "https://cdn-image.bonedo.de/wp-media-folder-bonedo/2026/11/06_Union_Audio_Two_Valve_Test.jpg",
        "sister two.valve: bonedo test photo, Union Audio unit of 2026, 2032 px: front wall with vent holes and two phones sockets",
        "photo",
        None,
    ),
    MAGREAL=(
        "https://esbcwoy4ns8.exactdn.com/wp-content/uploads/2025/07/IMG_3763.jpg?strip=all&quality=90&webp=85",
        "sister two.valve: Magnetic Magazine, own photo (2025), black Union Audio two.valve in use: red crossfader line, 3.5 mm and 6.35 mm phones sockets, vents in the right wall, 2048 px",
        "photo",
        None,
    ),
    BONEUA=(
        "https://www.bonedo.de/artikel/union-audio-two-valve-und-four-valve-test/",
        "bonedo review of the Union Audio two.valve and four.valve: Innofader, Alps rotary faders, 6.3 and 3.5 mm phones sockets",
        "page",
        None,
    ),
    INNO=(
        "http://www.innofader.com/fitting.php",
        "Innofader fitting guide: 77.5 mm long, screws 65 mm apart, stem 8 mm, travel 41 mm",
        "page",
        None,
    ),
    XLRD=(
        "https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf",
        "Neutrik connector guide p.19: A series male XLR for circuit boards",
        "page",
        19,
    ),
    HIDJAX=(
        "https://images.static-thomann.de/pics/atg/atgdata/document/specs/211750_datasheet.pdf",
        "Switchcraft Hi-D Jax data sheet: 6.35 mm jack with threaded metal bush",
        "page",
        1,
    ),
    DCJ=(
        "https://www.we-online.com/components/products/datasheet/694106106102.pdf",
        "Wurth DC socket data sheet: type of the power inlet",
        "page",
        None,
    ),
    RCAJ=(
        "https://www.sameskydevices.com/product/resource/rcj-04.pdf",
        "Same Sky RCJ-04 phono socket data sheet: type of the RCA sockets",
        "page",
        None,
    ),
    GNDSCREW=(
        "https://cdn.shopify.com/s/files/1/0585/4419/3741/files/DS_24790_0096__en.pdf",
        "Knurled thumb screw DIN 464: type of the ground post",
        "page",
        None,
    ),
    ISO14581=(
        "https://cdn.standards.iteh.ai/samples/56219/1ae60f07e2a24bb691e8e71ff0a064f4/ISO-14581-2013.pdf",
        "ISO 14581 countersunk screw with Torx socket, table 1",
        "page",
        None,
    ),
    ISO14583=(
        "https://cdn.standards.iteh.ai/samples/56457/0bac81ddea0f4a65ac3ef4f2233e35e0/ISO-14583-2011.pdf",
        "ISO 14583 pan head screw with Torx socket, table 1",
        "page",
        None,
    ),
    FOOTSHOP=(
        "https://www.parts-express.com/Penn-Elcom-F1687-Rubber-Cabinet-Foot-1-1-2-Dia.-x-3-8-H-260-777",
        "Penn Elcom F1687 rubber foot, 38.1 mm: same diameter, slightly higher",
        "page",
        None,
    ),
    TOGGLE=(
        "https://raw.githubusercontent.com/nophead/NopSCADlib/master/vitamins/toggles.scad",
        "Sizes of miniature toggle switches (bush 6.1 mm, C&K 7000 type)",
        "page",
        None,
    ),
    LEDPDF=("https://www.kingbrightusa.com/images/catalog/SPEC/WP710A10ID.pdf", "3 mm LED data sheet", "page", None),
    MSXF=(
        "https://cdn.shopify.com/s/files/1/1886/6073/files/Two_valve_MK2_silver_detail.jpg",
        "sister two.valve: MasterSounds Two Valve MK2, close: crossfader cap, slot and screws",
        "photo",
        None,
    ),
    MS4ANG=(
        "https://s11234.pcdn.co/wp-content/uploads/2023/04/r4v-innofader-black-angle.jpg.optimal.jpg",
        "sister two.valve: MasterSounds Four Valve MK2 (sister), front corner close: crossfader cap with white line, phones socket, fader knob from the side",
        "photo",
        None,
    ),
    THON=(
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/21636818.jpg",
        "sister two.valve: Shop studio photo, black two.valve from above, switched on, 3000 x 3643 px",
        "photo",
        None,
    ),
    THOFF=(
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/21636833.jpg",
        "sister two.valve: Shop studio photo, black two.valve from above, switched off, 3000 x 3730 px",
        "photo",
        None,
    ),
    E6UNDER=(
        "https://cdn-image.bonedo.de/wp-media-folder-bonedoapp/uploads/2025/01/10_Union_Audio_elara_6-2048x1205.jpg",
        "bonedo test photo, elara.6 (sister mixer) from below: the same type of round foot with its recess and screw, a field of vent holes in the base",
        "photo",
        None,
    ),
    E6DIM=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/Elara_6_User_Guide_Iss_1.pdf",
        "elara.6 (sister mixer) user guide p.18: drawing with sizes; the same round feet, 8.00 mm high, 25 mm from the front and rear edges",
        "manual",
        18,
    ),
    BOLEFT=(
        "https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/MasterSounds_Two_Valve_MK2_DJ-Mixer_Test/00_MasterSounds_Two_Valve_MK2_DJ-Mixer_Test_Review-72780.jpg",
        "sister two.valve: bonedo test photo, MasterSounds unit from the front left, 2032 px: left wall, Split key pressed and lit",
        "photo",
        None,
    ),
    MSMID=(
        "https://s11234.pcdn.co/wp-content/uploads/2023/04/silver-r2v-center.jpg.optimal.jpg",
        "sister two.valve: MasterSounds Two Valve MK2, silver, straight from above and close: RIAA / Line and Split keys lit red, knobs, red light behind the vents",
        "photo",
        None,
    ),
    GREAR=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
        "two.valve / four.valve user guide p.16: rear panel connections",
        "manual",
        None,
    ),
    GXF=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/2_Valve_4_Valve_User_Guide_Issue_2.pdf",
        "two.valve / four.valve user guide p.14: crossfader, contour, meters, headphones socket",
        "manual",
        None,
    ),
    SIGTOP=(
        "https://cdn.shopify.com/s/files/1/0622/0657/4730/files/signaturetwo.valvetop.png",
        "sister two.valve: Maker picture, signature edition from above, 3832 px",
        "photo",
        None,
    ),
)
for k, (u, t, kind, page) in SISTER.items():
    if k not in P.src:
        P.source(k, url=u, title=t, kind=kind, page=page)

# ---- small helpers ---------------------------------------------------------------------------------------------------------
top = lambda v, how=None, tol=0.15: drw(v, "ETOP", how, tol)
rear = lambda v, how=None, tol=0.25: drw(v, "EREARD", how, tol)
front = lambda v, how=None, tol=0.25: drw(v, "EFRONTD", how, tol)
flat = lambda v, how=None, tol=0.2: photo(v, "EFLAT", how, tol)
hero = lambda v, how=None, tol=0.25: photo(v, "EHERO", how, tol)
rd = lambda v, how=None, tol=0.2: drw(v, "REARD+EREARD", how, tol)
SIX = "SIGF+SIGF2+SIGL+SIGL2+SIGR+SIGR2"
fit = lambda v, how=None, tol=0.2: photo(v, "EHERO+SIGL2+SIGR2", how, tol)
xb = lambda v: 230.0 - v  # seen from behind: x counted from the viewer's left


def box(x0, y0, x1, y1, src="EFLAT", tag="photo", tol=0.15, name="word box"):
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
W = pub(230, "SPEC", "the guide prints it as width")
D = drw(282, "ETOP", "faceplate, screw rows at y 6, 141 and 276 lie symmetric in 282; the guide prints 283", 0.5)
PLATE, FOOT = drw(4.0, "EFRONTD+EREARD", "faceplate; 3.9 to 4.2 in both drawings", 0.25), drw(8.0, "EREARD", "foot", 0.4)
CASE = drw(76.0, "EREARD", "case below the faceplate", 0.4)
H = PLATE + CASE + FOOT
SUNK = photo(2.0, "EHERO+EFRONTD", "floor of the fader field below the faceplate: both edges of the round bays fit", 0.25)
P.identity = dict(
    brand="Union Audio",
    model="elara.4 Mk2",
    maker="Union Audio, Cornwall, England",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=tp(2025, "PAGE2", "Mk2; the first elara.4 came at the end of 2023"),
    status="current",
    measured_version="black elara.4 Mk2",
    naming='Show as "in the style of a compact 4-channel boutique mixer"; never as the maker\'s product.',
    colours=["black (Mk2)", "black, red, grey, blue (first issue)"],
    note="Not a rotary mixer: the elara.4 has linear 45 mm channel faders in every version. Only the elara.6 is sold as Linear and as Rotary.",
)
FEET = [(29.0, 25.0), (201.0, 25.0), (29.0, 257.0), (201.0, 257.0)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=flat(1.3, "corner of the faceplate", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=pub(283, "SPEC", "printed as height 283"),
        height_mm=pub(88, "SPEC", "printed as depth 88: desk to faceplate, without knobs"),
        weight_kg=pub(3.25, "SPEC"),
    ),
    measured=dict(
        faceplate_mm=PLATE,
        case_mm=CASE,
        overall_height_with_isolator_knobs_mm=H + photo(18.0, "EHERO+EFRONT+ELEFT+ERIGHT+ERIGHT2", "top of the isolator knobs"),
        front_socket_stands_out_mm=photo(7.6, "HERO+EHERO", "mouth of the phones socket", 0.4),
        rear_sockets_stand_out_mm=photo(6.55, "REAR+EREAR", "RCA shells", 0.5),
    ),
    feet=dict(
        count=4,
        diameter_mm=38.1,
        centres_mm=[list(f) for f in FEET],
        note="x read on the front and rear drawing; y is not on any picture: 25 mm from the edges as the maker draws it on the elara.6",
    ),
    engine=dict(
        body_color="#343436",
        face_color="#343436",
        top_color="#1f1f21",
        legend_color="#e6e8ea",
        legend_dim_color="#e6e8ea",
        top_roughness=0.5,
        top_metalness=0.2,
        body_roughness=0.6,
        top_plate_mm=4.0,
        top_plate_color="#1f1f21",
    ),
)
P.materials = [
    dict(
        part="faceplate",
        material="5083 aluminium tooling plate, 4 mm, milled",
        finish="black Cerakote, satin, silkscreened white",
        color="#1f1f21",
        src="M2TXT+PAGE2+EFLAT",
    ),
    dict(
        part="case",
        material="zinc coated sheet steel (Zintec), 1.2 mm, folded",
        finish="dark grey-black fine texture coat, clearly lighter than the faceplate",
        color="#343436",
        src="M2TXT+EHERO",
    ),
    dict(
        part="knobs",
        material="aluminium",
        finish="gloss black, ring grooves on the grip, spun top",
        color="#0e0e10",
        src="M2TXT+EHERO",
    ),
]
P.specs = dict(
    power="external supply, 18 V DC, 30 W; the panel prints DC-18V 18W MAX",
    weight_kg=pub(3.25, "SPEC"),
    packed="370 x 360 x 190 mm, 4.85 kg",
    channel_faders="45 mm linear",
    crossfader="Innofader",
    meters="2 rows of 10 LEDs: 0 VU blue, +3 to +9 white, peak red (lower steps blue)",
    isolator="three bands with X-over frequency 150 Hz to 1 kHz",
)
P.io = [
    dict(panel="rear", what="MASTER OUT, XLR male", count=2),
    dict(panel="rear", what="AUX RETURN / INSERT, 6.35 mm", count=2),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm", count=2),
    dict(panel="rear", what="AUX OUT, 6.35 mm", count=2),
    dict(panel="rear", what="RIAA (phono) and LINE in for four channels, RCA", count=16),
    dict(panel="rear", what="RECORD OUT, RCA", count=2),
    dict(panel="rear", what="MIC in, XLR female with latch, with a small blue key above it", count=1),
    dict(panel="rear", what="18 V DC inlet", count=1),
    dict(panel="rear", what="earth post", count=1),
    dict(panel="front", what="phones, 6.35 mm and 3.5 mm", count=2),
]


# ---- case pieces -----------------------------------------------------------------------------------------------------------
Wf, Df, Hf, Zf = float(W), float(D), float(H), float(FOOT)
ZT = Hf - float(PLATE)
ZF = Hf - float(SUNK)  # floor of the fader field
T, YE, ZW = 1.2, 280.6, 83.7  # sheet; front end of the side walls; top of the walls (0.3 mm below the faceplate)
SLOT_X, SLOT_Y = (9.6, 220.8), 10.0  # relief slots beside the folds, 1 mm wide, down to 81.05 above the desk
SIDE_ROWS = [
    [68.6, 15, 106.3, 176.3],
    [63.6, 17, 101.3, 181.3],
    [58.6, 15, 106.3, 176.3],
]  # z above the desk, holes, first y, last y
WALLS = "EHERO+ELEFT+ERIGHT+ERIGHT2"
MADE = "ELEFT+ERIGHT+EFRONT"
u_outside = [[0.0, ZW]] + arc_pts(2.4, Zf + 2.4, 2.4, 180, 270) + arc_pts(Wf - 2.4, Zf + 2.4, 2.4, -90, 0) + [[Wf, ZW]]
u_inside = [[Wf - T, ZW]] + arc_pts(Wf - 2.4, Zf + 2.4, 1.2, 0, -90) + arc_pts(2.4, Zf + 2.4, 1.2, 270, 180) + [[T, ZW]]
front_sheet = (
    [[0.0, 10.4], [Wf, 10.4]]
    + arc_pts(Wf - 1.4, ZW - 1.4, 1.4, 0, 90)
    + [
        [SLOT_X[1] + 0.5, ZW],
        [SLOT_X[1] + 0.5, 81.05],
        [SLOT_X[1] - 0.5, 81.05],
        [SLOT_X[1] - 0.5, 81.3],
        [SLOT_X[0] + 0.5, 81.3],
        [SLOT_X[0] + 0.5, 81.05],
        [SLOT_X[0] - 0.5, 81.05],
        [SLOT_X[0] - 0.5, ZW],
    ]
    + arc_pts(1.4, ZW - 1.4, 1.4, 90, 180)
)
P.part(
    "case",
    "Case tray: base, front wall and folds",
    "chassis",
    dict(w=W, d=D, h=CASE),
    dims=dict(
        sheet=pub(T, "M2TXT", "1.2 mm Zintec"),
        lower_edge_outer_r=rear(2.4, "fold between base and walls", 0.4),
        lower_edge_inner_r=est(1.2, "outer radius less the sheet", 0.3),
        upper_fold_r=photo(2.4, "EHERO+EFRONT+ELEFT", "bright line along the upper edge of front and side walls", 0.6),
        upper_fold_depth=est(11.5, "the faceplate screws stand 6 mm from the edge, in the middle of the folded strip", 2),
        gap_under_faceplate=photo(0.3, MADE, "dark line between faceplate and case", 0.2),
        front_sheet_from_y=photo(280.8, "ELEFT+ERIGHT", "inner face of the front wall", 0.5),
        front_corner_joint_w=photo(
            0.2,
            "EHERO",
            "hair line between side wall and front wall; it shows in the lower half only, above it is filled by the coat",
            0.15,
        ),
        front_lower_corner_r=photo(
            3.5,
            "EHERO+EFRONT+ERIGHT",
            "the two lower corners of the front are closed and rounded like a ball; 2.5 to 4.5 read on three pictures",
            1.0,
        ),
        relief_slot_w=photo(1.0, "EFRONT+HERO", "small slots beside the folds", 0.3),
        relief_slot_h=front(2.95, "below the underside of the faceplate", 0.4),
        front_slot_x_left=photo(SLOT_X[0], "EHERO", "slot centre", 0.4),
        front_slot_x_right=photo(SLOT_X[1], "EHERO", "slot centre", 0.4),
        inside_w=est(227.6, "230 less two sheets", 0.6),
        inside_d=est(279.4, "from the rear panel to the front wall", 0.8),
        inside_h=est(74.5, "from the base to the folds", 0.6),
        rear_opening_w=rear(225.6, "opening for the rear panel", 0.4),
        rear_opening_h=rear(73.6, "z 10.2 to 83.8", 0.4),
        front_socket_hole_dia=est(9.6, "hole for a 9.5 mm threaded bush", 0.3),
        front_small_hole_dia=est(6.0, "hole for the 3.5 mm socket", 0.4),
    ),
    profile=dict(
        kind="solids",
        what="x from the left edge, z from the desk",
        seen_from_front=front_sheet,
        seen_from_behind=u_outside + u_inside,
        c="photo",
        src="EFRONT+EFRONTD+EREARD",
        tol=0.5,
    ),
    look=dict(type="chassis"),
    material="zinc coated sheet steel, 1.2 mm",
    colour="#343436",
    finish="fine texture coat, dark grey-black, clearly lighter and rougher than the faceplate",
    detail=[
        "One folded sheet: base, front wall and both side walls. The side walls are listed as a piece of their own (case_side) only because of their vent holes.",
        "The faceplate lies on top and covers the case to its outer edge; a dark gap runs round under it.",
        "The upper edges of front and side walls are folded inward, so a soft highlight runs along under the faceplate. The folds end at small slots 1 mm wide: two in the front wall, one in each side wall near the rear.",
        "The corners between front and side walls are closed: a soft edge of about 1 mm radius, a hair line only in the lower half; the two lower front corners are rounded like a ball of about 3.5 mm radius. The list of solids leaves the upright corner edge sharp down to 10.4 mm above the desk: round it off there by hand (bevel where the three faces meet).",
        "The front wall is plain: only the two phones sockets, no printing and no vent holes. The guide's front drawing shows a field of holes here; the maker's pictures of the Mk2 do not.",
        "The rear is open; the rear panel is a folded sheet of its own that closes it. The same construction as the maker's two.valve.",
    ],
    refs=[
        ("EFRONT", "front wall, gap, slots"),
        ("EHERO", "front corner, sockets and fold close"),
        ("ELEFT", "left wall and front corner"),
        ("ERIGHT", "right wall and front corner"),
        ("EREARD", "case outline from behind"),
        ("B1FRONT", "front wall of the first issue: the same"),
        ("THREAR", "edge of the sheet and folds on the two.valve, 3000 px"),
    ],
    build=[
        "Base 1.2 mm with lower folds r 2.4 outside, 1.2 inside.",
        "Front wall from its outline, 1.2 mm thick, lower and upper fold between the cuts.",
        "Two case_side pieces, the right one mirrored; weld them to the base if one body is wanted.",
        "Keep the joints at the front corners, the slots and the 0.3 mm dark gap under the faceplate.",
    ],
    unknown=[
        "underside: no picture of an elara.4 from below; the elara.6 has one field of 8 x 13 holes, 3 mm, in its base",
        "inside",
    ],
)
N_VENTS = sum(r[1] for r in SIDE_ROWS)
P.part(
    "case_side",
    "Case side wall with vent holes (left; the right one is its mirror image)",
    "panel",
    dict(
        w=photo(YE, WALLS, "from the rear edge to the joint at the front", 0.6),
        d=photo(73.3, WALLS, "from the lower fold to the gap under the faceplate", 0.5),
        hgt=photo(73.3, WALLS, "from the lower fold to the gap under the faceplate", 0.5),
        h=pub(T, "M2TXT", "sheet"),
    ),
    dims=dict(
        vent_hole_dia=photo(2.7, WALLS, "round holes", 0.25),
        vent_pitch=photo(5.0, WALLS, "square grid; 47 holes on one grid within 0.03", 0.05),
        vent_holes_per_wall=photo(N_VENTS, WALLS, "three rows of " + ", ".join(str(r[1]) for r in SIDE_ROWS), 0),
        vent_rows_above_desk="; ".join(f"{z:g}" for z, n, a, b in SIDE_ROWS),
        relief_slot_y=photo(SLOT_Y, WALLS, "slot centre, 1 mm wide", 0.6),
        upper_fold_r=photo(2.4, WALLS, "from the slot to the front end", 0.6),
        upper_fold_depth=est(10.5, "reaches past the faceplate screws at x 6", 2),
        screw_hole_dia=est(5.6, "countersunk head sits flush in it", 0.4),
        screw_y=photo(6.5, WALLS, "both screws", 0.6),
    ),
    look=dict(type="panel"),
    material="zinc coated sheet steel, one sheet with the base",
    colour="#343436",
    finish="fine texture coat, dark grey-black",
    detail=[
        "Three rows of holes: "
        + "; ".join(f"{z:g} mm above the desk: {n} holes, y {a:g} to {b:g}" for z, n, a, b in SIDE_ROWS)
        + ".",
        "Both walls carry the same field, measured on a picture of each side.",
        "Two flush countersunk Torx screws (side_screw) near the rear edge hold the folded sides of the rear panel.",
        "Through the holes one sees only the dark inside.",
    ],
    refs=[
        ("ELEFT", "left wall"),
        ("ERIGHT", "right wall"),
        ("EHERO", "vent rows and screws of the left wall, 5261 px"),
        ("B1SIDE", "left wall of the first issue"),
    ],
    build=[
        f"Flat sheet with {N_VENTS} holes and two screw holes, open slot, upper fold in front of the slot.",
        "Mirror it for the right side.",
    ],
)


# outline of the sunk fader field, from the drawing; it is open at the front between x 74.1 and 94.1
def arc_xy(cx, cy, r, a0, a1, n=8):
    return [
        (cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
        for i in range(n + 1)
    ]


def field(grow=0.0):
    """x, y on the faceplate, clockwise; grow = the same line that much further out"""
    R, F, yl, xl, xr = 7.45, 4.13, 181.5, 14.15, 144.75
    cues = [18.2 + 33 * i for i in range(4)]
    R += grow
    F -= grow
    yl -= grow
    xl -= grow
    xr += grow
    yb = 271.7 + grow
    lift = math.sqrt((R + F) ** 2 - F**2)  # from a cue centre to the centre of the next hollow corner
    a = math.degrees(math.atan2(F, lift))
    drop = math.sqrt((R + F) ** 2 - (18.2 - xl + F) ** 2)
    b = math.degrees(math.atan2(drop, -(18.2 - xl + F)))
    pts = [(xl, 257.7)] + [(x, y) for x, y in arc_xy(xl - F, 181.5 + drop, F, 0, b - 180, 6)]
    for i, c in enumerate(cues):
        pts += arc_xy(c, 181.5, R, b if i == 0 else 180 + a, 360 - a, 14)
        pts += arc_xy(c + lift, 181.5 - F, F, 180 - a, 90, 6)
        if i < 3:
            pts += arc_xy(cues[i + 1] - lift, 181.5 - F, F, 90, a, 6)
    pts += arc_xy(xr - 1.8, yl + 1.8, 1.8, -90, 0, 5) + arc_xy(xr - 1.8, yb - 1.8, 1.8, 0, 90, 5)
    k = 4.4 - grow
    pts += (
        [(94.1 - grow + k, yb)]
        + arc_xy(94.1 - grow + k, yb + k, k, -90, -180, 6)[1:]
        + [(94.1 - grow, 290.0), (74.1 + grow, 290.0)]
    )
    pts += arc_xy(74.1 + grow - k, yb + k, k, 0, -90, 6) + [(24.9, yb)]
    return [[round(x, 2), round(y, 2)] for x, y in pts]


FIELD = [[x, min(y, Df)] for x, y in field()]
METER = dict(x=189.22, ys=(31.42, 45.03), w=55.9, d=4.07, top_w=58.3, top_d=6.4)
P.part(
    "top_cover",
    "Faceplate (top cover)",
    "plate",
    dict(w=W, d=D, h=PLATE),
    dims=dict(
        corner_r=flat(1.3, "corners of the faceplate", 0.3),
        edge_chamfer=top(1.0, "upper edge all round; a second line runs 1.06 mm inside the outline", 0.2),
        plate_screw_hole_dia=flat(6.2, "round recess in which the bright screw heads sit", 0.2),
        pot_hole_dia=est(7.2, "hidden under knob and nut; that size on the bare plate of the two.valve", 0.4),
        fader_field_depth=SUNK,
        fader_field="one sunk field round cue keys, toggles, LEDs and channel faders, with a wavy rear edge (r 7.45 round each cue key, hollow corners r 4.1), a sloped corner at the front left and an open mouth at the front edge from x 74.1 to 94.1",
        fader_field_front_corner_r=top(4.4, "both sides of the mouth", 0.4),
        fader_field_edge_round=flat(0.6, "soft edge along the field", 0.3),
        meter_slot_w=top(METER["w"], "floor of each meter slot", 0.3),
        meter_slot_d=top(METER["d"], "floor of each meter slot, round ends", 0.3),
        meter_slot_top_w=flat(METER["top_w"], "at the face: the sides slope", 0.4),
        meter_slot_top_d=flat(METER["top_d"], "at the face: the sides slope", 0.4),
        meter_slot_depth=hero(2.0, "floor of the slots below the faceplate: the LEDs on it fit", 0.4),
        split_key_cone_dia=flat(11.4, "round cone in which the Split key stands, at the face", 0.3),
        split_key_cone_depth=hero(2.1, "the foot of the key is seen that deep; about 45 degrees down to the 7.2 mm hole", 0.5),
        badge_recess="x 2.5 to 18.9, y 267.3 to 280.0, corners r 1.5, about 0.5 mm deep: blank zone for the maker badge",
    ),
    look=dict(type="plate"),
    material="5083 aluminium tooling plate, 4 mm, milled from solid",
    colour="#1f1f21",
    finish="satin black ceramic coat (Cerakote), very fine grain, white silkscreen",
    detail=[
        "Flat plate with a milled 1 mm chamfer, held by ten bright countersunk hex socket screws.",
        "The fader field is milled down; LEDs, toggles, cue keys and fader slots stand on its floor.",
        "The Split key stands in a milled cone, 11.4 mm wide; Power and RIAA / Line keys stand in plain holes with a soft edge.",
        "Two long meter slots with sloped sides and round ends; ten LEDs stand on the floor of each.",
        "Every opening is given with its control in assembly.json.",
        "The exact body with field and slots is in profile.solids: two layers, x and y from the middle of the plate.",
    ],
    refs=[
        ("ETOP", "outline, field and every opening"),
        ("EFLAT", "finish, printing, screws"),
        ("EHERO", "field edge, meter slots, chamfer"),
        ("M2TXT", "says Cerakoted solid aluminium plate"),
        ("B1TOP", "first issue: the same milling"),
        ("B1ANG", "field edge at the front from low down"),
    ],
    build=[
        "4 mm plate, 1 mm chamfer on the upper edge.",
        "Mill the fader field from its outline, soften its edge 0.6 mm.",
        "Mill the two meter slots with sloped sides.",
        "Cut every opening from assembly.json.",
        "White print from the printing list.",
    ],
    unknown=["how it is stiffened below"],
)
P.part(
    "rear_panel",
    "Rear panel (shallow tray)",
    "panel",
    dict(
        w=rear(225.6, "x 2.2 to 227.8", 0.4),
        d=rear(73.6, "z 10.2 to 83.8", 0.4),
        hgt=rear(73.6, "z 10.2 to 83.8", 0.4),
        h=pub(T, "M2TXT", "same sheet as the case"),
    ),
    dims=dict(
        corner_cut_w=photo(2.06, "REAR+SIGREAR+EREAR", "all four corners are notched", 0.3),
        corner_cut_h=photo(5.4, "REAR+SIGREAR+EREAR", "all four corners are notched", 0.5),
        edge_bend_r=photo(1.75, "SIGREAR+EREAR", "all four edges are folded into the case", 0.5),
        fold_depth=est(11.0, "the screws of the side walls stand 6 mm from the rear edge and hold these folds", 2),
        sunk=photo(0.2, "REAR+SIGREAR", "face behind the rear edge of the faceplate", 0.5),
    ),
    look=dict(type="panel"),
    material="zinc coated sheet steel",
    colour="#242426",
    finish="black coat with a fine grain, white print",
    detail=[
        "Its face lies flush with the rear edge of the faceplate; a fine dark joint runs round it and the four corners are cut out.",
        "Held by five Torx pan screws between the sockets; the XLR sockets add six smaller ones.",
    ],
    refs=[
        ("EREARD", "outline and holes"),
        ("EREAR", "finish, print and sockets"),
        ("B1REAR", "first issue"),
        ("THREAR", "the same construction on the two.valve at 3000 px"),
    ],
    build=[
        "Flat sheet with cut corners, all four edges folded 11 mm into the case.",
        "Cut the holes: RCA 10.2, jacks 10.6, XLR 22.4, insert key 6.0, DC inlet and mic key as their frames.",
        "Print the white words.",
    ],
    unknown=["how deep the folded edges go"],
)
P.part(
    "plate_screw",
    "Countersunk hex socket screw, bright (faceplate and crossfader)",
    "screw",
    dict(dia=flat(5.2, "head", 0.15), h=est(1.7, "M3 countersunk head", 0.3)),
    dims=dict(
        thread=est(3.0, "M3 from the size of the head", 0.3),
        hex_across_flats=hero(2.0, "hex socket", 0.2),
        socket_depth=est(1.2, "usual", 0.3),
        recess_dia=flat(6.2, "round recess in the plate round the head", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[1.5, 0], [2.5, 1.2], [2.6, 1.35], [2.6, 1.6], [2.45, 1.7], [1.2, 1.7], [1.2, 0.5]],
        base="lowest point of the head; its top is about level with the faceplate",
        c="photo",
        src="EFLAT+EHERO",
        tol=0.25,
    ),
    look=dict(type="screw"),
    material="stainless steel",
    colour="#c9c4bb",
    finish="bright, fine turned face, small rounded edge",
    detail=[
        "Ten hold the faceplate, two hold the crossfader left and right of its slot.",
        "Each head stands in a round recess; a dark ring 0.5 mm wide shows round it.",
    ],
    standard="screw_countersunk_hex_din7991",
    refs=[("EHERO", "hex sockets close"), ("EFLAT", "all twelve from above"), ("B1EQ", "the same on the first issue")],
    build=["Revolve the head, cut a hex socket 2.0 mm across flats."],
)
P.part(
    "fader_screw",
    "Countersunk Torx screw, black (channel faders)",
    "screw",
    dict(dia=flat(5.3, "head; the ring of the hole is 5.7 wide", 0.25), h=pub(1.65, "ISO14581", "M3")),
    dims=dict(
        thread=pub(3.0, "ISO14581", "M3"),
        torx_point_to_point=pub(2.8, "ISO14581", "T10"),
        torx_depth=pub(0.83, "ISO14581", "largest"),
        hole_ring_dia=flat(5.7, "ring round the head", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[1.5, 0], [2.62, 1.45], [2.65, 1.65], [1.4, 1.65], [1.25, 0.85]],
        base="lowest point of the head; its top is level with the surface",
        c="pub",
        src="ISO14581",
        tol=0.2,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#161617",
    finish="black, satin",
    detail=[
        "Eight in the fader field: one behind and one in front of every channel fader. The screws in the side walls are side_screw.",
        "The first issue has bright ones here.",
    ],
    standard="screw_countersunk_torx_iso14581",
    refs=[("EHERO", "in the fader field, close"), ("EFLAT", "all eight from above"), ("ISO14581", "sizes of the head")],
    build=["Revolve the head, cut a six-lobe T10 socket 0.8 mm deep."],
)

P.part(
    "side_screw",
    "Countersunk Torx screw in the side walls",
    "screw",
    dict(dia=photo(5.3, "EHERO", "head, flush in the wall", 0.4), h=pub(1.65, "ISO14581", "M3")),
    dims=dict(
        thread=pub(3.0, "ISO14581", "M3"),
        torx_point_to_point=pub(2.8, "ISO14581", "T10"),
        torx_depth=pub(0.83, "ISO14581", "largest"),
    ),
    profile=dict(
        kind="revolve",
        rz=[[1.5, 0], [2.62, 1.45], [2.65, 1.65], [1.4, 1.65], [1.25, 0.85]],
        base="lowest point of the head; its top is level with the wall",
        c="pub",
        src="ISO14581",
        tol=0.2,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#48484a",
    finish="satin; a little brighter than the coat of the case round it, dark socket",
    detail=["Two in each side wall near the rear edge. The same size as the fader screws, but they look dark grey, not black."],
    standard="screw_countersunk_torx_iso14581",
    refs=[("EHERO", "both in the left wall"), ("ERIGHT", "in the right wall"), ("ISO14581", "sizes of the head")],
    build=["Revolve the head, cut a six-lobe T10 socket 0.8 mm deep."],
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


# ---- knobs ------------------------------------------------------------------------------------------------------------------
KNOB_SRC = "EHERO"
BEV = dict(knob_small=0.3, knob_medium=0.25, knob_large=0.5)  # bevel round the top


def knob(id, name, r_top, r_grip, r_low, z_low, z_step, h, z0, line_w, line_l, count_txt, grooves, ring_txt):
    """turned aluminium cap: smooth foot, grip with fine ring grooves, smooth head, flat spun top"""
    pitch = (z_step - z_low) / grooves
    grip = []
    for i in range(grooves):
        z = z_low + pitch * i
        grip += [[r_grip, round(z + 0.12, 3)], [r_grip - 0.18, round(z + pitch * 0.32, 3)], [r_grip, round(z + pitch * 0.62, 3)]]
    rz = (
        [[r_low - 0.25, z0], [r_low, z0 + 0.25], [r_low, z_low]]
        + grip
        + [[r_grip - 0.18, z_step], [r_top, z_step + 0.12], [r_top, h - BEV[id]], [r_top - BEV[id], h]]
    )
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=photo(
                2 * r_top, "EHERO", "head, on the solved camera; the guide draws the three knobs 12.4, 15.6 and 20.8 wide", 0.25
            ),
            h=photo(
                h,
                "EHERO+EFRONT+ELEFT+ERIGHT+ERIGHT2",
                "point where the bright fans of the top meet, median of all knobs of this kind, middle of five solved pictures (they agree within 0.25)",
                0.3,
            ),
        ),
        look=dict(type="knob", style="cap", cap_color="#1b1a1c", body_color="#0d0d0f", ribs=grooves),
        dims=dict(
            opening_dia=est(7.2, "shaft hole, hidden; that size on the bare plate of the two.valve", 0.4),
            underside_above_faceplate=photo(z0, "EHERO", "dark gap under the knob", 0.5),
            foot_dia=hero(2 * r_low, "smooth ring at the bottom", 0.3),
            foot_top_z=hero(z_low, "line between foot and grip", 0.4),
            grip_dia=hero(2 * r_grip, "over the ridges", 0.3),
            grip_top_z=hero(z_step, "line between grip and head", 0.4),
            groove_count=hero(grooves, "bright ridges counted along the side", 1),
            groove_pitch=hero(round(pitch, 2), "ridge to ridge", 0.12),
            groove_depth=est(0.18, "shading", 0.1),
            fine_flutes=est(90, "the ridges look beaded: a very fine upright knurl crosses the ring grooves", 30),
            pointer_w=flat(line_w, "white bar on the top", 0.12),
            pointer_len=flat(line_l, "from the edge of the top inward", 0.25),
            pointer_sunk=est(0.0, "filled level with the top", 0.1),
            shaft_dia=est(6.0, "usual", 0.4),
        ),
        profile=dict(kind="revolve", rz=rz + [[0, h]], base="top face of the faceplate", c="photo", src=KNOB_SRC, tol=0.3),
        material="aluminium, turned",
        colour="#0d0d0f",
        finish="gloss black anodised; the top is finely spun and shows two to four bright fans",
        detail=[
            "A plain round cap, no skirt: smooth foot, grip of fine ring grooves crossed by a very fine upright knurl (beaded sparkle in the reflections), smooth head with a small bevel.",
            "White bar on the flat top, square ends, from the edge inward; it does not run down the side.",
            ring_txt,
            count_txt,
        ],
        motion=dict(kind="rotate", axis="z", range_deg=flat(300, "end dots of the printed ring", 5)),
        mount="on a steel potentiometer shaft",
        refs=[
            ("EHERO", "side, grooves, top and white bar close"),
            ("EFLAT", "from above"),
            ("EFRONTD", "side outline"),
            ("EREARD", "side outline from behind"),
            ("B1EQ", "the same knobs on the first issue, close"),
            ("EFRONT", "side view"),
        ],
        build=[
            "Revolve the profile with its grooves.",
            "Add a fine upright knurl of about 90 flutes over the grooves (bump is enough).",
            "Spun top: radial anisotropic metal.",
            "White bar on the top, filled level.",
        ],
        unknown=["set screw place", "knob maker"],
    )
    P.parts[id]["_rz"] = [[0, z0]] + rz + [[0, h]]
    P.parts[id]["_bar"] = (line_w, line_l, r_top, h)


knob(
    "knob_small",
    "Small knob (aux, trim, master section, crossfader contour, X-over)",
    6.0,
    5.95,
    6.0,
    5.6,
    12.7,
    14.2,
    2.6,
    1.1,
    3.4,
    "14 on the mixer: Aux and Trim on four channels, X-over freq, Master, Booth, Phones, X Fade Contour, Add Mix.",
    7,
    "Stands 2.6 mm over the faceplate; the hex nut of the potentiometer shows under it.",
)
knob(
    "knob_medium",
    "Medium knob (EQ and high pass)",
    7.25,
    7.2,
    7.2,
    4.4,
    14.4,
    15.3,
    0.4,
    1.1,
    4.2,
    "16 on the mixer: H, M, L and HPF on four channels.",
    10,
    "A thin bright washer ring shows under it at a low angle.",
)
knob(
    "knob_large",
    "Large knob (isolator)",
    9.75,
    9.9,
    10.2,
    5.1,
    15.3,
    18.0,
    0.6,
    1.3,
    4.8,
    "Three on the mixer: isolator High, Mid, Low.",
    10,
    "Stands lower over the plate than the others; no nut is seen.",
)
P.part(
    "pot_nut",
    "Hex nut of the small potentiometers",
    "other",
    dict(
        dia=photo(13.3, "EHERO+B1EQ", "across the corners", 0.8),
        h=photo(1.9, "EHERO", "its front corner in the gap under the small knobs", 0.4),
    ),
    dims=dict(across_flats=photo(11.5, "EHERO+B1EQ", "nut", 0.8)),
    look=dict(type="nut"),
    material="nickel plated",
    colour="#77777a",
    finish="bright, in shadow under the knob",
    detail=["Seen under all small knobs from the front; its lower edge catches the light."],
    refs=[("EHERO", "under the Master and Booth knobs"), ("B1EQ", "on the first issue, clearly")],
    build=["Hexagon 11.5 mm across flats, 2 mm high, round the shaft."],
    unknown=["thread size"],
)

# ---- keys -------------------------------------------------------------------------------------------------------------------
P.part(
    "key_pre",
    "Pre key (aux before or after the fader)",
    "button",
    dict(dia=flat(4.75, "black cap", 0.15), h=photo(3.5, "EHERO", "standing out; 3.7 is drawn", 0.3)),
    dims=dict(
        opening_dia=top(6.7, "hole in the faceplate", 0.25),
        top_rim_w=flat(0.3, "rim round the dished top", 0.12),
        dish_depth=est(0.3, "shading of the top", 0.15),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [2.37, 0],
            [2.37, 3.5 - 0.25],
            [2.27, 3.5 - 0.05],
            [2.12, 3.5],
            [2.0, 3.5 - 0.05],
            [1.85, 3.5 - 0.28],
            [0, 3.5 - 0.32],
        ],
        base="top face of the faceplate",
        c="photo",
        src="EHERO+SIGL2",
        tol=0.3,
    ),
    look=dict(type="button", style="unlit", shape="round", cap_color="#29292b", hole_dia=6.7),
    material="black plastic",
    colour="#29292b",
    finish="satin black, not lit",
    detail=[
        "Push-push switch: up = post fader, down = pre fader.",
        "Dished top with a thin rim; the same cap as on the two.valve.",
    ],
    motion=dict(
        kind="press", axis="z", travel_mm=est(2.5, "latching switch; the other state is not on a picture", 1.0), latching=True
    ),
    refs=[
        ("EHERO", "side of the key"),
        ("EFLAT", "from above"),
        ("G9", "what it does"),
        ("B1EQ", "first issue, close"),
        ("SIGL2", "the same key on the two.valve signature edition, close"),
    ],
    build=["Revolve the profile."],
    unknown=["height in the other state"],
)
P.part(
    "key_riaa",
    "RIAA / Line key",
    "button",
    dict(dia=flat(5.9, "clear cap", 0.15), h=photo(1.7, "EHERO", "all four as on the maker's picture: pressed", 0.3)),
    dims=dict(
        opening_dia=flat(7.8, "hole in the faceplate with a soft edge; 7.0 is drawn", 0.3),
        other_state_h=front(3.7, "the front drawing shows it out", 0.5),
    ),
    profile=dict(
        kind="revolve",
        rz=[[2.95, 0], [2.95, 1.7 - 0.45], [2.83, 1.7 - 0.14], [2.55, 1.7], [0, 1.7]],
        base="top face of the faceplate",
        c="photo",
        src="EHERO+EFLAT",
        tol=0.3,
    ),
    look=dict(type="button", style="lit_full clear", shape="round", cap_color="#8b8b8d", light="#f0323f", hole_dia=7.8),
    material="clear transparent plastic over an LED",
    colour="#8b8b8d",
    finish="glossy, transparent",
    light=dict(
        colour="#f0323f",
        where="the whole cap when pressed (Line)",
        off="clear, looks grey; the inside of the switch shows through",
    ),
    detail=[
        "Up = RIAA (on channel 1 RIAA or mic), not lit. Down = Line, lit.",
        "Clear on the Mk2; the first issue has opal white caps here.",
        "The lit colour is not on a picture of the Mk2: taken from the two.valve, which has the same clear cap.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=photo(2.0, "EHERO+EFRONTD", "3.7 out, 1.7 in", 0.6), latching=True),
    refs=[
        ("EHERO", "all four close"),
        ("EFLAT", "from above"),
        ("G9", "what it does"),
        ("SIGL2", "the same key on the two.valve, side"),
        ("THON", "two.valve, lit red"),
    ],
    build=[
        "Revolve the profile in clear plastic.",
        "Small switch plunger and LED inside.",
        "Lit state: glow through the whole cap.",
    ],
)
for kid, kname, kh, kz, what in (
    ("key_split", "Split key", 2.6, 7.2, "Split cue on: lit"),
    ("key_power", "Power key", 4.0, 8.1, "Mixer on: lit"),
):
    P.part(
        kid,
        kname,
        "button",
        dict(
            dia=flat(6.0, "white cap", 0.15),
            h=photo(kh, "EHERO", "as on the maker's picture; the drawing agrees within 0.1", 0.25),
        ),
        dims=dict(
            opening_dia=flat(
                kz,
                (
                    "hole in the faceplate with a soft edge; the Split key stands in a cone 11.4 wide at the face"
                    if kid == "key_split"
                    else "hole in the faceplate with a soft edge; 7.0 is drawn"
                ),
                0.4,
            ),
            edge_r=hero(0.4, "rounded top edge", 0.2),
        ),
        profile=dict(
            kind="revolve",
            rz=[[3.0, 0], [3.0, kh - 0.4], [2.88, kh - 0.12], [2.6, kh], [0, kh]],
            base="top face of the faceplate",
            c="photo",
            src="EHERO+EFLAT",
            tol=0.35,
        ),
        look=dict(type="button", style="lit_full", shape="round", cap_color="#e4e6ea", light="#f0323f", hole_dia=kz),
        material="opal white translucent plastic",
        colour="#e4e6ea",
        finish="glossy",
        light=dict(colour="#f0323f", where="the whole cap", off="opal white"),
        detail=[what + ".", "Latching push key, the same opal cap as the Split key of the two.valve."],
        motion=dict(
            kind="press", axis="z", travel_mm=photo(1.7, "BOLEFT", "two.valve Split key, out and in", 0.8), latching=True
        ),
        refs=[
            ("EHERO", "side of the key"),
            ("EFLAT", "from above"),
            ("G12", "what it does"),
            ("B1EQ", "first issue, close"),
            ("MSMID", "lit red on the two.valve"),
        ],
        build=["Revolve the profile in opal plastic."],
        unknown=["lit colour on the Mk2: not on a picture"],
    )
P.part(
    "cue_key",
    "Cue key, red translucent dome",
    "button",
    dict(dia=flat(10.1, "dome", 0.25), h=photo(4.2, "EHERO", "top of the dome above the floor of the fader field", 0.3)),
    dims=dict(
        opening_dia=flat(10.1 + 0.5, "hole in the floor of the field: hardly a gap is seen", 0.3),
        rim_h=hero(0.9, "upright side below the dome", 0.4),
    ),
    profile=dict(
        kind="revolve",
        rz=[[5.05, 0], [5.05, 0.9], [4.75, 2.0], [4.1, 3.1], [3.0, 3.8], [1.5, 4.15], [0, 4.2]],
        base="floor of the fader field",
        c="photo",
        src="EHERO+EFRONTD",
        tol=0.3,
    ),
    look=dict(type="button", style="lit_full dome", shape="round", cap_color="#4a0a10", light="#ff2a30", hole_dia=11.0),
    material="red translucent plastic",
    colour="#5a0c14",
    finish="high gloss: two sharp white window reflections",
    light=dict(
        colour="#ff2a30",
        where="the whole dome when cue is on",
        off="dark wine red, #2a0508 in the shade to #7a1220 where light falls",
    ),
    detail=["Smooth lens-like dome, stands in a round bay of the fader field.", "Lights bright red when cue is on."],
    motion=dict(
        kind="press", axis="z", travel_mm=est(0.8, "soft key over a tact switch", 0.5), latching=False, note="the logic toggles"
    ),
    refs=[
        ("EHERO", "all four close"),
        ("EFLAT", "from above"),
        ("EFRONTD", "dome seen from the front"),
        ("B1EQ", "first issue, close, in daylight"),
        ("B1ON", "lit"),
        ("G9", "what it does"),
    ],
    build=["Revolve the profile, red glass-like plastic with a dark inside."],
    unknown=["maker of the key"],
)

# ---- toggle, LEDs ----------------------------------------------------------------------------------------------------------
P.part(
    "toggle",
    "Crossfader assign toggle",
    "switch",
    dict(
        w=flat(5.95, "round threaded bush", 0.15),
        d=flat(5.95, "round threaded bush", 0.15),
        h=photo(7.8, "EHERO", "tip of the lever above the floor of the field", 0.35),
    ),
    dims=dict(
        opening_dia=top(6.9, "hole in the floor of the field", 0.3),
        bush_stands_out=hero(0.15, "about level with the floor", 0.2),
        bush_bore_dia=flat(3.9, "dark hole round the lever", 0.2),
        key_notch_w=flat(0.75, "notch on the right side of the bush", 0.2),
        lever_dia=hero(1.9, "round lever", 0.15),
        throw_deg=tp(12.5, "TOGGLE", "to each side", 1),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [2.97, 0],
            [2.97, 0.15],
            [1.95, 0.15],
            [0.9, 0.15 - 0.02],
            [0.9, 7.8 - 1.9],
            [0.97, 7.8 - 0.97],
            [0.84, 7.8 - 0.48],
            [0.5, 7.8 - 0.14],
            [0, 7.8],
        ],
        base="floor of the fader field",
        c="photo",
        src="EHERO+EFLAT",
        tol=0.3,
    ),
    look=dict(type="switch", style="toggle metal", positions=["X", "off", "Y"], position=1),
    material="nickel plated brass bush, steel lever",
    colour="#b8b5b0",
    finish="bright nickel",
    detail=[
        "Three positions: left X, middle off, right Y; the pictures show the middle.",
        "No nut on top; the same switch as on the two.valve.",
    ],
    motion=dict(kind="tilt", axis="y", positions_deg=[-12.5, 0, 12.5]),
    standard="toggle_mini_6mm",
    refs=[
        ("EHERO", "lever and bush close"),
        ("EFLAT", "from above, notch on the right"),
        ("SIGTOP2", "the same on the two.valve, close"),
        ("B1EQ", "first issue"),
        ("TOGGLE", "sizes of the type"),
        ("G9", "what it does"),
    ],
    build=["Bush: tube 5.95 / 3.9 mm with a small notch at the right.", "Lever: 1.9 mm rod with a ball end."],
)
LED_COL = dict(red=("#ff2233", "PK"), white=("#eef4ff", "+3, +6 and +9"), blue=("#1f7cff", "0 to -25"))
for c, (hexc, where) in LED_COL.items():
    P.part(
        f"led_{c}",
        f"Meter LED, {c}",
        "led",
        dict(dia=flat(2.95, "lens", 0.1), h=hero(0.4, "stands out of the floor it sits in", 0.25)),
        dims=dict(
            opening_dia=flat(3.4, "hole; a thin dark ring shows round the lens", 0.25),
            inner_ring_dia=flat(1.9, "a ring shows inside the lens", 0.2),
            body_length_below=est(5.0, "usual flat-top 3 mm LED", 1.0),
        ),
        look=dict(type="led", style="lens", shape="round", light=hexc, lit=False, off_color="#5c5d5e"),
        material="milky epoxy, flat top",
        colour="#5c5d5e",
        finish="satin",
        light=dict(colour=hexc, where="the whole lens", off="milky grey #5c5d5e, all alike"),
        detail=[
            f"Used for {where} dB in the four channel meters and in both master meters.",
            "Lit colours: the guide says 0 VU blue, +3 VU white, peak red; pictures of the first issue show the rest.",
        ],
        standard="similar: led_3mm with a flat top",
        refs=[
            ("EHERO", "off, close"),
            ("EFLAT", "off, from above"),
            ("B1LED", "lit, first issue"),
            ("AFLIT", "lit master meters, first issue"),
            ("G9", "names the colours"),
        ],
        build=["Flat round lens that stands a little out of the floor, thin dark gap round it."],
        unknown=["lit picture of a Mk2: none found"],
    )

# ---- faders ----------------------------------------------------------------------------------------------------------------
for cap_id, cap_name, cap_type, c_h, c_u, cap_on in (
    ("fader_cap", "Fader cap, four channel faders", "channel_fader", 15.0, 1.6, "the floor of the fader field"),
    ("crossfader_cap", "Crossfader cap, the same moulding", "crossfader", 15.0 + 1.4, 1.6 + 1.4, "the faceplate"),
):
    P.part(
        cap_id,
        cap_name,
        "fader_cap",
        dict(
            cap=dict(
                w=hero(20.1, "long side at the foot", 0.25),
                d=hero(10.9, "short side at the foot", 0.3),
                h=hero(c_h, "top of the cap above " + cap_on, 0.35),
                color="#17171a",
                finish="satin",
                shape="fin",
                line=True,
                line_color="#c8202a",
            )
        ),
        dims=dict(
            underside_above_faceplate=hero(c_u, "gap under the cap", 0.4),
            top_w=hero(19.0, "top, long side", 0.3),
            top_d=hero(5.9, "flat top between its two edges", 0.4),
            stripe_w=flat(0.95, "red line along the middle of the top, over both ends and down", 0.2),
            stripe_groove_w=flat(0.3, "thin dark line on both sides of it", 0.15),
        ),
        profile=dict(
            kind="outlines",
            what="wide = the long side, narrow = seen from the end, heights above the faceplate for the crossfader, above the floor of the fader field for the channels",
            wide=[[-10.05, c_u], [10.05, c_u], [9.55, c_h - 0.35], [9.35, c_h], [-9.35, c_h], [-9.55, c_h - 0.35]],
            narrow=[
                [-10.9 / 2, c_u],
                [10.9 / 2, c_u],
                [5.9 / 2 + 0.3, c_h - 0.5],
                [5.9 / 2 - 0.2, c_h],
                [0.2 - 5.9 / 2, c_h],
                [-0.3 - 5.9 / 2, c_h - 0.5],
            ],
            c="photo",
            src="EHERO+SIGR2",
            tol=0.3,
        ),
        look=dict(type=cap_type),
        material="black plastic",
        colour="#17171a",
        finish="satin black, red line",
        detail=[
            "The same moulding on all four channel faders and on the crossfader; the crossfader cap stands turned by 90 degrees and 1.4 mm higher over its surface.",
            "All four sides are flat and lean inward; a small soft edge round the top.",
            "The red line crosses the top along its long side and runs down both ends.",
        ],
        motion=dict(
            kind="slide",
            travel_mm=(
                pub(45, "M2TXT", "channel faders")
                if cap_type == "channel_fader"
                else est(45, "the slot is 52.3 long, less the stem", 3)
            ),
        ),
        mount="pushed on the fader stem",
        refs=[
            ("EHERO", "channel and crossfader caps close"),
            ("EFLAT", "from above"),
            ("EFRONTD", "seen from the front"),
            ("SIGR2", "the same cap on the two.valve signature edition, end outline"),
            ("SIGTOP2", "the same cap, close"),
            ("MSXF", "the same cap with a white line"),
        ],
        build=["Body = overlap of the two outlines.", "Round all edges 0.5 mm.", "Inlay the red line."],
        unknown=["underside of the cap"],
    )
P.part(
    "fader_stem",
    "Channel fader stem",
    "lever",
    dict(
        w=est(1.2, "usual flat stem, thin across the slot", 0.4),
        d=est(4.0, "usual for a 45 mm fader", 1),
        h=est(8.0, "from the slot into the cap", 2),
    ),
    look=dict(type="stem"),
    material="steel",
    colour="#8b8b8d",
    finish="bare metal",
    detail=["Hardly seen: only in the gap under the cap."],
    refs=[("EHERO", "gap under the cap"), ("EFLAT", "slot and cap")],
    build=["Flat strip through the slot into the cap."],
    unknown=["true size"],
)
P.part(
    "fader_unit",
    "Channel fader, 45 mm, under the faceplate",
    "fader_slot",
    dict(
        w=est(13.0, "usual body", 4), d=pub(77.0, "M2TXT", "a 45 mm fader; body about 75 to 80 long", 5), h=est(12.0, "usual", 5)
    ),
    dims=dict(mounting_screw_pitch=top(65.0, "screws at y 200 and 265", 0.2)),
    look=dict(type="fader_body"),
    material="metal and plastic",
    colour="#121213",
    finish="dark",
    detail=["Hidden: only darkness shows in the 3 mm slot."],
    refs=[("EFLAT", "slot"), ("M2TXT", "45 mm fader"), ("G9", "says the faders are damped")],
    build=["Dark box under the slot."],
    unknown=["make"],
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
        ("EREAR", "on the measured unit"),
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
        ("EREAR", "on the measured unit"),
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
        ("EREAR", "on the measured unit"),
    ],
    build=[
        "Black ring 10.4 / 9.0 mm with a rounded edge.",
        "Gold bush with two steps down to 6.43 mm, dark inside, a gold spring on one side.",
    ],
    unknown=["maker and part number"],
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
        ("EREAR", "on the measured unit, leaning"),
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


P.part(
    "xlr_female",
    "XLR female socket with latch (mic in)",
    "socket",
    dict(
        dia=rear(21.8, "round black collar", 0.2),
        protrude=photo(1.2, "EREAR", "collar in front of the panel, taken from the male socket beside it", 0.5),
    ),
    dims=dict(
        insert_dia=photo(15.2, "EREAR", "round insert with three holes", 0.5),
        pin_hole_count=rear(3, "drawn", 0),
        pin_hole_dia=photo(2.9, "EREAR", "dark holes", 0.3),
        pin_circle_r=rd(4.05, "XLR contacts; seen from behind at the left, the top and the bottom", 0.3),
        latch_w=photo(8.6, "EREAR", "metal latch at the right, seen from behind", 0.6),
        latch_h=photo(9.9, "EREAR", "metal latch", 0.6),
        screw_dx=rear(9.9, "screw to centre, both ways", 0.3),
    ),
    profile=dict(
        kind="revolve",
        what="collar, heights count outward from the panel",
        rz=[[10.95, 0], [10.95, 0.95], [10.7, 1.2], [9.9, 1.2], [8.75, 0.3], [7.6, -0.4], [0, -0.4]],
        base="rear panel",
        c="photo",
        src="EREAR+EREARD",
        tol=0.5,
    ),
    look=dict(type="socket", style="xlr_female"),
    material="black plastic housing, bright metal latch",
    colour="#29292b",
    finish="satin black; latch bright nickel",
    detail=[
        "Turned 90 degrees like the two male sockets: the latch lies at the right (seen from behind) and carries the moulded word PUSH.",
        "Three contact holes in a round insert.",
        "Two small Pozidriv screws hold it: upper right and lower left.",
        "Only on the Mk2 and on units with a microphone input.",
    ],
    standard="xlr_female_pcb_neutrik_a_latch",
    refs=[("EREAR", "socket, latch and screws"), ("EREARD", "outline"), ("E6REAR", "sockets of the elara.6")],
    build=["Collar ring, insert with three holes 2.9 mm, latch plate 0.9 mm thick at the right."],
    unknown=["how far the latch stands out"],
)
P.part(
    "mic_key",
    "Mic select key, small and blue",
    "button",
    dict(
        w=photo(3.4, "EREAR", "blue square", 0.3),
        d=photo(3.4, "EREAR", "height on the wall", 0.3),
        hgt=photo(3.4, "EREAR", "height on the wall", 0.3),
        protrude=est(0.0, "the guide calls it a recessed button; taken level with the panel", 0.8),
    ),
    dims=dict(opening=photo(4.2, "EREAR", "dark square gap round it", 0.4)),
    look=dict(type="button", style="unlit", shape="square", cap_color="#1f93e0"),
    material="blue plastic",
    colour="#1f93e0",
    finish="satin",
    detail=[
        "Stands in the gap of the printed frame below the sockets of channel one; the guide calls it recessed.",
        "Switches channel one between RIAA and microphone.",
    ],
    motion=dict(kind="press", axis="y", travel_mm=est(1.5, "small slide or push switch", 1.0), latching=True),
    refs=[("EREAR", "colour, size and place"), ("EREARD", "place"), ("G12", "p.13 says what it does")],
    build=["Small rounded block."],
    unknown=["how deep it lies"],
)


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


# knobs: turned body, white bar on the top (it points to the rear at 0 degrees)
for id in ("knob_small", "knob_medium", "knob_large"):
    rz_, (bw, bl, rt, hh) = P.parts[id].pop("_rz"), P.parts[id].pop("_bar")
    shape(id, dict(rz=rz_), dict(box=[bw, bl, 0.03], at=[0, round(-(rt - BEV[id] - bl / 2), 3), hh], colour="#f2f3f4"))
shape("pot_nut", dict(xy=hexagon(11.5), h=1.9), dict(rz=ring_of(3.0, 4.4, 0.0, 2.5)))
# foot: rubber body with its recess, screw head in the middle
shape(
    "foot",
    dict(rz=P.parts["foot"]["profile"]["rz"]),
    dict(rz=[[0, 4.0], [1.8, 4.15], [3.0, 4.5], [3.7, 5.0], [3.85, 5.5], [0, 5.5]], colour="#050506"),
)

# screws
shape(
    "plate_screw",
    dict(rz=[[0, 0], [1.5, 0], [2.5, 1.2], [2.6, 1.35], [2.6, 1.6], [2.45, 1.7], [0, 1.7]], metal=True),
    dict(xy=hexagon(2.0), h=2, at=[0, 0, 0.5], cut=True),
)
shape(
    "fader_screw",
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
shape("side_screw", *P.parts["fader_screw"]["profile"]["solids"])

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
PH63, PH35 = [193.2, 38.9], [189.1, 57.0]  # phones sockets, x and z above the desk
shape(
    "case",
    dict(pts=[[round(x, 3), round(z, 3)] for x, z in low], d=round(Df - 2.4, 2), at=[0, -1.2, 0]),
    dict(ball=4.8, at=[round(2.4 - Wf / 2, 2), round(Df / 2 - 2.4, 2), Zf]),
    dict(ball=4.8, at=[round(Wf / 2 - 2.4, 2), round(Df / 2 - 2.4, 2), Zf]),
    dict(pts=[[round(x - Wf / 2, 3), z] for x, z in front_sheet], d=T, at=[0, round(Df / 2 - T / 2, 2), 0]),
    dict(cyl=[9.6, 6], at=[round(PH63[0] - Wf / 2, 2), Df / 2 - 3, PH63[1]], axis=[0, 1, 0], cut=True),
    dict(cyl=[6.0, 6], at=[round(PH35[0] - Wf / 2, 2), Df / 2 - 3, PH35[1]], axis=[0, 1, 0], cut=True),
    dict(pts=low_front, d=Wf - 4.8, turn=90),
    dict(
        pts=up_front, d=round(SLOT_X[1] - SLOT_X[0] - 1.0, 2), at=[round((SLOT_X[0] + SLOT_X[1]) / 2 - Wf / 2, 2), 0, 0], turn=90
    ),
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
SIDE_SCREWS = [[6.3, 68.7], [6.7, 23.1]]
vents_ = [circle(2.7 / 2, wy(y0 + (y1 - y0) * k / (n - 1)), wz(z), 20) for z, n, y0, y1 in SIDE_ROWS for k in range(n)]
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

# rear panel with its holes: x and y from the middle of the panel (seen from behind)
XLRS = dict(l=(211.04, 56.05), r=(211.04, 26.05))
MIC = (26.0, 24.0)
RCAS = [(x + dx, z) for x in (132.0, 99.0, 66.0, 33.0) for dx in (0, -14.0) for z in (63.95, 49.97)] + [
    (178.16, 23.05),
    (164.2, 23.05),
]
JACKS = dict(aux_return=(164.1, 63.95, 48.8), booth=(118.0, 35.93, 20.95), aux_out=(85.05, 35.93, 20.95))
DC, MICKEY, POST, INSERT = [144.5, 23.0], [32.1, 41.0], (58.9, 28.3), (162.7, 38.35)
hole_at = lambda x, z, r: circle(r, round(xb(x) - 115.0, 2), round(47.0 - z, 2))
rear_holes = (
    [hole_at(*q, 11.2) for q in (*XLRS.values(), MIC)]
    + [hole_at(*q, 5.1) for q in RCAS]
    + [hole_at(x, z, 5.3) for x, a, b in JACKS.values() for z in (a, b)]
    + [hole_at(*INSERT, 3.0)]
)
square = lambda x, z, w, h: [
    [round(xb(x) + a * w / 2 - 115.0, 2), round(47.0 - z + b * h / 2, 2)] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))
]
rear_holes += [square(*DC, 11.8, 9.7), square(*MICKEY, 4.2, 4.2)]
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


# faceplate: two layers, x and y from the middle of the plate; the upper one has the field and the meter slots
def bean(x, y, w, d, n=10):
    r = d / 2
    q = [(x + w / 2 - r + r * math.sin(math.pi * i / n), y - r * math.cos(math.pi * i / n)) for i in range(n + 1)] + [
        (x - w / 2 + r - r * math.sin(math.pi * i / n), y + r * math.cos(math.pi * i / n)) for i in range(n + 1)
    ]
    return [[round(u, 3), round(v, 3)] for u, v in q]


PLATE_HOLES = []  # filled when the controls are placed: outline on the faceplate


def finish_plate():
    c = lambda pts, k=0.0: [[round(x - Wf / 2, 3), round(min(y, Df + 5) - Df / 2, 3)] for x, y in pts]
    out = lambda k: [[a * (Wf / 2 - k), b * (Df / 2 - k)] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    inside = [q for q in PLATE_HOLES]
    deep, md = float(SUNK), float(P.parts["top_cover"]["dims"]["meter_slot_depth"])
    outer = c(field() + [])
    body = [dict(xy=out(0), h=3.0), dict(inset=[[0, 0], [1.0, 1.0]], w=Wf, d=Df, r=1.3, at=[0, 0, 3.0])]
    body.append(dict(xy=c([[x, y] for x, y in field()]), h=5, at=[0, 0, round(4 - deep, 2)], cut=True))
    for y in METER["ys"]:
        body.append(dict(xy=c(bean(METER["x"], y, METER["w"], METER["d"])), h=5, at=[0, 0, round(4 - md, 2)], cut=True))
    body.append(
        dict(
            rz=[[0, 0], [3.6, 0], [5.75, 2.15], [5.75, 3], [0, 3]],
            at=[round(204.2 - Wf / 2, 2), round(141.5 - Df / 2, 2), 1.9],
            cut=True,
        )
    )  # cone round the Split key
    body += [dict(xy=c(q), h=12, at=[0, 0, -4], cut=True) for q in inside]
    shape("top_cover", *body, base="underside of the plate")


# keys
rz_down = lambda id, z: [[0, z], [P.parts[id]["profile"]["rz"][0][0], z]] + P.parts[id]["profile"]["rz"][1:]
shape("key_pre", dict(rz=rz_down("key_pre", -3)))
shape("key_riaa", dict(rz=rz_down("key_riaa", -2.5), alpha=0.35), dict(box=[3.0, 3.0, 2.4], at=[0, 0, -2.4], colour="#3a3a3c"))
shape("key_split", dict(rz=rz_down("key_split", -3)))
shape("key_power", dict(rz=rz_down("key_power", -3)))
shape("cue_key", dict(rz=rz_down("cue_key", -1)))
shape(
    "toggle",
    dict(rz=ring_of(1.95, 2.97, -2.0, 0.15)),
    dict(box=[0.8, 0.75, 4], at=[2.8, 0, -2.0], cut=True),
    dict(cyl=[3.9, 0.3], at=[0, 0, -2.0], colour="#0a0a0b"),
    dict(rz=[[0, -1.7], [0.9, -1.7]] + P.parts["toggle"]["profile"]["rz"][4:]),
)

# fader cap: both outlines together, edges rounded, line let in over the top and both ends
FD_, FT = 10.9, 5.9
for cap_id, FU, FH in (("fader_cap", 1.6, 15.0), ("crossfader_cap", round(1.6 + 1.4, 2), round(15.0 + 1.4, 2))):
    shape(
        cap_id,
        dict(
            pts=[[-FD_ / 2, FU], [FD_ / 2, FU], [FT / 2 + 0.15, FH], [-FT / 2 - 0.15, FH]],
            d=30,
            turn=90,
            within=dict(pts=[[-10.05, FU], [10.05, FU], [9.5, FH], [-9.5, FH]], d=20),
            round=0.5,
        ),
        dict(
            pts=[
                [-10.07, FU],
                [-9.55, FH - 0.55],
                [-9.1, FH + 0.02],
                [9.1, FH + 0.02],
                [9.55, FH - 0.55],
                [10.07, FU],
                [9.7, FU],
                [9.2, FH - 0.75],
                [8.95, FH - 0.4],
                [-8.95, FH - 0.4],
                [-9.2, FH - 0.75],
                [-9.7, FU],
            ],
            d=0.95,
            colour="#c8202a",
        ),
    )
shape("fader_stem", dict(box=[1.2, 4.0, 8.0]))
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
# XLR female: round black housing flush on the panel, insert with three holes, metal latch at the right (seen from behind)
shape(
    "xlr_female",
    dict(
        rz=[[8.75, -14.0], [10.95, -14.0], [10.95, 0.95], [10.7, 1.2], [9.9, 1.2], [8.75, 0.3], [8.75, -14.0]], colour="#29292b"
    ),
    dict(box=[8, 9.0, 8], at=[9.5, 0, -2.0], cut=True),
    dict(cyl=[15.2, 13.6], at=[0, 0, -14.0], colour="#2f2f31"),
    *[dict(cyl=[2.9, 8], at=[x, y, -5.0], cut=True) for x, y in ((-3.8, 0), (0, -4.05), (0, 4.05))],
    dict(cyl=[17.4, 0.4], at=[0, 0, -14.0], colour="#0b0b0c"),
    dict(
        xy=[
            [8.2, -4.3],
            [9.1, -3.9],
            [9.9, -1.9],
            [10.3, -1.7],
            [11.0, -3.2],
            [11.8, -3.9],
            [14.6, -3.9],
            [15.8, -3.2],
            [16.4, -1.8],
            [16.6, 0],
            [16.4, 3.2],
            [15.6, 5.0],
            [14.6, 5.6],
            [12.2, 5.6],
            [11.2, 4.9],
            [10.8, 3.5],
            [10.3, 3.1],
            [9.6, 3.4],
            [8.8, 5.4],
            [8.0, 5.0],
            [9.2, 2.4],
            [9.2, -1.8],
        ],
        h=0.9,
        at=[0, 0, 1.0],
        colour="#d8d0c4",
        metal=True,
    ),
)
shape("mic_key", dict(inset=[[0, -4], [0, -0.15], [0.15, 0.0]], w=3.4, d=3.4, r=0.2, colour="#1f93e0"))

# ---- places: case ----------------------------------------------------------------------------------------------------------
cx, cy = Wf / 2, Df / 2
P.place("case", "body", cx, cy, 0.0, note="the outline counts its heights from the desk")
P.place("top_cover", "faceplate", cx, cy, drw(ZT, "EREARD+EFRONTD", "underside of the faceplate", 0.3))
P.place(
    "rear_panel",
    "rear_panel",
    cx,
    photo(
        0.2 + T,
        "EREAR+SIGREAR",
        "inner side of the 1.2 mm panel; its outer face lies 0.2 mm behind the rear edge of the faceplate",
        0.5,
    ),
    rear(47.0, "centre of the panel", 0.3),
    parent="body",
    note="x and z are the centre of the panel on the rear wall",
    face="rear",
)
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{('rear_left', 'rear_right', 'front_left', 'front_right')[i]}",
        (rear if i < 2 else front)(x, "centre of the foot", 0.4),
        est(y, "25 mm from the edge, as the maker's drawing of the elara.6 gives it; no picture shows an elara.4 from below", 3),
        0.0,
        parent="body",
    )
for i, (x, y) in enumerate(
    [(6, 41), (6, 141), (6, 241), (224, 41), (224, 141), (224, 241), (45, 6), (185, 6), (45, 276), (185, 276)]
):
    P.place(
        "plate_screw",
        f"plate_screw_{i + 1}",
        top(float(x), "screw centre, the picture agrees within 0.15", 0.1),
        top(float(y), "screw centre, the picture agrees within 0.3", 0.12),
        Hf - 1.9,
        parent="faceplate",
        face="top",
        note="0.2 mm below the face, in its recess",
    )
    PLATE_HOLES.append([[x + u, y + v] for u, v in circle(3.1)])
for i, x in enumerate((151.0, 216.0)):
    P.place(
        "plate_screw",
        f"crossfader_screw_{i + 1}",
        top(x, "screw centre", 0.1),
        top(259.5, "screw centre", 0.12),
        Hf - 1.9,
        parent="faceplate",
        face="top",
        note="holds the crossfader",
    )
    PLATE_HOLES.append([[x + u, 259.5 + v] for u, v in circle(3.1)])
for i in range(4):
    for k, y in (("rear", 200.0), ("front", 265.0)):
        P.place(
            "fader_screw",
            f"ch{i + 1}.fader_screw_{k}",
            top(34.0 + 33 * i, "screw centre", 0.15),
            top(y, "screw centre", 0.15),
            ZF - 1.65,
            parent="faceplate",
            face="top",
            note="flush with the floor of the fader field",
        )
        PLATE_HOLES.append([[34.0 + 33 * i + u, y + v] for u, v in circle(2.85)])
RS = [(201.1, 66.35), (221.0, 46.45), (201.05, 36.3), (221.0, 16.5), (16.15, 33.9), (36.3, 14.1)]
for i, (x, z) in enumerate(RS):
    P.place(
        "xlr_screw",
        f"rear_screw_{i + 1}",
        photo(x, "EREAR+EREARD", "screw centre", 0.35),
        0.0,
        photo(z, "EREAR+EREARD", "screw centre", 0.4),
        parent="rear_panel",
        face="rear",
        rot=(28, 5, 12, 45, 10, 20)[i],
        note="Master Out socket" if i < 4 else "mic socket",
    )
for i, (x, z) in enumerate([(171.03, 32.3), (124.95, 56.95), (92.03, 56.9), (58.97, 56.85), (25.9, 56.9)]):
    P.place(
        "panel_screw",
        f"rear_screw_{i + 7}",
        rear(x, "screw centre", 0.2),
        0.0,
        rear(z, "screw centre", 0.3),
        parent="rear_panel",
        face="rear",
        note="rear panel",
    )
for side, x in (("left", 0.0), ("right", Wf)):
    P.place(
        "case_side",
        f"case_{side}",
        x,
        photo(round(WY, 2), WALLS, "middle of the wall", 0.5),
        photo(WZ, WALLS, "middle of the wall", 0.5),
        parent="body",
        face=side,
        mirror=side == "right" or None,
        note="outer face level with the edge of the faceplate",
    )
    for i, (y, z) in enumerate(SIDE_SCREWS):
        P.place(
            "side_screw",
            f"{side}_screw_{i + 1}",
            1.65 if side == "left" else Wf - 1.65,
            photo(y, WALLS, "screw centre", 0.6),
            photo(z, WALLS, "screw centre", 0.6),
            parent=f"case_{side}",
            face=side,
            note="flush with the wall; holds the folded side of the rear panel",
        )

# ---- places: top -----------------------------------------------------------------------------------------------------------
POSE = {
    "aux1": -117,
    "trim1": -16,
    "h1": -10,
    "m1": -11,
    "l1": -14,
    "hpf1": -139,
    "aux2": -126,
    "trim2": -4,
    "h2": -6,
    "m2": -9,
    "l2": -11,
    "hpf2": -141,
    "aux3": -132,
    "trim3": 0,
    "h3": -4,
    "m3": -5,
    "l3": -8,
    "hpf3": -145,
    "aux4": -132,
    "trim4": -2,
    "h4": 3,
    "m4": 0,
    "l4": 3,
    "hpf4": -147,
    "isoh": 4,
    "isom": 7,
    "isol": 9,
    "xover": 9,
    "master": -86,
    "booth": -92,
    "phones": -101,
    "add_mix": -167,
    "contour": -163,
}


def put_knob(kind, id, x, y, section, name, pose, label=None, **kw):
    P.put(
        "knob_" + kind,
        id,
        (top(x, "ring and shaft centre", 0.15), top(y, "ring and shaft centre", 0.15)),
        section,
        name,
        rot_deg=POSE[pose],
        label=label,
        scale=dict(dots=0),
        **kw,
    )
    PLATE_HOLES.append([[x + u, y + v] for u, v in circle(3.6)])
    if kind == "small":
        P.place("pot_nut", id + ".nut", x, y, Hf, parent="faceplate", face="top")


LEVELS = ["PK", "+9", "+6", "+3", "0", "-3", "-6", "-9", "-12", "-25"]
LCOL = ["red", "white", "white", "white"] + ["blue"] * 6
LID = ["pk", "p9", "p6", "p3", "0", "m3", "m6", "m9", "m12", "m25"]
for i, word_ in enumerate(("one", "two", "three", "four")):
    n, c, dx = i + 1, f"ch{i + 1}", 33.0 * i
    put_knob("small", f"{c}.aux", 25 + dx, 19.5, c, f"Aux send, channel {n}", f"aux{n}", "Aux", manual_ref="guide p.9")
    P.put(
        "key_pre",
        f"{c}.pre",
        (top(19.0 + dx, "key centre", 0.2), top(33.1, "key centre", 0.25)),
        c,
        f"Aux pre / post fader, channel {n}",
        label="Pre",
        manual_ref="guide p.9",
    )
    PLATE_HOLES.append([[19.0 + dx + u, 33.1 + v] for u, v in circle(3.35)])
    put_knob("small", f"{c}.trim", 25 + dx, 47.5, c, f"Trim, channel {n}", f"trim{n}", "Trim", manual_ref="guide p.9")
    P.put(
        "key_riaa",
        f"{c}.input",
        (top(18.2 + dx, "key centre", 0.2), top(61.0, "key centre", 0.25)),
        c,
        f"Input select {'mic or ' if n == 1 else ''}RIAA / Line, channel {n}",
        label="RIAA",
        sublabel="Line",
        manual_ref="guide p.9",
    )
    PLATE_HOLES.append([[18.2 + dx + u, 61.0 + v] for u, v in circle(3.9)])
    for nm, y, l, p_ in (("eq_high", 79.5, "H", "h"), ("eq_mid", 107.5, "M", "m"), ("eq_low", 135.5, "L", "l")):
        put_knob(
            "medium",
            f"{c}.{nm}",
            25 + dx,
            y,
            c,
            f"EQ {nm[3:]}, channel {n}",
            f"{p_}{n}",
            l,
            group_label="EQ",
            manual_ref="guide p.10",
        )
    put_knob("medium", f"{c}.hpf", 25 + dx, 163.5, c, f"High pass filter, channel {n}", f"hpf{n}", "HPF", manual_ref="guide p.10")
    P.put(
        "cue_key",
        f"{c}.cue",
        (top(18.2 + dx, "key centre", 0.2), top(181.5, "key centre", 0.25)),
        c,
        f"Cue, channel {n}",
        label="Cue",
        z_base=ZF,
        manual_ref="guide p.10",
    )
    PLATE_HOLES.append([[18.2 + dx + u, 181.5 + v] for u, v in circle(10.1 / 2 + 0.25)])
    P.put(
        "toggle",
        f"{c}.xf_assign",
        (flat(18.9 + dx, "bush centre", 0.2), flat(193.0, "bush centre", 0.2)),
        c,
        f"Crossfader assign X / off / Y, channel {n}",
        side_labels=["X", "Y"],
        z_base=ZF,
        manual_ref="guide p.12",
    )
    PLATE_HOLES.append([[18.9 + dx + u, 193.0 + v] for u, v in circle(3.45)])
    for k, (lab, col, lid) in enumerate(zip(LEVELS, LCOL, LID)):
        y = round(199.95 + 5.08 * k, 2)
        P.put(
            f"led_{col}",
            f"{c}.level_{lid}",
            (flat(17.6 + dx, "LED column", 0.12), flat(y, "LED row, 5.08 mm apart", 0.15)),
            c,
            f"Level LED {lab} dB, channel {n}",
            side_label=lab,
            z_base=ZF,
        )
        PLATE_HOLES.append([[17.6 + dx + u, y + v] for u, v in circle(1.7, 0, 0, 16)])
    fx, fy_ = 34.0 + dx, [254.8, 254.8, 254.8, 254.8][i]
    P.put(
        "fader_cap",
        f"{c}.fader",
        (top(fx, "slot and cap centre", 0.2), hero(fy_, "cap as on the maker's picture: fully down", 0.5)),
        c,
        f"Channel fader, channel {n}",
        slot=dict(
            x=top(fx, "slot centre", 0.15),
            y0=top(206.4, "slot end", 0.3),
            y1=top(258.7, "slot end, hidden under the cap: from the drawing", 0.4),
            w=flat(3.1, "slot width", 0.15),
        ),
        z_base=ZF,
        orientation="vertical",
        travel_mm=45,
        manual_ref="guide p.10",
    )
    PLATE_HOLES.append(
        [
            [fx + a * 1.55, y]
            for a, y in (
                (-1, 207.0),
                (-0.6, 206.5),
                (0.6, 206.5),
                (1, 207.0),
                (1, 258.1),
                (0.6, 258.6),
                (-0.6, 258.6),
                (-1, 258.1),
            )
        ]
    )
    P.place(
        "fader_stem",
        f"{c}.fader.stem",
        fx,
        fy_,
        ZF - 3.0,
        parent=f"{c}.fader",
        face="top",
        note="est: starts inside the slot, ends inside the cap",
    )
    P.place("fader_unit", f"{c}.fader.unit", fx, 232.5, ZT - 12.0, parent="body", face="top", note="hangs under the faceplate")
for nm, y in (("high", 67.5), ("mid", 107.5), ("low", 147.5)):
    put_knob(
        "large",
        f"isolator.{nm}",
        170.0,
        y,
        "isolator",
        f"Isolator {nm}",
        "iso" + nm[0],
        nm.capitalize(),
        group_label="Isolator",
        manual_ref="guide p.11",
    )
put_knob(
    "small",
    "isolator.xover",
    170.0,
    181.5,
    "isolator",
    "Isolator crossover frequency",
    "xover",
    "X-over freq",
    side_labels=["150Hz", "1 kHz"],
    manual_ref="guide p.11",
)
for nm, y, l in (
    ("master", 81.5, "Master"),
    ("booth", 120.5, "Booth"),
    ("phones", 159.5, "Phones"),
    ("add_mix", 214.5, "Add Mix"),
):
    put_knob(
        "small",
        f"master.{nm}",
        211.0,
        y,
        "master",
        {
            "master": "Master level",
            "booth": "Booth level",
            "phones": "Headphone level",
            "add_mix": "Cue / master mix in the headphones",
        }[nm],
        nm,
        l,
        manual_ref="guide p.11",
    )
P.put(
    "key_split",
    "master.split",
    (top(204.2, "key centre", 0.25), top(141.5, "key centre", 0.25)),
    "master",
    "Split cue",
    side_label="Split",
    manual_ref="guide p.12",
)
P.put(
    "key_power",
    "master.power",
    (top(144.65, "key centre", 0.25), top(12.5, "key centre", 0.3)),
    "master",
    "Power",
    manual_ref="guide p.12",
)
PLATE_HOLES += [[[204.2 + u, 141.5 + v] for u, v in circle(3.6)], [[144.65 + u, 12.5 + v] for u, v in circle(4.05)]]
put_knob(
    "small",
    "crossfader.contour",
    176.0,
    214.5,
    "crossfader",
    "Crossfader contour",
    "contour",
    "X Fade Contour",
    manual_ref="guide p.12",
)
for r, (row, y) in enumerate((("l", 31.45), ("r", 45.03))):
    for k, (lab, col, lid) in enumerate(zip(LEVELS[::-1], LCOL[::-1], LID[::-1])):
        x = round(166.25 + 5.068 * k, 2)
        P.put(
            f"led_{col}",
            f"meters.{row}_{lid}",
            (flat(x, "LED column, 5.07 mm apart", 0.12), flat(y, "LED row", 0.15)),
            "meters",
            f"Master meter {row.upper()}, {lab} dB",
            z_base=round(Hf - float(P.parts["top_cover"]["dims"]["meter_slot_depth"]), 2),
        )
        PLATE_HOLES.append([[x + u, y + v] for u, v in circle(1.7, 0, 0, 16)])
SLOT = dict(
    y=top(259.5, "slot centre", 0.15),
    x0=top(157.4, "slot end", 0.25),
    x1=top(209.75, "slot end", 0.25),
    w=top(3.3, "slot width; 3.1 on the picture", 0.25),
)
P.put(
    "crossfader_cap",
    "crossfader.fader",
    (hero(182.5, "cap as on the maker's picture", 0.4), top(259.5, "cap centre", 0.4)),
    "crossfader",
    "Crossfader",
    slot=SLOT,
    orientation="horizontal",
    manual_ref="guide p.12",
)
PLATE_HOLES.append(
    [
        [158.1, 257.95],
        [209.1, 257.95],
        [209.7, 258.6],
        [209.7, 260.4],
        [209.1, 261.05],
        [158.1, 261.05],
        [157.5, 260.4],
        [157.5, 258.6],
    ]
)
P.place(
    "crossfader_stem",
    "crossfader.stem",
    182.5,
    259.5,
    Hf - 1.6,
    parent="crossfader.fader",
    face="top",
    note="est: starts inside the slot, ends inside the cap",
)
P.place(
    "crossfader_unit",
    "crossfader.unit",
    183.5,
    259.5,
    Hf - 4.2 - 45.0,
    parent="body",
    face="top",
    note="hangs under the faceplate; only a strip shows in the slot",
)
finish_plate()

# ---- places: front and rear -------------------------------------------------------------------------------------------------
P.put(
    "phones_jack_35",
    "front.phones_35",
    (front(PH35[0], "socket centre", 0.3), front(PH35[1], "socket centre above the desk", 0.4)),
    "front",
    "Headphones, 3.5 mm",
    face="front",
)
P.put(
    "phones_jack",
    "front.phones",
    (front(PH63[0], "socket centre", 0.3), front(PH63[1], "socket centre above the desk", 0.4)),
    "front",
    "Headphones, 6.35 mm",
    face="front",
)
X = lambda v: rear(v, "centre", 0.2)
Z = lambda v: rear(v, "centre", 0.3)
for nm, (x, z) in XLRS.items():
    P.put(
        "xlr_male",
        f"rear.master_{nm}",
        (X(x), Z(z)),
        "rear",
        f"Master Out {nm.upper()}",
        face="rear",
        label="Master Out",
        sublabel=nm.upper(),
    )
for key, what, label in (
    ("aux_return", "Aux Return / Insert", "Aux Return / Insert"),
    ("booth", "Booth out", "Booth out"),
    ("aux_out", "Aux out", "Aux out"),
):
    x, za, zb = JACKS[key]
    for nm, z in (("l", za), ("r", zb)):
        P.put(
            "jack_rear",
            f"rear.{key}_{nm}",
            (X(x), Z(z)),
            "rear",
            f"{what} {nm.upper()}",
            face="rear",
            label=label,
            sublabel=nm.upper(),
        )
for nm, x in (("l", 178.16), ("r", 164.2)):
    P.put(
        "rca",
        f"rear.record_{nm}",
        (X(x), Z(23.05)),
        "rear",
        f"Record Out {nm.upper()}",
        face="rear",
        label="Record Out",
        sublabel=nm.upper(),
    )
for ch, word_, xl in ((4, "four", 132.0), (3, "three", 99.0), (2, "two", 66.0), (1, "one", 33.0)):
    for kind, z in (("RIAA", 63.95), ("Line", 49.97)):
        for nm, x in (("l", xl), ("r", xl - 14.0)):
            P.put(
                "rca",
                f"rear.ch{ch}_{kind.lower()}_{nm}",
                (X(x), Z(z)),
                "rear",
                f"Channel {word_} {kind} {nm.upper()}",
                face="rear",
                label=word_,
                sublabel=kind,
            )
P.put("xlr_female", "rear.mic", (X(MIC[0]), Z(MIC[1])), "rear", "Mic input, channel one", face="rear")
P.put(
    "mic_key",
    "rear.mic_key",
    (photo(MICKEY[0], "EREAR", "centre of the key", 0.3), photo(MICKEY[1], "EREAR", "centre of the key", 0.4)),
    "rear",
    "Mic select, channel one",
    face="rear",
)
P.put(
    "ground_post",
    "rear.ground",
    (photo(POST[0], "EREAR+EREARD", "centre of the nut", 0.25), photo(POST[1], "EREAR+EREARD", "centre of the nut", 0.3)),
    "rear",
    "Earth post",
    face="rear",
)
P.put("key_insert", "rear.insert_on", (X(INSERT[0]), Z(INSERT[1])), "rear", "Insert On", face="rear", label="Insert On")
P.put(
    "dc_socket",
    "rear.dc",
    (photo(DC[0], "EREAR+EREARD", "middle of the face", 0.3), photo(DC[1], "EREAR+EREARD", "middle of the face", 0.4)),
    "rear",
    "DC inlet, 18 V",
    face="rear",
    label="DC-18V",
    sublabel="18W MAX",
)
P.put(
    "cable_clip",
    "rear.cable_clip",
    (photo(146.1, "EREAR", "middle of the clip", 0.4), photo(38.0, "EREAR", "middle of the clip", 0.4)),
    "rear",
    "Cable clip",
    face="rear",
    rot_deg=6.5,
)
P.put("serial_label", "rear.serial", (X(58.8), Z(15.75)), "rear", "Serial number", face="rear", label="Serial Number")


# ---- printing: top ----------------------------------------------------------------------------------------------------------
WHITE = "#e6e8ea"
WD = read(
    "words.json"
)  # tight boxes of every word, read on the straight picture and set on the drawing with the twelve screws (0.13 mm)
for k in ("cue4",):
    WD[k] = [round(WD["cue3"][0] + 33.0, 2), WD["cue3"][1], round(WD["cue3"][2] + 33.0, 2), WD["cue3"][3]]
WD["mt1_0"][0] = 165.12
for k in [f"mt{r}_{i}" for r in (0, 1) for i in range(5)] + [f"lv{i}" for i in range(5, 10)]:
    WD[k][0] = round(WD[k][0] - 0.95, 2)  # the minus sign in front of the figure
PRINT_DX, PRINT_DY = 0.12, -0.2  # the whole print sits that much beside the holes on the pictured unit
line = lambda pts, w, what, src="EFLAT", face="top": P.print(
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


def word(k, t, **kw):
    a = WD[k]
    P.text(t, box(*a), color=WHITE, style="bold", **kw)


def ring(x, y, r, arcs, w, what):
    P.print(
        "printed_arc",
        around(x, y, r + w / 2),
        "EFLAT+ETOP",
        centre=[round(x, 2), round(y, 2)],
        r_outer=round(r + w / 2, 3),
        arcs=[dict(a0=a, a1=b, w0=w, w1=w) for a, b in arcs],
        color=WHITE,
        angles=CLOCK,
        what=what,
    )


def dot(x, y, dia, what, open_line=None):
    if open_line:
        P.print(
            "printed_arc",
            around(x, y, dia / 2),
            "EFLAT",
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
            "EFLAT",
            points=[[round(x, 2), round(y, 2)]],
            dot_mm=dia,
            color=WHITE,
            what=what,
        )


def scale_ring(x, y, r, what, open_end=False):
    x, y = x + PRINT_DX, y + PRINT_DY
    ring(x, y, r, [(-149.5, 149.5 - 4.5 * open_end)], 0.55, what + ", open at the front")
    for s in (-1, 1):
        a = math.radians(149.9 * s)
        o = open_end and s > 0
        dot(
            x + r * math.sin(a),
            y - r * math.cos(a),
            1.95 if o else 1.85,
            "end " + ("ring" if o else "dot") + " of the scale",
            0.45 if o else None,
        )


for i in range(4):
    dx, x0 = 33.0 * i, 25.0 + 33.0 * i
    for k, t in (
        ("aux", "Aux"),
        ("pre", "Pre"),
        ("trim", "Trim"),
        ("riaa", "RIAA"),
        ("line", "Line"),
        ("h", "H"),
        ("m", "M"),
        ("l", "L"),
        ("cue", "Cue"),
    ):
        word(f"{k}{i + 1}", t)
    scale_ring(x0, 19.5, 8.62, "Aux scale ring")
    scale_ring(x0, 47.5, 8.62, "Trim scale ring")
    for y in (79.5, 107.5, 135.5):
        px, py = x0 + PRINT_DX, y + PRINT_DY
        ring(px, py, 9.4, [(5.5, 354.5)], 0.55, "EQ scale ring, a small gap at the middle position")
        line(
            [(px - 2.45, py - 9.1), (px - 1.18, py - 11.35), (px + 1.42, py - 11.35), (px + 2.75, py - 9.0)],
            0.6,
            "roof over the gap: middle mark of the EQ ring",
        )
        if i < 3:
            wy_ = py - 0.12
            up = lambda u, v: (px + 16.42 + u, wy_ + v)
            q = [
                (px + 9.65, wy_),
                up(-3.15, 0),
                up(-2.75, -0.2),
                up(-2.5, -0.6),
                up(-2.3, -1.1),
                up(-2.1, -1.1),
                up(-1.85, 0.2),
                up(-1.65, 1.0),
                up(-1.5, 1.0),
                up(-1.3, -0.4),
                up(-1.12, -1.6),
                up(-0.95, -1.6),
                up(-0.65, 0.8),
                up(-0.5, 1.8),
                up(-0.32, 1.8),
                up(-0.1, -0.8),
                up(0.05, -2.3),
                up(0.2, -2.3),
                up(0.5, 0.6),
                up(0.68, 1.9),
                up(0.85, 1.9),
                up(1.05, -0.3),
                up(1.2, -1.6),
                up(1.38, -1.6),
                up(1.65, 0.3),
                up(1.8, 0.95),
                up(1.98, 0.95),
                up(2.2, -0.4),
                up(2.4, -1.05),
                up(2.6, -1.0),
                up(2.9, -0.5),
                up(3.3, -0.15),
                up(3.7, 0),
                (px + 23.35, wy_),
            ]
            line(q, 0.5, "wave sign that links two EQ rings: a flat line with five waves in the middle")
    scale_ring(x0, 163.5, 9.42, "HPF scale ring", open_end=True)
    gx, gy = 12.1 + dx, 0.0
    line([(gx - 2.2, 59.5), (gx + 2.2, 59.5)], 0.45, "icon: key up, ground line")
    line(
        [(gx - 1.18, 59.5), *corner(gx - 0.6, 58.15, 0.58, -90, 0), *corner(gx + 0.6, 58.15, 0.58, 0, 90), (gx + 1.18, 59.5)],
        0.45,
        "icon: key up, key",
    )
    line([(gx - 2.2, 63.93), (gx + 2.2, 63.93)], 0.45, "icon: key down, ground line")
    line(
        [(gx - 1.18, 63.93), *corner(gx - 0.68, 63.45, 0.5, -90, 0), *corner(gx + 0.68, 63.45, 0.5, 0, 90), (gx + 1.18, 63.93)],
        0.45,
        "icon: key down, key",
    )
word("mic", "Mic/")
for k, t in (
    ("eq", "EQ"),
    ("hpf", "HPF"),
    ("x", "X"),
    ("y", "Y"),
    ("high", "High"),
    ("mid", "Mid"),
    ("low", "Low"),
    ("isolator", "Isolator"),
    ("hz", "150Hz"),
    ("khz", "1 kHz"),
    ("xover", "X-over freq"),
    ("master", "Master"),
    ("booth", "Booth"),
    ("split", "Split"),
    ("phones", "Phones"),
    ("addmix", "Add Mix"),
    ("xfade", "X Fade Contour"),
    ("X", "X"),
    ("Y", "Y"),
    ("L", "L"),
    ("R", "R"),
):
    word(k, t)
P.text("◀", box(*WD["tl"]), color=WHITE, what="solid triangle beside the toggle")
P.text("▶", box(*WD["tr"]), color=WHITE, what="solid triangle beside the toggle")
for k, t in enumerate(LEVELS):
    word(f"lv{k}", t)
    for r in (0, 1):
        word(f"mt{r}_{9 - k}", t)
for y in (67.5, 107.5, 147.5):
    px, py = 170.0 + PRINT_DX, y + PRINT_DY - 0.1
    ring(
        px,
        py,
        13.5,
        [(10.7, 150.7)] + [(a - 6.6, a + 6.6) for a in (215.8, 234.1, 252.3, 270.7, 289.1, 307.5, 326.0, 344.0)],
        1.07,
        "isolator scale: eight dashes (cut) and a solid band (boost)",
    )
    dot(px + 0.12, py - 13.55, 2.65, "open ring at the middle position", 0.62)
    line([(159.4, y + 14.82), (162.13, y + 14.82)], 0.8, "minus sign of the isolator scale")
    line([(178.0, y + 14.85), (180.85, y + 14.85)], 0.8, "plus sign of the isolator scale, lying bar")
    line([(179.42, y + 13.42), (179.42, y + 16.28)], 0.8, "plus sign of the isolator scale, standing bar")
for x, y, what in (
    (170.0, 181.5, "X-over"),
    (211.0, 81.5, "Master"),
    (211.0, 120.5, "Booth"),
    (211.0, 159.5, "Phones"),
    (211.0, 214.5, "Add Mix"),
    (176.0, 214.5, "Contour"),
):
    scale_ring(x, y, 8.62, what + " scale ring")
line([(193.9, 67.6), (193.95, 175.4)], 0.55, "divider between isolator and master section")
dot(193.85, 67.45, 2.15, "upper end of the divider")
dot(193.9, 175.65, 2.15, "lower end of the divider")
line(
    [(157.6, 168.8), *corner(153.6, 170.2, 1.4, 0, -90), *corner(153.6, 192.5, 1.4, -90, -180), (156.9, 193.9)],
    0.55,
    "bracket that links the word Isolator with X-over freq",
)
dot(158.45, 168.8, 2.1, "upper end of the bracket")
dot(157.6, 193.95, 2.1, "lower end of the bracket")
ring(154.95, 11.75, 2.12, [(33, 327)], 0.62, "power sign, open ring")
line([(154.95, 8.6), (154.95, 12.2)], 0.68, "power sign, stroke")
line([(166.35, 221.55), (168.25, 223.35)], 0.62, "icon: soft crossfader curve (a cross), first bar")
line([(166.35, 223.35), (168.25, 221.55)], 0.62, "icon: soft crossfader curve (a cross), second bar")
line([(183.8, 221.65), (187.9, 221.65)], 0.62, "icon: sharp crossfader curve, top bar")
line([(184.95, 221.9), (184.2, 223.25)], 0.6, "icon: sharp crossfader curve, left foot")
line([(186.75, 221.9), (187.5, 223.25)], 0.6, "icon: sharp crossfader curve, right foot")
for k in range(18):
    x, h0, h1 = 157.75 + 3.036 * k, 1.25 + 0.1753 * k, 4.11 - 0.1688 * k
    P.print(
        "printed_fill",
        [round(x - 0.64, 2), round(256.08 - h0, 2), round(x + 0.64, 2), 256.08],
        "EFLAT",
        color=WHITE,
        corner_r=0.1,
        what="crossfader scale, rear row: grows toward Y",
    )
    P.print(
        "printed_fill",
        [round(x - 0.64, 2), 263.02, round(x + 0.64, 2), round(263.02 + h1, 2)],
        "EFLAT",
        color=WHITE,
        corner_r=0.1,
        what="crossfader scale, front row: grows toward X",
    )
P.brand([180.0, 11.0, 224.0, 19.8], "EFLAT", "product name with its version mark")
P.brand(
    [2.5, 267.3, 18.9, 280.0],
    "EFLAT",
    "maker badge: a shallow recess with rounded corners and white cut letters; leave the recess blank",
)

# ---- printing: rear (x as on the top, z above the desk) ------------------------------------------------------------------------
RW = read("rwords.json")  # tight boxes read on the straight rear picture and set on the drawing with its screws (0.27 mm)
ry = lambda z: Hf - z  # the helper functions below count down from the top face and from the viewer's left
rrect = lambda a: [round(xb(a[2]), 2), round(Hf - a[3], 2), round(xb(a[0]), 2), round(Hf - a[1], 2)]
for k, t in (
    ("masterout", "Master Out"),
    ("auxret", "Aux Return / Insert"),
    ("four", "four"),
    ("three", "three"),
    ("two", "two"),
    ("one", "one"),
    ("L1", "L"),
    ("R1", "R"),
    ("L2", "L"),
    ("R2", "R"),
    ("recout", "Record Out"),
    ("recL", "L"),
    ("recR", "R"),
    ("insert", "Insert On"),
    ("RETURN", "RETURN"),
    ("INSERT", "INSERT"),
    ("boothL", "L"),
    ("boothR", "R"),
    ("auxL", "L"),
    ("auxR", "R"),
    ("booth", "Booth"),
    ("bout", "out"),
    ("aux", "Aux"),
    ("aout", "out"),
    ("dc", "DC-18V"),
    ("max", "18W MAX"),
    ("serial", "Serial Number"),
):
    P.text(t, box(*RW[k], src="EREAR", tol=0.3), face="rear", color=WHITE, style="bold")
P.text(
    "Only use the power supply shipped with the mixer.",
    box(97.2, 13.3, 133.9, 14.9, "EREAR", tol=0.4),
    face="rear",
    color=WHITE,
    style="bold",
)
P.text(
    "Using any other supply could cause poor operation or damage.",
    box(88.7, 11.4, 133.9, 13.0, "EREAR", tol=0.4),
    face="rear",
    color=WHITE,
    style="bold",
)
for k in range(4):
    for w_, t in (("riaa", "RIAA"), ("line", "Line")):
        r = RW[f"{w_}{k + 1}"]
        P.print(
            "printed_text",
            r,
            "EREAR",
            face="rear",
            text=t,
            size_mm=round(r[2] - r[0], 2),
            rotate=90,
            color=WHITE,
            style="bold",
            what="turned: reads from the bottom to the top",
        )
BARS = [(xb(x), ry(z), 1) for x in (125.0, 92.0, 59.0, 26.0) for z in (63.95, 49.97)] + [
    (xb(171.18), ry(23.05), 1),
    (xb(164.1), ry(56.4), 0),
    (xb(118.0), ry(28.45), 0),
    (xb(85.05), ry(28.45), 0),
]
for bx, by, flat_lying in BARS:
    hollow = [
        [round(11.35 - math.sqrt(9.3**2 - v * v), 3), v] for v in (2.9, 2.4, 1.8, 1.2, 0.6, 0.0, -0.6, -1.2, -1.8, -2.4, -2.9)
    ]
    q = hollow + [[-u, v] for u, v in reversed(hollow)]
    q = [[round(xb(bx + (u if flat_lying else v)), 2), round(Hf - (by + (v if flat_lying else u)), 2)] for u, v in q]
    a, b = (2.52, 2.9) if flat_lying else (2.9, 2.52)
    P.print(
        "printed_fill",
        rrect([bx - a, by - b, bx + a, by + b]),
        "EREAR+EREARD",
        face="rear",
        color=WHITE,
        corner_r=0.05,
        outline=q,
        concave_ends_r=9.3,
        what="white bar that links left and right; its two ends are hollow round the sockets",
    )


def rline(pts, w, what, src="EREAR", dx=0.0, dy=0.0):
    line([(xb(x + dx), Hf - y - dy) for x, y in pts], w, what, src, "rear")


def rtext(t, r, src="EREAR", dx=0.0, dy=0.0, **kw):
    q = rrect([r[0] + dx, r[1] + dy, r[2] + dx, r[3] + dy])
    P.print("printed_text", q, src, face="rear", text=t, size_mm=round(q[3] - q[1], 2), color=WHITE, style="bold", **kw)


def rarc(x, y, r, a0, a1, w, what):
    """arc on the rear; angles as the viewer behind the unit sees them: 0 = up, clockwise"""
    P.print(
        "printed_arc",
        rrect([x - r - w / 2, y - r - w / 2, x + r + w / 2, y + r + w / 2]),
        "EREAR",
        face="rear",
        centre=[round(xb(x), 2), round(Hf - y, 2)],
        r_outer=round(r + w / 2, 3),
        arcs=[dict(a0=-a1, a1=-a0, w0=w, w1=w)],
        color=WHITE,
        angles="0 = up, counted toward larger x",
        what=what,
    )


# frame round the eight pairs of phono sockets; its lower bar is broken where the blue mic key stands
FL, FR, FU_, FD2 = 143.0, 11.25, 71.05, 42.85
for p, q in (
    ((FL, FU_ - 1.0), (FL, FD2 + 1.0)),
    ((FL - 1.0, FU_), (FR + 1.0, FU_)),
    ((FR, FU_ - 1.0), (FR, FD2 + 1.0)),
    ((FL - 1.0, FD2), (34.7, FD2)),
    ((28.5, FD2), (FR + 1.0, FD2)),
):
    line([p, q], 0.85, "frame round the channel inputs", "EREAR", "rear")
for x, z in ((FL, FU_), (FL, FD2), (FR, FU_), (FR, FD2)):
    P.print(
        "printed_arc",
        [x - 1.05, z - 1.05, x + 1.05, z + 1.05],
        "EREAR",
        face="rear",
        centre=[x, z],
        r_outer=1.05,
        arcs=[dict(a0=0, a1=360, w0=0.5, w1=0.5)],
        color=WHITE,
        what="open ring at the corner of the frame",
    )
# signal-flow signs beside the insert key and the aux return sockets: the same as on the two.valve, moved to their place here
for (x0, y0, x1, y1), tip, dx, dy in (
    ((68.2, 18.6, 69.65, 21.95), (69.0, 22.1, 23.75), -22.1, 1.9),
    ((65.7, 47.0, 67.1, 49.85), (66.55, 50.25, 51.85), -19.75, 2.3),
):
    P.print(
        "printed_frame",
        rrect([x0 + dx, y0 + dy, x1 + dx, y1 + dy]),
        "EREAR",
        face="rear",
        line_mm=0.35,
        corner_r=0.1,
        color=WHITE,
        what="icon: key",
    )
    rline(
        [(tip[0] - 0.7, tip[1] + 0.2), (tip[0] + 0.7, tip[1] + 0.2), (tip[0], tip[2] - 0.2), (tip[0] - 0.7, tip[1] + 0.2)],
        0.4,
        "icon: arrow down (key up or down)",
        dx=dx,
        dy=dy,
    )
for p, w, what, a in (
    ([(76.0, 19.5), (69.9, 19.5)], 0.4, "arrow to N/C", 0),
    ([(74.0, 19.5), (74.0, 21.1)], 0.35, "link between the two arrows", 0),
    ([(76.0, 21.1), (71.2, 21.1)], 0.4, "arrow to SIG+", 0),
    ([(73.25, 47.75), (67.45, 47.75)], 0.4, "arrow to RING = RETURN", 1),
    ([(71.35, 47.75), (71.35, 49.5)], 0.35, "link between the two arrows", 1),
    ([(73.25, 49.5), (68.85, 49.5)], 0.4, "arrow to TIP = SEND", 1),
):
    rline(p, w, what, dx=(-22.1, -19.75)[a], dy=(1.9, 2.3)[a])
for t, r, a in (
    ("N/C", [76.1, 18.9, 78.2, 20.0], 0),
    ("SIG+", [76.0, 20.75, 78.8, 21.75], 0),
    ("RING = RETURN", [73.25, 47.2, 82.9, 48.15], 1),
    ("TIP = SEND", [73.35, 49.0, 80.0, 49.9], 1),
):
    rtext(t, r, dx=(-22.1, -19.75)[a], dy=(1.9, 2.3)[a])
# earth sign left of the post
E_ = dict(dx=107.35, dy=29.45)
rline([(56.3, 27.33), (56.3, 30.03)], 0.45, "earth sign, stem", **E_)
for x0, x1, y in ((53.97, 58.2, 30.03), (54.63, 57.95, 30.73), (55.27, 57.35, 31.43)):
    rline([(x0, y), (x1, y)], 0.37, "earth sign, bar", **E_)
# polarity sign below the DC inlet
px_, py_ = 86.0, ry(14.1)
rarc(px_, py_, 2.5, 107, 426, 0.36, "polarity sign, outer ring, open at the right")
rarc(px_, py_, 1.14, 0, 360, 0.25, "polarity sign, inner ring")
for p, q in (
    ((-7.3, 0), (-5.27, 0)),
    ((-4.57, 0), (-2.6, 0)),
    ((1.2, 0), (4.56, 0)),
    ((5.25, 0), (7.27, 0)),
    ((6.27, -1), (6.27, 1)),
):
    rline([(px_ + p[0], py_ + p[1]), (px_ + q[0], py_ + q[1])], 0.37, "polarity sign, minus, leads and plus")
# crossed-out bin, altitude sign, steam sign: the same drawings as on the two.valve
B_ = dict(dx=29.95, dy=5.85)
for p, q in (((4.75, 13.15), (11.93, 20.33)), ((11.93, 13.15), (4.75, 20.33))):
    rline([p, q], 0.25, "crossed-out bin, cross", **B_)
for pts, w, what in (
    ([(6.8, 14.7), (7.15, 19.28), (8.63, 19.28)], 0.2, "left side and floor"),
    ([(9.97, 14.7), (9.6, 18.3)], 0.2, "right side"),
    ([(6.6, 14.6), (10.4, 14.6)], 0.22, "rim"),
    ([(7.08, 14.6), (7.08, 13.76), (7.5, 13.76), (7.5, 14.6)], 0.12, "hinge"),
    ([(7.75, 14.08), (7.75, 13.78), (8.85, 13.78), (8.85, 14.08), (7.75, 14.08)], 0.12, "handle"),
    ([(8.88, 13.87), (9.97, 14.28)], 0.14, "lid"),
    ([(7.75, 16.08), (7.75, 15.76), (8.97, 15.76), (8.97, 16.08), (7.75, 16.08)], 0.12, "label"),
    ([(10.1, 14.75), (10.1, 15.5)], 0.42, "lid catch"),
):
    rline(pts, w, "crossed-out bin, " + what, **B_)
for x, y, d in ((10.18, 14.37, 0.8), (9.38, 19.13, 1.56)):
    x, y = x + B_["dx"], y + B_["dy"]
    P.print(
        "printed_dots",
        rrect([x - d / 2, y - d / 2, x + d / 2, y + d / 2]),
        "EREAR",
        face="rear",
        points=[[round(xb(x), 2), round(Hf - y, 2)]],
        dot_mm=d,
        color=WHITE,
        what="crossed-out bin, " + ("lid ball" if d < 1 else "wheel"),
    )
P.print(
    "printed_fill",
    [188.7, 59.75, 194.6, 61.25],
    "EREAR",
    face="rear",
    color=WHITE,
    corner_r=0.05,
    what="bar below the crossed-out bin",
)
A_ = dict(dx=30.0, dy=5.65)
rarc(8.35 + A_["dx"], 55.08 + A_["dy"], 2.98, 0, 360, 0.33, "altitude sign, ring")
for a in ([5.85, 53.4, 7.75, 55.4], [7.15, 52.55, 9.5, 55.4], [8.8, 53.4, 10.75, 55.4]):
    rtext("▲", a, what="altitude sign, mountain: solid triangle", **A_)
rtext("≤2000m", [5.87, 55.52, 10.68, 56.66], what="altitude sign, words", **A_)
rarc(8.33 + A_["dx"], 64.47 + A_["dy"], 2.96, 0, 360, 0.33, "steam sign, ring")
rline([(6.32, 62.33), (9.27, 65.17)], 0.33, "steam sign, slash", **A_)
for q in (
    [(7.23, 62.3), (6.93, 62.83), (7.43, 63.58), (7.68, 64.17), (7.5, 64.67), (7.18, 64.92)],
    [(8.43, 62.3), (8.02, 62.75), (8.18, 63.33), (8.6, 63.83), (8.77, 64.25), (8.6, 64.83)],
    [(9.55, 62.3), (9.18, 62.75), (9.35, 63.33), (9.77, 63.92), (9.85, 64.33), (9.52, 64.92)],
):
    rline(q, 0.22, "steam sign, steam", **A_)
for k in range(9):
    y = 65.28 + 0.26 * k
    u = math.sqrt(max(0.01, 2.96**2 - (y - 64.47) ** 2))
    rline([(8.33 - u, y), (8.33 + u, y)], 0.3, "steam sign, water: the ring is filled below", **A_)
for t, r in (
    ("UKCA mark", [188.2, 48.9, 195.1, 55.8]),
    ("CE mark", [188.2, 41.0, 195.1, 45.9]),
    ("RCM mark", [187.6, 33.2, 195.6, 39.3]),
):
    P.brand(r, "EREAR", "approval mark: " + t, face="rear")
P.brand([4.0, 9.0, 8.9, 78.7], "EREAR", "turned maker lines at the right edge: maker name and place of making", face="rear")

# ---- the versions ----------------------------------------------------------------------------------------------------------------
P.extra["variants"] = [
    dict(
        id="elara.4-mk2",
        name="elara.4 Mk2 (measured)",
        years="2025 to today",
        colours=["black"],
        differs="the packet itself",
    ),
    dict(
        id="elara.4",
        name="elara.4, first issue",
        years="end of 2023 to 2025",
        colours=["black", "red", "grey", "blue"],
        src="G1+B1TOP+B1REAR+B1EQ+B1FAD+B1COL",
        differs=[
            "Same case, faceplate size and places of all knobs, keys, LEDs and faders.",
            "Input keys: channels one and two RIAA / Line, channels three and four Line 1 / Line 2; opal white caps instead of clear ones.",
            "Channel fader caps: black saddle shape with a hollow for the finger, ribbed ends and a white line, instead of the tall wedge with a red line. The crossfader cap is the same wedge with a red line as on the Mk2.",
            "Printing: a small open ring at the middle position of the EQ rings, no roof mark, no wave signs between the channels; the divider beside the master column ends in open rings; the input keys say RIAA out / Line in and Line 1 out / 2 in.",
            "Fader screws bright with a hex socket instead of black Torx. No version mark beside the name.",
            "Rear: two earth posts instead of one, no microphone socket and no blue key on the plain version.",
            "Front: only the 6.35 mm phones socket.",
        ],
    ),
    dict(
        id="elara.6-linear",
        name="elara.6 Linear",
        years="end of 2024 to today",
        src="E6D+E6S+E6TOP+E6PAN+E6REAR+PAGE6",
        sizes=dict(
            width_mm=300.0,
            depth_mm=370.0,
            height_with_knobs_mm=101.7,
            height_faceplate_to_desk_mm=88.0,
            height_without_feet_mm=80.25,
            feet_h_mm=8.0,
            rear_sockets_stand_out_mm=7.95,
            first_knob_from_left_mm=21.0,
            weight_kg=5.3,
        ),
        differs=[
            "70 mm wider and 88 mm deeper than the elara.4 (numbers from the maker's dimension drawing); the faceplate stands at the same 88 mm.",
            "Two return channels at the left and four main channels, each with two cue keys (Cue 1, Cue 2) one behind the other; four EQ bands on the main channels, a parametric middle band on the returns.",
            "No isolator with three large knobs: two filter columns (Drive, Width, Resonance, Frequency) stand beside the main channels.",
            "The four main faders and the crossfader sit in a panel of their own that can be changed: linear or rotary. Fader caps are low and dark with a white line; the crossfader cap is the wedge with a red line.",
            "Two headphone outputs, both on the faceplate, not in the front wall; two round keys AP1 and AP2 at the front.",
            "The name stands turned at the rear left; the meters are the same two rows of ten LEDs in milled slots.",
            "Rear: mains inlet with a round power key (supply inside, 40 W; 45 W is printed) instead of the DC inlet; jack sockets with bright hex nuts; four male and two female XLR sockets; two earth posts.",
            "Same knob family, same red cue domes, toggles, phono sockets and wide rubber feet by the pictures; not measured piece by piece.",
        ],
    ),
    dict(
        id="elara.6-rotary",
        name="elara.6 Rotary",
        years="end of 2024 to today",
        src="E6TOPR+E6PANR+PAGE6",
        differs=[
            "The elara.6 with the rotary fader panel: four large knobs instead of the four main faders. The two return channels keep their linear faders, the crossfader stays.",
            "The only elara with rotary channel controls; there is no rotary elara.4.",
        ],
    ),
]

# ---- checks ---------------------------------------------------------------------------------------------------------------------
P.check("depth of the faceplate (drawing scaled on the published width of 230)", 282.0, 283, "SPEC", 0.6)
P.check("faceplate above the desk", H, 88, "SPEC", 1)
P.check("channel pitch, first to last, against the drawing of the rear sockets", 99.0, 99.0, "EREARD", 0.5)
P.check("distance of the crossfader screws, against the fader maker's drawing", 216.0 - 151.0, 65, "INNO", 0.5)
P.check("channel fader slot less the stem, against the 45 mm fader", 258.7 - 206.4 - 7.3, 45, "M2TXT", 3)
P.check("RCA shell, against the same socket on the two.valve", 8.45, 8.3, "REARD", 2.5)
P.check("XLR collar, against the data sheet drawing", 21.8, 22.0, "XLRD", 1.5)
P.check("Split key, against the same key on the two.valve", 6.0, 6.0, "SIGR2", 2)

# ---- proof and words -------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{WORK}/flat.json"):
    P.flat_file(
        "EFLAT",
        "work/flat.json",
        note="The maker's straight picture was set on the twelve bright screws (0.13 mm rms). The camera stood about 0.8 m above the unit, so knob tops, caps and keys lean outward from the middle of the picture; outlines are drawn at their foot. The larger differences listed here are the search finding a printed ring or a leaning cap.",
    )
for key, f in (("EHERO", "hero4"), ("EFRONT", "front"), ("ELEFT", "left"), ("ERIGHT", "right"), ("ERIGHT2", "right2")):
    if os.path.exists(f"{WORK}/cam-{f}.json"):
        P.camera_file(key, f"work/cam-{f}.json")
P.gaps = [
    "Underside: no picture of any elara.4 from below found (maker, shops, reviews, used units). The feet are placed in x from the front and rear drawing; in y they stand 25 mm from the edges as the maker draws it on the elara.6 (+- 3 mm). Vent holes in the base are likely (the elara.6 has a field of 8 x 13) but not drawn.",
    "Inside: no picture. Fader bodies and folds are usual sizes.",
    "Lit colours on the Mk2: no picture of a lit Mk2 was found. Meter colours come from the guide (0 VU blue, +3 white, peak red) and from pictures of the lit first issue; the red of the pressed RIAA / Line, Split and Power keys comes from the first issue and from the maker's two.valve.",
    "Second state of the latching keys: only one state each is on the pictures. The RIAA / Line keys stand 1.7 mm out there and 3.7 mm in the drawing; the travel of Pre, Split and Power is not known.",
    "Front wall: the Mk2 guide draws a field of vent holes in the front wall. The maker's own pictures of the Mk2 (front, left, right) show a plain wall, so it is left out. The holes are in the two side walls: 47 each, in three rows.",
    "Published sizes: the guide prints Height 283, Width 230, Depth 88 mm. Height and depth are swapped there. The drawing and the pictures give 282 mm from front to rear (screw rows at 6, 141 and 276 mm), not 283.",
    "Knobs: the guide draws the three knobs 12.4, 15.6 and 20.8 mm wide and 12.3, 15.9 and 16.0 mm high. The solved picture gives 12.0, 14.5 and 19.5 (foot 20.4) mm and, as the middle of five solved pictures, 14.2, 15.3 and 18.0 mm; the pictures are used. Knob maker and set screw are not known. Single knobs sit up to 0.3 mm higher or lower.",
    "The rear sockets of the Mk2 are the same as on the maker's two.valve by picture; their depth and how far they stand out were measured there, not on the elara.",
    "How far the metal latch of the microphone socket and the small blue key stand out: no side view of the rear was found.",
    "Sites that turned the tool away and were left alone: musicstore.de, equipboard.com, sweetwater.com, djmag.com, modulargrid.net, fr.moogaudio.com, the audiofanzine page of the Mk2, thomann.de (bot check).",
    "elara.6: only its overall sizes (from the dimension drawing) and what the pictures show are given in variants; it is not measured piece by piece.",
    "Side walls: the four solved pictures that show one agree on the spacing of the vent holes within 0.03 mm, but place the whole field between 68.1 and 69.4 mm above the desk (upper row) and between 101.0 and 101.5 mm from the rear edge; the middle is given. The lower edge of the case spreads the same way, 9.7 to 11.5 mm.",
    "Lower front corners: rounded in every picture, radius read as 2.5 to 4.5 mm, 3.5 is given; how the corner is closed (welded and ground, or filled by the coat) is not known.",
]
P.brief = dict(
    summary="A flat black four-channel desktop mixer, 230 x 282 mm and 88 mm to the faceplate: a folded dark grey sheet case, a 4 mm satin black faceplate with one milled fader field and two milled meter slots, 33 plain ribbed knobs in three sizes, four red cue domes, four linear channel faders and a crossfader with tall wedge caps and a red line. It is not a rotary mixer.",
    start_from="Shapes shared with the packet of the maker's two.valve (mastersounds-two-valve-mk2): foot, toggle, rear sockets, earth post, cable clip, phones sockets, Pre and Split key, crossfader and its stem, screws, folded case with rear tray. Checked on pictures of the elara.4 Mk2. The knobs are not shared: two.valve and orbit.6 have scooped knobs with an aluminium disc.",
    new_shapes=[
        "Plain round aluminium knob with ring grooves 1 mm apart, crossed by a fine knurl, spun top with bright fans and a white bar (knob_small, knob_medium, knob_large).",
        "Faceplate with a sunk field of 2 mm: wavy rear edge round the cue keys, open mouth at the front (outline in top_cover, profile.solids).",
        "Two meter slots with sloped sides and ten LEDs each.",
        "Red glossy cue dome (cue_key).",
        "Clear RIAA / Line key with its switch seen inside (key_riaa).",
        "Tall wedge fader cap with a red line over the top and both ends (fader_cap): five times the same.",
        "Side wall with three rows of 15, 17 and 15 holes (case_side).",
        "XLR female socket with a metal latch (xlr_female) and a small blue key (mic_key).",
    ],
)
P.play = [
    "Aux: sends the channel to an outside effect. Pre key pressed = before the fader, out = after it.",
    "Trim: input gain. RIAA / Line key: out = turntable, pressed and lit = line. On channel one the blue key at the rear changes RIAA to microphone.",
    "EQ H, M, L: -20 to +6 dB at 2 kHz, 1.1 kHz and 200 Hz. HPF: high pass filter, 18 Hz to 1.8 kHz; fully left = off.",
    "Cue: sends the channel to the headphones, the dome lights red; each press toggles it.",
    "X / Y toggle: sends the channel to one side of the crossfader; middle = not on the crossfader.",
    "Channel LEDs: level from -25 dB to peak; blue up to 0, white from +3 to +9, red at the peak.",
    "Channel faders: 45 mm linear, toward the player = off.",
    "Isolator High, Mid, Low: cut a band completely or lift it up to +6 dB, on the whole mix. X-over freq moves the border between Low and Mid, 150 Hz to 1 kHz.",
    "Master and Booth: output levels. Phones: headphone level. Add Mix: blends cue and master in the headphones. Split: cue on the left ear, master on the right.",
    "Crossfader blends X and Y; X Fade Contour changes its curve from soft to sharp.",
    "Meters L and R: level of the mix. Power: push key at the rear, lit when on.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
