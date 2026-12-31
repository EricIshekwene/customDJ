"""RANE Sixty-Eight packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/rane-sixty-eight (see sources.json): the drawings turned into mm and the letter boxes of the printing.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "rane-sixty-eight"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
sin = lambda a: math.sin(math.radians(a))
cos = lambda a: math.cos(math.radians(a))

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
DJ, SL, DATA, D10 = (
    "manual/sixtyeight_manual_dj.pdf",
    "manual/sixtyeightmanual250.pdf",
    "manual/sixtyeight_data.pdf",
    "manual/12988-SixtyEightDataSheet.pdf",
)
P.source(
    "TOP",
    DJ,
    page=24,
    title="Owner's manual (Serato DJ edition) p.24: top view, vector drawing true to scale, 0.8431 mm per pt",
    tag="drw",
    tol=0.15,
)
P.source("TOPDATA", DATA, page=2, title="Data sheet p.2: the same top drawing with its scales printed", tag="drw", tol=0.15)
P.source(
    "DIM",
    DJ,
    page=31,
    title="Owner's manual p.31: top view with printed dimensions (11.8 in, 14.2 in); the picture is squeezed, only its numbers are used",
)
P.source("SIDE", DJ, page=30, title="Owner's manual p.30: right end with printed dimensions, vector drawing", tag="drw", tol=0.2)
P.source("REAR_D", DJ, page=11, title="Owner's manual p.11: rear view, vector drawing, 0.6987 mm per pt", tag="drw", tol=0.2)
P.source("REAR_7", DJ, page=7, title="Owner's manual p.7: rear view with cables")
P.source(
    "CAD",
    DJ,
    page=33,
    title="Owner's manual p.33: fader panel and bracket taken off, drawn from the CAD model",
    tag="drw",
    tol=0.5,
)
P.source(
    "FRONT_D", SL, page=7, title="Operator's manual 2.5.0 p.7: front view, vector drawing, 0.5513 mm per pt", tag="drw", tol=0.2
)
P.source("SPEC", DATA, page=1, title="Data sheet p.1: description and specifications")
P.source(
    "SIDE62",
    url="https://cdn.inmusicbrands.com/rane/pdf/old/sixtytwo_manual_dj.pdf",
    title="Sixty-Two owner's manual p.39: right end of the sister mixer with its rubber feet, vector drawing",
    kind="drawing",
    tag="drw",
    tol=0.3,
)
ph = lambda key, f, title, tol=0.4: P.source(key, f"photo/{f}", title=title, tag="photo", tol=tol)
ph("TOPPH", "datasheet-p1-top.jpg", "Data sheet p.1: real unit straight from above, all keys lit, 9.45 px per mm", 0.25)
ph("REARPH", "datasheet-p1-rear.png", "Data sheet p.1: real unit straight from behind", 0.4)
ph("PRESS", "datasheet2010-p1.png", "First data sheet (April 2010): front and top of a first unit")
ph("PRESSR", "datasheet2010-p2.png", "First data sheet (April 2010): rear, photographed sockets on the drawn panel")
ph("SHERO", "sera_rane-68-hero-shot-xl.jpg", "Serato hardware page: from above, posts and front knobs in view")
ph("SFLAT", "sera_rane-68-top-down-flat-xl.jpg", "Serato hardware page: from above, cut out")
ph("XF", "manual-p32-crossfader.jpg", "Owner's manual p.32: the magnetic crossfader on its own", 0.8)
ph("DTBACK", "djtechtools_back.jpg", "DJ TechTools review: whole rear")
ph("DTFRONT", "djtechtools_front.jpg", "DJ TechTools review: whole front wall")
ph("DTFX", "djtechtools_FX.jpg", "DJ TechTools review: FlexFX field")
ph("BPROD", "bonedo_Produktfoto_Rane-68.jpg", "Bonedo review: whole unit from the front left")
ph(
    "BMIC",
    "googleapis_Mikrofonports_Rane-68.-2048x1205.jpg",
    "Bonedo review: microphone sockets, switches, RCA and ground post close up",
)
ph("BUSB", "bonedo_Dual_USB_Typ-B_Rane_68.-2048x1362.jpg", "Bonedo review: rear corner with mains, USB, XLR and the right end")
ph("BBACK", "bonedo_Backpanel_total__Rane_68-2048x1204.jpg", "Bonedo review: whole rear from above")
ph("BFRONT", "bonedo_Frontpanel_Rane_68-2048x1205.jpg", "Bonedo review: whole front wall and right end")
ph("BKNOBF", "bonedo_Frontregler_Rane_68-2048x1205.jpg", "Bonedo review: front knobs close up")
ph("BFADER", "bonedo_Fadersektion_Rane_68-2048x1205.jpg", "Bonedo review: fader panel close up")
ph("BCUE", "bonedo_Multicue_Rane_68-2048x1204.jpg", "Bonedo review: CUE keys, assign switches and the seam of the fader panel")
ph("BEQ", "bonedo_EQ_Sektion_Rane_68-2048x1204.jpg", "Bonedo review: EQ knobs close up")
ph("BFILT", "bonedo_Bipolares_Kanalfilter_Rane_68.jpg", "Bonedo review: FILTER knobs very close")
ph("BMICK", "googleapis_Mikrowege_Rane_68-2048x1205.jpg", "Bonedo review: microphone knobs with knurled nuts, light pipes")
ph("BMASTER", "bonedo_Mastersektion_rane_68-2048x1205.jpg", "Bonedo review: master section and right strip")
ph("BMAIN", "bonedo_Mainlevel_Rane_68.jpg", "Bonedo review: MAIN LEVEL and a SOURCE knob close up")
ph("BFX1", "googleapis_Effektsektion1_Rane_68-2048x1219.jpg", "Bonedo review: effect keys and display")
ph("BDISP", "bonedo_Display_Rane_68-2048x1204.jpg", "Bonedo review: display lit, close up")
ph("BFX2", "bonedo_Effektsektion2_Rane_68-2048x1205.jpg", "Bonedo review: TIME, TAP, LEVEL / DEPTH, FLEXFX ON")
ph("BSCROLL", "bonedo_Browserencoder_Rane_68-2048x1205.jpg", "Bonedo review: rear left corner of the top with SCROLL")
ph("BLOOP", "bonedo_Loop_Controls_Rane_68-2048x1362.jpg", "Bonedo review: loop keys and LOOPS encoder")
ph("BHOT", "bonedo_Hotcuebutttons_Rane_68-2048x1205.jpg", "Bonedo review: cue keys and the left end")
ph("BLAYER", "bonedo_Layer-Switch_Rane_68-2048x1205.jpg", "Bonedo review: one key very close")
ph("BSHOT", "googleapis_Frontshot_Rane_68-2048x1204.jpg", "Bonedo review: whole unit from the front")
ph("UL", "bigcommerce_s-l1600__88571.1650555420.jpg", "Used unit in a shop: left end, front and top")
ph("UR", "bigcommerce_s-l1600__11526.1650555420.jpg", "Used unit in a shop: right end, front and top")
ph("UREAR", "bigcommerce_s-l1600__18042.1650555420.jpg", "Used unit in a shop: rear and top from behind")
ph("URL", "bigcommerce_s-l1600__61034.1650555421.jpg", "Used unit in a shop: rear and left end")
ph("URR", "bigcommerce_s-l1600__98286.1787507431.webp", "Used unit in a shop: rear and right end")
ph("UTOP", "bigcommerce_s-l1600__53760.1650555420.jpg", "Used unit in a shop: top and front from above")
ph("LIT", "mercatinomusicale_6867167_1613348489.jpg", "Used unit at work: keys, meters and display lit")
ph("NIGHT", "mercatinomusicale_6867167_1613348492.jpg", "Used unit in the dark: colour of every lamp")
ph("BUSBSW", "bonedo_USB-Switch_Rane_68.jpg", "Bonedo review: CONTROL POINT and BACK keys, rear right corner of the lid")
ph("BDARK", "bonedo_Dunkel_Rane_68-2048x1362.jpg", "Bonedo review: keys and display lit in the dark")
ph("LM", "long-mcquade_lg_53_0523091732f99d279e10fc237b86e61e_1212121212.webp", "Used unit in a shop, switched on, from above")
S64 = "https://cdn.inmusicbrands.com/rane/pdf/sixtyfour_manual_dj.pdf"
P.source(
    "S64R",
    url=S64 + "#page=7",
    title="Sixty-Four owner's manual p.7: rear of the sister mixer with the same sockets, vector drawing",
    kind="drawing",
    tag="drw",
    tol=0.2,
)
P.source(
    "S64T",
    url=S64 + "#page=42",
    title="Sixty-Four owner's manual p.42: the same sockets seen from above, vector drawing",
    kind="drawing",
    tag="drw",
    tol=0.2,
)
P.source(
    "S64PH",
    url="https://cdn.inmusicbrands.com/rane/pdf/sixtyfourdata.pdf#page=1",
    title="Sixty-Four data sheet p.1: maker photo of the rear with the same sockets",
    kind="photo",
    tag="photo",
    tol=0.3,
)
P.source(
    "S64A",
    url="https://m.cdn.sera.to/v3/hardware/rane/64/gallery/top-down-angle/rane-64-top-down-angle-xl.jpg",
    title="Serato hardware page of the Sixty-Four: the same front jacks at an angle",
    kind="photo",
    tag="photo",
    tol=0.3,
)
SHOP = json.load(open(f"{P.raw}/work/shop.json"))  # RANE part number: title, page and picture in the spare part shop


def title(no):
    key = "P" + no.replace("-", "")
    if key not in P.src:
        P.source(
            key,
            url=SHOP[no]["page"],
            title=f'Spare part shop, RANE part {no}: "{SHOP[no]["title"].split(" - ")[0].strip()}"',
            kind="page",
        )
    return key


def shop(piece, *nos):
    for no in nos:
        if SHOP[no]["picture"]:
            P.spare(piece, no, SHOP[no]["picture"], SHOP[no]["page"], SHOP[no]["title"].split(" - ")[0].strip().lower())


T, S, R, F = (
    P.drawing("work/top-frame.json", "TOP"),
    P.drawing("work/side-frame.json", "SIDE"),
    P.drawing("work/rear-frame.json", "REAR_D"),
    P.drawing("work/front-frame.json", "FRONT_D"),
)
words = lambda n: json.load(open(f"{P.raw}/work/{n}.json"))

# ---- 2. body ----------------------------------------------------------------------------------------------------------------
YS = 1.6  # drawing y + 1.6 = packet y: the lid stands 1.6 mm over the rear wall
W = pub(299.72, "DIM", "printed on the drawing: 11.8 in", 0.3)
BOX = drw(79.375, "SIDE+REAR_D+FRONT_D", "case without lid, the same on three drawings", 0.2)
LID = tp(1.905, title("21619"), "0.075 in in the part name", 0.05)
FOOT = drw(6.35, "SIDE62", "foot 17540 on the side view of the Sixty-Two; the Sixty-Eight drawings leave the feet out", 0.5)
BACK = photo(YS, "REARPH+TOPPH", "the lid stands out over the rear wall; found with two solved cameras", 0.2)
D = photo(
    362.28,
    "TOPPH+TOP",
    "drawn 360.68 (14.2 in) from the rear wall to the front edge, plus the 1.6 mm the lid stands over the rear wall",
    0.4,
)
H = drw(87.63, "SIDE", "foot 6.35 + case 79.375 + lid 1.905", 0.4)
w_, d_, h_, foot_ = float(W), float(D), float(H), float(FOOT)
CX, CY = w_ / 2, d_ / 2
P.identity = dict(
    brand="RANE",
    model="Sixty-Eight",
    maker="Rane Corporation, Mukilteo WA (later inMusic)",
    category="mixer",
    mixer_channels=4,
    year_released=pub(2010, "SPEC", "first data sheet April 2010"),
    status="discontinued",
    naming='Show as "in the style of a 4 channel digital mixer"; never as the maker\'s product.',
    colours=["black"],
    edition="production unit as in the data sheet of 2014: 100-240 V 15 W, CSA mark, two screws beside the rear edge of the fader panel",
    variants=[
        "First units (press photo of April 2010): one single screw in the middle of the lid behind the fader panel, at x 163.4, y 219.4, instead of the two at x 99.85 and 227.4, y 226.35.",
        "A rear panel with the words 200 WATTS, a UL mark, bright screws and jacks without hex nuts is on the photo of the data sheet and on dealer pictures; the units of the reviews and of the shops all have the rear of this packet.",
        "Later units (Serato DJ edition) carry a shorter partner logo at the front left.",
        "Caps: units of 2010 to 2014 have four soft channel caps with a ridge on both narrow ends and one sharp-edged crossfader cap (this packet). The shop sells RANE 20930 and 20066 as later replacements: plain trapezoids without ridge.",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(
        1.8,
        "BUSBSW+TOPPH",
        "rounding of the lid corners seen from above: 1.6 to 2.1 on the close-up, 1.6 to 1.9 on the maker photo; the drawing has only 0.77",
        0.4,
    ),
    wall_y=dict(rear=1.6, front=360.5),
    published=dict(
        width_mm=pub(304.8, "SPEC", "12 in, rounded up; the drawing says 11.8 in", 6),
        depth_mm=pub(363.22, "SPEC", "14.3 in", 1.3),
        height_mm=pub(101.6, "SPEC", "4 in, rounded: case, lid and fader caps", 3),
        weight_kg=pub(5.2, "SPEC", "11.3 lb"),
    ),
    measured=dict(
        case_height_mm=BOX,
        lid_thickness_mm=LID,
        case_depth_mm=T["F0"].h,
        lid_over_rear_wall_mm=BACK,
        overall_height_mm=drw(105.8, "SIDE", "desk to the pointers of the four raised SOURCE knobs", 0.6),
        rear_posts_projection_mm=drw(15.47, "SIDE", "ground posts to the rear wall; printed .65 in", 0.5),
        front_knobs_projection_mm=drw(13.97, "SIDE", "front knobs to the front wall; printed .6 in", 0.7),
    ),
    feet=dict(
        count=est(4, "one near each corner as on the Sixty-Two; no picture of the underside was found", 1),
        dia_mm=drw(12.7, "SIDE62", "foot 17540", 0.3),
    ),
    engine=dict(
        body_color="#17171a",
        face_color="#17171a",
        top_color="#1b1a1d",
        legend_color="#f2f2f2",
        legend_dim_color="#98999c",
        top_roughness=0.6,
        top_metalness=0.0,
        body_roughness=0.55,
    ),
)
P.materials = [
    dict(
        part="lid, fader panel, bracket, case",
        material="steel sheet, zinc coated (EG)",
        finish="black powder paint, fine texture with tiny coloured flecks in close light",
        color="#1b1a1d",
        src="TOPPH",
    ),
    dict(
        part="printing",
        material="silk print straight on the paint",
        finish="white, grey, green and orange ink",
        color="#f2f2f2",
        src="TOPPH",
    ),
    dict(part="key caps", material="milky white plastic", finish="satin", color="#e8e6da", src="BLAYER"),
]
P.specs = dict(
    power="100-240 V AC, 50/60 Hz, 15 W, inlet with switch",
    weight_kg=5.2,
    size_in="12 x 14.3 x 4",
    display="two rows of white letters on lit blue",
    faders="one magnetic non-contact crossfader, four slide pots of 45 mm as channel faders",
    usb="two USB 2.0 type B ports",
    options="rack ears: three screws in each end; 14 in deep ears for a 19 inch rack were sold apart",
    labels_under_the_case=[
        "21994 UL caution, 3.25 x 0.875 in",
        "21064 FCC, 3.50 x 0.9375 in",
        "21229 ground warning for Finland and Sweden, 1.125 x 4 in",
        "21431 RoHS China, round, 1/2 in",
        "21682 altitude warning China",
        "21823 California Prop 65",
    ],
    inside_parts=[
        "19169 bottom front board",
        "18025 tact switches under the keys, 18027 pivot bases",
        "18572-R, 18573-R and 12836 pots",
        "18569 push encoders",
        "20641-A magnetic fader assembly with 22034-R carrier, 17380 end block, 17375 and 17376 screws, 21278 channel fader board",
        "18172 light pipe base and 18615 gasket",
        "19373 knob spacer under the SOURCE knobs",
    ],
)
P.io = [
    dict(panel="rear", what="MAIN OUT, XLR male", count=2),
    dict(panel="rear", what="BOOTH OUT, 1/4 in TRS", count=2),
    dict(panel="rear", what="FLEXFX LOOP return and send, 1/4 in TRS", count=4),
    dict(panel="rear", what="SESSION OUT and IN, RCA", count=4),
    dict(panel="rear", what="AUX INPUTS 1 to 4, RCA", count=8),
    dict(panel="rear", what="ANALOG INPUTS 1 to 4, RCA", count=8),
    dict(panel="rear", what="S/PDIF inputs 1 to 4, RCA", count=4),
    dict(panel="rear", what="PHONO GROUNDS, posts", count=2),
    dict(panel="rear", what="P - L - S slide switches", count=4),
    dict(panel="rear", what="MIC INPUTS, XLR and 1/4 in combo", count=2),
    dict(panel="rear", what="OFF - +48 and MIC - LINE slide switches", count=2),
    dict(panel="rear", what="USB A and USB B, type B", count=2),
    dict(panel="rear", what="mains inlet with rocker switch", count=1),
    dict(panel="front", what="headphones 3.5 mm and 1/4 in", count=2),
    dict(panel="front", what="contour knobs", count=3),
]

# ---- 3. shapes ---------------------------------------------------------------------------------------------------------------
R2 = lambda v: round(float(v), 3) + 0.0


def arc(cx, cy, r, a0, a1, n=8):
    return [[R2(cx + r * cos(a0 + (a1 - a0) * i / n)), R2(cy + r * sin(a0 + (a1 - a0) * i / n))] for i in range(n + 1)]


def rrect(x0, y0, x1, y1, r, n=5):
    return (
        arc(x1 - r, y0 + r, r, -90, 0, n)
        + arc(x1 - r, y1 - r, r, 0, 90, n)
        + arc(x0 + r, y1 - r, r, 90, 180, n)
        + arc(x0 + r, y0 + r, r, 180, 270, n)
    )


def circle(cx, cy, dia, n=32):
    return arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1)


rel = lambda pts, cx, cy: [[R2(x - cx), R2(y - cy)] for x, y in pts]
d24 = lambda v, how="", tol=0.15: drw(v, "TOP", how, tol)
s30 = lambda v, how="", tol=0.2: drw(v, "SIDE", how, tol)
f7 = lambda v, how="", tol=0.5: drw(v, "FRONT_D", how, tol)
cad = lambda v, how="", tol=0.5: drw(v, "CAD", how, tol)
top = lambda v, how="", tol=0.2: photo(v, "TOPPH", how, tol)
rear = lambda v, how="", tol=0.3: photo(v, "REARPH", how, tol)
KR, KS, LEDS = [f"F{i}" for i in range(713, 750)], [f"F{i}" for i in range(750, 764)], [f"F{i}" for i in range(649, 713)]
SWITCHES, FADERS = ["F517", "F529", "F541", "F553"], ["F456", "F453", "F454", "F455"]
SC_LID = [
    (44.45, 6.12),
    (149.86, 6.12),
    (255.27, 6.12),
    (5.59, 81.10),
    (294.13, 81.10),
    (5.59, 195.40),
    (294.13, 195.40),
    (5.59, 309.70),
    (294.13, 309.70),
    (44.45, 354.99),
    (255.27, 354.99),
    (99.85, 226.35),
    (227.40, 226.35),
]
SC_PANEL = [(103.58, 354.99), (224.10, 354.99), (131.52, 236.83), (196.16, 236.83)]
INDEX = [(x + 7.75, 25.2) for x in (114.00, 147.02, 180.04, 213.06)]  # the round hole beside each SOURCE knob
X0, X1, Y0, Y1 = 98.045, 229.615, 232.13, d_  # cut-out of the lid
FRONT, REAR = 360.5, 1.6  # faces of the front and the rear wall
GRIP, PAINT = "#151517", "#1b1a1d"

# ---- 4. case, lid, fader panel -------------------------------------------------------------------------------------------------
SHEET, zt, hw = (
    rear(1.22, "end walls 1.15 to 1.25 seen from behind; the bracket of the same unit is 0.048 in = 1.22", 0.2),
    79.375,
    w_ / 2,
)
U = (
    arc(-hw + 2.1, 2.1, 2.1, 180, 270, 6)
    + arc(hw - 2.1, 2.1, 2.1, 270, 360, 6)
    + [[hw, zt], [hw - 1.22, zt]]
    + arc(hw - 2.1, 2.1, 0.88, 360, 270, 4)
    + arc(-hw + 2.1, 2.1, 0.88, 270, 180, 4)
    + [[-hw + 1.22, zt], [-hw, zt]]
)
VENT = rrect(-12.7, -0.76, 12.7, 0.76, 0.755, 6)
yy, zz = lambda y: R2(y - CY), lambda z: R2(z - foot_)
WALL = [[-148.2, 0], [148.2, 0], [148.2, 77.8], [135.4, 77.8], [135.4, 78.6], [-135.4, 78.6], [-135.4, 77.8], [-148.2, 77.8]]
VZ = [47.75 + 5.08 * i for i in range(6)]
P.part(
    "chassis",
    "Chassis: folded steel tray with bottom, both ends, front wall and rear wall",
    "chassis",
    dict(w=W, d=drw(360.68, "SIDE", "front to rear, 14.2 in"), h=BOX),
    dims=dict(
        sheet=SHEET,
        long_corner_r=rear(2.1, "outside of the fold at the two lower long edges", 0.3),
        rear_wall_w=rear(296.4, "between the two end walls; a dark joint of 0.4 mm on both sides", 0.5),
        rear_wall_h=rear(78.6, "its top edge is folded inward and ends 0.8 mm under the lid", 0.3),
        rear_wall_h_at_ends=rear(77.8, "the fold is missing over the last 14.3 mm at both ends, a dark notch there", 0.3),
        rear_notch_l=rear(14.3, "both upper corners", 0.5),
        front_wall_w=f7(296.8, "F152", 0.4),
        front_wall_h=f7(77.98, "F152: a dark gap of 1.4 mm stays under the lid", 0.3),
        front_wall_behind_lid_edge=photo(
            1.8,
            "BFRONT+CAD",
            "the front wall lies one sheet behind the bracket flange, the flange lies 0.6 behind the lid edge",
            0.6,
        ),
        front_relief_slot_l=photo(12, "BFRONT", "short dark slots at both lower corners of the front wall, ends of the fold", 4),
        vent_l=s30(25.4, "both ends"),
        vent_h=s30(1.52),
        vent_count=s30(6),
        vent_pitch=s30(5.08),
        vent_first_z=s30(47.75, "middle of the lowest vent above the desk"),
        vent_y=s30(271.35, "middle of all six from the rear edge of the lid"),
        ear_hole_dia=s30(2.5, "three in each end, for the rack ears", 0.3),
        ear_hole_1=[s30(52.91, "y"), s30(21.59, "z")],
        ear_hole_2=[s30(311.99, "y"), s30(21.59, "z")],
        ear_hole_3=[s30(182.45, "y"), s30(71.12, "z")],
        slot_hole_w=photo(13.5, "BFRONT+URR", "two rectangular holes in the right end only", 1.0),
        slot_hole_h=photo(6.0, "BFRONT+URR", "the same", 1.0),
        slot_hole_1_y=photo(163.2, "BFRONT+URR", "middle", 1.0),
        slot_hole_2_y=photo(105.9, "BFRONT+URR", "middle", 1.0),
        slot_hole_z=photo(45.7, "BFRONT+URR", "middle above the desk", 1.0),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="drw",
        src="SIDE",
        tol=0.3,
        base="case bottom, 6.35 above the desk; x and y from the middle of the lid",
        solids=[dict(pts=U, d=360.68, at=[0, R2(1.6 + 180.34 - CY), 0])]
        + [dict(pts=VENT, d=6, turn=90, at=[s * 149.2, yy(271.35), zz(z)], cut=True) for s in (-1, 1) for z in VZ]
        + [dict(box=[6, 13.5, 6.0], at=[149.2, yy(y), zz(42.7)], cut=True) for y in (163.2, 105.9)]
        + [
            dict(cyl=[2.5, 6], at=[s * 149.2 - 3, yy(y), zz(z)], axis=[1, 0, 0], cut=True)
            for s in (-1, 1)
            for y, z in ((52.91, 21.59), (311.99, 21.59), (182.45, 71.12))
        ]
        + [
            dict(pts=WALL, d=1.22, at=[0, R2(REAR + 0.61 - CY), 0]),
            dict(box=[270.8, 8.0, 1.22], at=[0, R2(REAR + 4 - CY), 77.38]),
            dict(box=[296.8, 1.22, 77.98], at=[0, R2(FRONT - 0.61 - CY), 0]),
        ],
    ),
    material="steel sheet 1.22 mm, zinc coated, powder painted",
    colour=PAINT,
    finish="black powder paint, fine texture, tiny coloured flecks in close light",
    detail=[
        "One sheet folded to a tray: the lower edges are round folds; the front and the rear wall are folded up between the end walls and leave thin dark joints at the four upright corners.",
        "Six long vents with round ends, one over the other, in both ends near the front.",
        "The right end has two rectangular holes behind the vents that the left end does not have.",
        "Three small threaded holes in each end carry the rack ears.",
        "The front wall ends 1.4 mm under the lid: a dark line along the whole front.",
        "The openings behind the sockets of the rear wall are filled by the sockets.",
    ],
    refs=[
        ("SIDE", "right end: vents, holes, height 3.25 in, depth 14.2 in"),
        ("REARPH", "rear wall, joints, round lower folds"),
        ("BFRONT", "front wall, right end with the two rectangular holes"),
        ("UL", "left end without rectangular holes"),
        ("FRONT_D", "front wall and its frame"),
    ],
    build=[
        "Pull the U outline (bottom and two ends, sheet 1.22, outside fold radius 2.1) along the depth of 360.68.",
        "Cut six vents and three round holes through both ends, two rectangular holes through the right end only.",
        "Set the rear wall between the end walls, its face at y 1.6: the lid stands over it by 1.6 mm.",
        "Set the front wall between the end walls, its face at y 360.5.",
        "Leave the 1.4 mm gap between the front wall and the lid dark.",
    ],
    unknown=[
        "bottom: screws, openings, labels",
        "inner flanges that carry the lid",
        "cut-out of the front wall behind the bracket flange",
    ],
)
P.place("chassis", "chassis", CX, CY, FOOT, note="x and y are the middle of the lid; z is the case bottom")

HOLES = (
    [rrect(T[i].x0, T[i].y0, T[i].x1, T[i].y1, 0.5, 2) for i in KR + KS + SWITCHES + ["F646"]]
    + [circle(T[i].x, T[i].y, 4.04, 20) for i in LEDS]
    + [circle(x, y, 3.85, 20) for x, y in INDEX]
    + [circle(x, y, 5.92, 20) for x, y in SC_LID]
)
LIDXY = (
    arc(w_ - 1.8, 1.8, 1.8, -90, 0, 5)
    + arc(w_ - 1.8, d_ - 1.8, 1.8, 0, 90, 5)
    + [[X1, d_], [X1, Y0], [X0, Y0], [X0, d_]]
    + arc(1.8, d_ - 1.8, 1.8, 90, 180, 5)
    + arc(1.8, 1.8, 1.8, 180, 270, 5)
)
P.part(
    "lid_cover",
    "Lid (top cover) with the cut-out for the fader panel",
    "plate",
    dict(w=W, d=D, h=LID),
    maker_part="21619",
    dims=dict(
        corner_r=photo(1.8, "BUSBSW+TOPPH", "seen from above", 0.4),
        cutout_w=d24(131.57, "F1, open to the front"),
        cutout_d=d24(130.15, "F1"),
        cutout_x0=d24(98.05, "F1"),
        cutout_y0=d24(232.13, "F1"),
        key_opening_r=est(0.5, "the painted lip looks softly rounded", 0.3),
        screw_hole_dia=d24(5.92, "countersunk"),
        index_hole_dia=top(3.85, "round hole beside each SOURCE knob, black inside with a bright metal tab"),
        index_hole_dx=top(7.75, "from the knob axis to the right"),
        index_hole_y=top(25.2),
        edge_r=est(0.4, "edges look softly rounded under the paint", 0.2),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="TOP",
        tol=0.15,
        base="underside, 85.73 above the desk; x and y from the middle of the lid",
        xy=rel(LIDXY, CX, CY),
        holes=[rel(q, CX, CY) for q in HOLES],
    ),
    material="steel sheet 1.905 mm, zinc coated (EG), powder painted, silk printed",
    colour=PAINT,
    finish="black powder paint, fine texture with tiny coloured flecks; white, grey, green and orange print",
    detail=[
        "One flat sheet, no step and no film: the print lies straight on the paint.",
        "A rectangular cut-out, open to the front edge, takes the fader panel; its left and right branch run to the front edge.",
        "It stands 1.6 mm over the rear wall and is level with both ends and the front.",
        "Eleven of its thirteen screws hold it on the case; the two at y 226.35 hold the fader bracket.",
    ],
    refs=[
        ("TOP", "outline, openings, screws"),
        ("TOPPH", "the lid straight from above"),
        ("BUSBSW", "rear right corner, paint, sheet edge"),
        ("BSCROLL", "rear left corner"),
        ("BCUE", "seam between lid and fader panel"),
    ],
    build=[
        "Plate 299.72 x 362.28 x 1.905 with corners of 1.8.",
        "Take out the notch for the fader panel.",
        "Cut all openings right through; give every edge a paint radius of about 0.4.",
        "Countersink the screw holes.",
        "Print lines, dots, words, icons.",
    ],
    unknown=["holes under the knobs (hidden by the skirts)"],
)
P.place("lid_cover", "lid_cover", CX, CY, d24(H - LID, "underside: case 79.375 + foot 6.35", 0.4))
PX, PY, PW, PD = float(T["F2"].x), float(T["F2"].y), float(T["F2"].w), float(T["F2"].h)
SLOTS = [rrect(T[i].x0, T[i].y0, T[i].x1, T[i].y1, 1.76) for i in FADERS + ["F452"]]
P.part(
    "fader_panel",
    "Fader panel, a second top cover in the cut-out of the lid",
    "plate",
    dict(w=T["F2"].w, d=T["F2"].h, h=tp(1.905, title("18783"), "0.075 in in the part name", 0.05)),
    maker_part="18783",
    dims=dict(
        gap=d24(0.8, "dark gap to the lid left, right and behind; 130.28 x 129.77 in the CAD picture would leave 0.65", 0.2),
        level_against_lid=top(0, "shift of its print on the maker photo -0.27; close-ups show no step", 0.5),
        corner_r=est(0.5, "corners look nearly sharp", 0.3),
        slot_w=d24(3.556, "F452 to F456"),
        slot_l=d24(51.816, "F452 to F456"),
        slot_r=d24(1.76, "round ends"),
        screw_hole_dia=d24(5.92, "countersunk"),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="TOP",
        tol=0.15,
        base="underside; x and y from its own middle",
        xy=rel(rrect(PX - PW / 2, PY - PD / 2, PX + PW / 2, PY + PD / 2, 0.5, 3), PX, PY),
        holes=[rel(q, PX, PY) for q in SLOTS] + [rel(circle(x, y, 5.92, 20), PX, PY) for x, y in SC_PANEL],
    ),
    material="steel sheet 1.905 mm, zinc coated (EG), powder painted, silk printed",
    colour=PAINT,
    finish="as the lid",
    detail=[
        "Lies level with the lid; a dark gap of 0.8 mm runs round it on three sides.",
        "Held by four countersunk screws on the fader bracket. It comes off after the five caps are pulled.",
        "On the maker's unit it sits 0.38 mm further to the front and is turned by 0.3 degrees.",
    ],
    refs=[
        ("TOP", "outline, slots and screws"),
        ("CAD", "the panel lifted off"),
        ("BFADER", "panel, slots and caps close up"),
        ("BCUE", "the seam at its rear edge"),
    ],
    build=[
        "Plate 130.05 x 129.29 x 1.905.",
        "Five slots with round ends, 51.8 x 3.56.",
        "Four countersunk holes.",
        "Print the ticks, figures and words.",
    ],
)
P.place("fader_panel", "fader_panel", T["F2"].x, T["F2"].y, H - LID)
BW, BD = 138.15, 140.7
EARS = [
    [-BW / 2, BD / 2],
    [-BW / 2, -BD / 2],
    [-BW / 2 + 10.5, -BD / 2],
    [-BW / 2 + 10.5, -BD / 2 + 9.7],
    [BW / 2 - 10.5, -BD / 2 + 9.7],
    [BW / 2 - 10.5, -BD / 2],
    [BW / 2, -BD / 2],
    [BW / 2, BD / 2],
]
P.part(
    "fader_bracket",
    "Fader bracket: carries the five faders, its front flange lies on the front wall",
    "panel",
    dict(
        w=cad(138.15),
        d=cad(140.7),
        h=drw(34.42, "CAD+FRONT_D", "from the underside of the lid to the lower edge of the flange", 0.5),
    ),
    maker_part="18969",
    dims=dict(
        sheet=tp(1.22, title("18969"), "0.048 in in the part name", 0.05),
        flange_h=cad(34.42, "flange with the bend; 33.0 below the bend"),
        flange_visible_h=f7(33.02, "F153: z 51.31 to 84.33", 0.3),
        bend_r=photo(1.5, "BFRONT", "outside of the bend under the lid", 0.7),
        ear_w=cad(10.5, "the two ears behind"),
        ear_l=cad(9.7),
        ear_hole_pitch=cad(127.64, "two screws through the lid"),
        corner_r=photo(0.8, "BFRONT", "lower corners of the flange", 0.5),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="drw",
        src="CAD",
        tol=0.5,
        base="lower edge of the flange, 51.31 above the desk; x and y from its middle",
        solids=[
            dict(
                xy=EARS,
                holes=[
                    rrect(x - 163.87 - 3.5, y - 291.35 - 27.5, x - 163.87 + 3.5, y - 291.35 + 27.5, 3)
                    for x, y in ((113.97, 271.48), (146.99, 271.48), (180.01, 271.48), (213.03, 271.48))
                ]
                + [rrect(163.5 - 163.87 - 27.5, 335 - 291.35 - 3.5, 163.5 - 163.87 + 27.5, 335 - 291.35 + 3.5, 3)],
                h=1.22,
                at=[0, 0, 33.2],
            ),
            dict(pts=rrect(-BW / 2, 0, BW / 2, 36, 0.8, 3), d=1.22, at=[0, BD / 2 - 0.61, 0], within=dict(box=[BW, 400, 34.0])),
        ],
    ),
    material="steel sheet 1.22 mm, zinc coated (EG), powder painted",
    colour=PAINT,
    finish="as the case",
    detail=[
        "Seen from outside it is the plain field 138.4 x 33.0 on the front wall, one sheet thick, with a screw near each lower corner; its upper edge bends in under the lid.",
        "The flat part lies under the lid and the fader panel and closes the gap between them from below: that is why the gap looks black.",
        "Two ears behind reach under the lid: the two lid screws at y 226.35 hold them.",
    ],
    refs=[
        ("CAD", "the bracket taken out"),
        ("BFRONT", "the flange on the front wall"),
        ("DTFRONT", "the same from the front"),
        ("FRONT_D", "F153 and its two screws"),
        (title("18969"), "sheet 0.048 in in the part name"),
    ],
    build=[
        "Flat part with two ears, bent down 90 degrees at the front.",
        "The front face of the flange lies 0.6 mm behind the front edge of the lid.",
        "Openings under the five slots (est, hidden).",
    ],
    unknown=["openings for the fader levers: made a little larger than the slots"],
)
P.place(
    "fader_bracket",
    "fader_bracket",
    cad(163.87, "middle; F153 of the front drawing gives 163.91"),
    cad(291.35, "its front face at y 361.7", 0.7),
    f7(51.31, "F153, lower edge"),
)

# ---- 5. feet and screws ----------------------------------------------------------------------------------------------------------
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=drw(12.7, "SIDE62", "the same foot 17540 on the Sixty-Two", 0.3), h=FOOT),
    maker_part="17540",
    dims=dict(
        recess_dia=photo(6.4, "S64PH", "spare part picture scaled by 12.7", 0.7),
        hole_dia=photo(3.1, "S64PH", "spare part picture", 0.7),
        recess_h=est(3.2, "depth not readable on the picture", 1.2),
        edge_r=photo(1.6, "S64PH", "spare part picture", 0.5),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="SIDE62",
        tol=0.3,
        base="the desk",
        rz=[[1.55, 3.2], [3.2, 3.2], [3.2, 0], [4.75, 0], [5.88, 0.47], [6.35, 1.6], [6.35, 6.35], [1.55, 6.35], [1.55, 3.2]],
    ),
    material="rubber",
    colour="#111112",
    finish="matt",
    detail=["A ring with a round recess toward the desk; one screw goes through the middle into the case bottom."],
    refs=[
        ("SIDE62", "two feet in the side view of the sister mixer, 12.7 x 6.35"),
        ("S64PH", "the two rear feet of the Sixty-Four"),
        (title("17540"), "the foot on its own"),
    ],
    build=["Turn the outline."],
    unknown=["the Sixty-Eight itself is never shown from below"],
)
for i, (x, y) in enumerate(((38.1, 38.1), (261.62, 38.1), (38.1, 325.8), (261.62, 325.8)), 1):
    P.place(
        "foot",
        f"foot_{i}",
        est(x, "1.5 in from the side as on the Sixty-Four; not seen on the Sixty-Eight", 8),
        est(y, "1.5 in from the front and rear wall as at the sides; not seen", 12),
        0,
    )
CROSS = lambda s, w, z, h: [
    dict(box=[s, w, h], at=[0, 0, R2(z - h)], cut=True),
    dict(box=[w, s, h], at=[0, 0, R2(z - h)], cut=True),
]
P.part(
    "flat_screw",
    "Countersunk screw, black, cross recess",
    "screw",
    dict(
        dia=top(5.5, "head in its 5.92 mm countersink", 0.3),
        h=photo(6.0, "S64PH", "length from the spare part picture (4734)", 0.7),
    ),
    maker_part="4734",
    dims=dict(
        opening_dia=d24(5.92, "outer ring of the countersink"),
        cross_w=d24(2.71, "cross recess"),
        thread_dia=photo(2.8, "S64PH", "spare part picture", 0.4),
        cone_deg=est(90, "usual flat head", 10),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.3,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.15, 0], [1.4, 0.3], [1.4, 4.5], [2.75, 5.75], [2.75, 6.0], [0, 6.0]])]
        + CROSS(2.71, 0.7, 6.0, 1.3),
    ),
    material="steel, black zinc",
    colour="#1b1b1d",
    finish="black, slightly glossy",
    detail=["The head lies level with the paint or up to 0.2 mm under it; a thin dark ring shows round it."],
    refs=[
        ("TOP", "heads and cross, F457 to F584"),
        ("BSCROLL", "a head beside the SCROLL knob"),
        ("BKNOBF", "two heads on the front wall"),
        (title("4734"), "the screw on its own"),
    ],
    build=["Turn the screw, cut the cross.", "Set it into the countersunk hole, head level with the paint."],
    unknown=["which of the screw numbers of the parts list sits where"],
)
for i, (x, y) in enumerate(SC_LID, 1):
    P.place(
        "flat_screw",
        f"lid_screw_{i}",
        d24(x) if i < 12 else top(x, "holds the fader bracket"),
        d24(y) if i < 12 else top(y, "holds the fader bracket"),
        R2(h_ - 6.05),
        face="top",
        rot=(31 * i) % 90,
    )
for i, (x, y) in enumerate(SC_PANEL, 1):
    P.place("flat_screw", f"panel_screw_{i}", d24(x), d24(y), R2(h_ - 6.05), face="top", rot=(23 * i) % 90)
for i, (x, z, face) in enumerate(
    ((113.41, 22.43, FRONT), (190.62, 22.43, FRONT), (99.74, 56.08, 361.7), (228.78, 56.08, 361.7)), 1
):
    P.place(
        "flat_screw",
        f"front_screw_{i}",
        f7(x),
        R2(face - 5.95),
        f7(z, "above the desk"),
        face="front",
        rot=(37 * i) % 90,
        note="on the front wall" if i < 3 else "on the bracket flange",
    )
P.part(
    "wall_screw",
    "Pan head screw in the rear wall, black",
    "screw",
    dict(dia=rear(4.2, "head"), h=est(8.0, "head 1.7 and a thread of usual length", 2)),
    dims=dict(
        head_h=est(1.7, "usual for this pan head", 0.3),
        cross_w=rear(2.3, "cross recess", 0.3),
        thread_dia=est(2.5, "usual for sockets with plastic bodies", 0.4),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REARPH",
        tol=0.3,
        base="tip of the thread, 6.3 inside the wall",
        solids=[
            dict(rz=[[0, 0], [0.9, 0.6], [1.25, 1.4], [1.25, 6.3], [2.1, 6.3], [2.1, 7.1], [1.75, 7.7], [1.0, 7.97], [0, 8.0]])
        ]
        + CROSS(2.3, 0.6, 8.05, 1.1),
    ),
    material="steel, black zinc",
    colour="#141416",
    finish="satin black, cross recess",
    detail=["On the first units (press photo) these screws are bright."],
    refs=[("DTBACK", "all of them on a production unit"), ("BMIC", "close up between the sockets"), ("REARPH", "places")],
    build=["Turn the screw, cut the cross."],
)
for i, (x, z, w) in enumerate(
    (
        (293.5, 68.9, "MAIN OUT right"),
        (273.7, 49.1, "MAIN OUT right"),
        (268.65, 68.9, "MAIN OUT left"),
        (248.85, 49.1, "MAIN OUT left"),
        (192.5, 59.4, "SESSION sockets"),
        (162.0, 58.9, "AUX 3 and 4"),
        (134.1, 58.8, "AUX 1 and 2"),
        (188.4, 26.2, "S/PDIF sockets"),
        (91.2, 25.9, "ANALOG 3 and 4"),
        (62.7, 25.8, "ANALOG 1 and 2"),
        (42.8, 72.25, "MIC 1"),
        (22.55, 49.0, "MIC 1"),
        (42.85, 39.5, "MIC 2"),
        (23.15, 16.35, "MIC 2"),
    ),
    1,
):
    P.place("wall_screw", f"rear_screw_{i}", rear(x, w), REAR + 6.3, rear(z, w), face="rear", rot=(29 * i) % 90, note=w)
P.part(
    "usb_screw",
    "Screw between the two USB sockets",
    "screw",
    dict(dia=rear(5.0, "head"), h=est(8.0, "head 1.8 and a thread of usual length", 2)),
    dims=dict(head_h=est(1.8, "usual pan head", 0.3), cross_w=rear(2.7, "cross recess", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REARPH",
        tol=0.3,
        base="tip of the thread, 6.2 inside the wall",
        solids=[
            dict(rz=[[0, 0], [1.1, 0.5], [1.45, 1.2], [1.45, 6.2], [2.5, 6.2], [2.5, 7.0], [2.1, 7.7], [1.2, 7.97], [0, 8.0]])
        ]
        + CROSS(2.7, 0.7, 8.05, 1.1),
    ),
    material="steel, black zinc",
    colour="#141416",
    finish="satin black, cross recess",
    refs=[("BUSB", "close up"), ("DTBACK", "the same screw"), ("REARPH", "place")],
    build=["Turn the screw, cut the cross."],
)
P.place("usb_screw", "rear_screw_usb", rear(228.45), REAR + 6.2, rear(19.95), face="rear", rot=20)

# ---- 6. knobs ----------------------------------------------------------------------------------------------------------------
RIM = [
    [5.49, 14.09],
    [5.22, 14.79],
    [5.14, 14.96],
    [4.68, 15.25],
    [4.14, 15.45],
    [4.13, 15.68],
    [3.95, 15.7],
    [3.95, 16.24],
    [0, 16.24],
]


def flutes(n=11):
    """eleven shallow channels, 30 degrees apart, cut with leaning rods of 1.8 mm; the pointer takes the twelfth place"""
    q = []
    for i in range(1, n + 1):
        s, c = sin(30 * i), cos(30 * i)
        q.append(dict(cyl=[1.8, 9.0], at=[R2(6.31 * s), R2(-6.31 * c), 5.2], axis=[R2(-0.32 * s), R2(0.32 * c), 9.0], cut=True))
    return q


def big_knob(id, name, number, ring, disc, pointer, discd, words_, extra):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=s30(14.8, "skirt; from above 14.94"),
            skirt_dia=s30(14.8),
            h=s30(16.75, "top of the pointer"),
            top_dia=top(discd, "disc in the top", 0.3),
        ),
        maker_part=number,
        dims=dict(
            h_without_pointer=s30(16.24, "disc"),
            ring_h=s30(1.1, "upright edge of the skirt, then a small chamfer to h 1.9"),
            cone_top=s30(4.24, "black cone between ring and grip"),
            grip_dia_bottom=s30(11.6, "h 5.26"),
            grip_dia_top=s30(10.98, "h 14.09"),
            rim_r=s30(1.0, "rounded upper edge", 0.3),
            flutes=photo(11, "BFILT", "30 degrees apart, the pointer takes the twelfth place"),
            flute_w=photo(1.5, "BFILT", "scaled by the grip width", 0.3),
            flute_depth=photo(0.4, "BFILT", "from its round bottom and sharp edges", 0.2),
            flute_from=photo(5.3, "BFILT", "lower end", 0.5),
            flute_to=photo(13.9, "BFILT", "upper end, under the round rim", 0.5),
            pointer_w=s30(1.25, "side drawing; 1.4 to 1.6 on the maker photo", 0.3),
            pointer_from_r=top(0.4, "round inner end near the middle", 0.3),
            pointer_out=s30(0.3, "over the grip", 0.2),
            pointer_foot=s30(1.9, "it runs down to the ring"),
            gap_under_skirt=s30(0, "the skirt almost touches the lid", 0.3),
        ),
        look=dict(
            type="knob",
            style="fluted soft grip with a raised pointer",
            cap_color=disc,
            body_color=GRIP,
            line_color=pointer,
            ribs=11,
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="SIDE+TOPPH",
            tol=0.2,
            base="surface of the lid; the pointer points to the rear at rotation 0",
            solids=[dict(rz=[[0, 1.7], [7.0, 1.7], [6.98, 1.92], [5.89, 4.24], [5.8, 5.26]] + RIM, colour=GRIP)]
            + flutes()
            + [
                dict(rz=[[0, 0], [7.4, 0], [7.4, 1.1], [7.05, 1.9], [0, 1.9]], colour=ring),
                dict(cyl=[discd, 0.5], at=[0, 0, 15.78], bevel=0.08, colour=disc),
                dict(
                    pts=[
                        [-0.4, 15.9],
                        [-0.4, 16.5],
                        [-0.65, 16.75],
                        [-4.5, 16.75],
                        [-5.15, 16.4],
                        [-5.65, 15.6],
                        [-5.85, 14.75],
                        [-6.12, 5.3],
                        [-6.25, 4.5],
                        [-7.2, 1.9],
                        [-6.5, 1.9],
                        [-5.5, 4.6],
                        [-5.0, 14.3],
                        [-4.2, 15.2],
                        [-3.9, 15.9],
                    ],
                    d=1.35,
                    turn=90,
                    colour=pointer,
                ),
            ],
        ),
        material="ABS core with a soft rubber-like grip",
        colour=GRIP,
        finish=words_,
        detail=extra
        + [
            "Eleven shallow round channels in the grip, 1.5 wide with sharp edges; they end 0.5 mm under the round rim and at the black cone.",
            "The pointer is a raised rib: it starts with a round end near the middle, crosses the disc, goes over the rim and runs down the side to the ring.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=d24(300, "from the 0 at 210 to the 10 at 150 degrees", 6)),
        mount="push fit on the 6 mm D shaft of the pot 18572-R",
        refs=[
            ("SIDE", "side view of all sizes"),
            ("TOPPH", "from above, straight"),
            ("BFILT", "grip, channels, ring and pointer very close"),
            ("BEQ", "the black knob close up"),
            (title(number), "the knob in the spare part shop"),
        ],
        build=[
            "Turn the grip with cone and rim.",
            "Cut the eleven channels with leaning rods of 1.8 mm.",
            "Turn the ring at the bottom and the disc at the top.",
            "Lay the pointer over it.",
            "Rotate the whole knob round z.",
        ],
        unknown=["wall thickness inside"],
    )


big_knob(
    "knob_black",
    "Knob 14 mm, black, white pointer",
    "18761",
    "#19191b",
    "#1b1b1e",
    "#e6e6e4",
    8.3,
    "grip matt black, disc satin black, pointer white",
    ["All black, only the pointer is white."],
)
big_knob(
    "knob_light",
    "Knob 14 mm, light grey ring, disc and pointer",
    "18762",
    "#c9cace",
    "#d3d4d8",
    "#d3d4d8",
    8.34,
    "grip matt black; ring, disc and pointer satin light grey, disc with a fine orange-peel texture",
    [
        "A light grey core shows in three places: the ring at the bottom, the disc on top and the pointer.",
        "A small moulding mark sits in the middle of the disc.",
    ],
)
SMALL = [[0, 0], [5.08, 0], [4.73, 12.46], [4.7, 13.3], [4.45, 13.72], [3.95, 13.97], [0, 13.97]]
MARK = dict(box=[0.93, 2.5, 0.12], r=0.46, at=[0, -1.95, 13.93], colour="#f2f2f2")
RIB = lambda c: [
    dict(pts=[[-5.55, 0], [-5.5, 5.5], [-5.3, 6.0], [-4.6, 6.3], [-4.6, 0]], d=1.5, turn=90, colour=c),
    dict(pts=[[-5.62, 0.1], [-5.57, 5.5], [-5.4, 5.75], [-5.0, 5.6], [-5.0, 0.1]], d=0.9, turn=90, colour="#f2f2f2"),
]


def small_knob(id, name, number, c, marked, seat, what, extra, refs):
    P.part(
        id,
        name,
        "encoder" if not marked else "knob",
        dict(dia=s30(10.16, "bottom"), h=s30(13.97)),
        maker_part=number,
        dims=dict(
            dia_top=s30(9.4, "under the rounded edge"),
            flat_top_dia=top(6.1, "inside the rounded edge", 0.3),
            edge_r=s30(0.7, "rounded upper edge", 0.3),
            bottom_above_lid=s30(seat, what, 0.3),
            **(
                dict(
                    mark_w=top(0.93),
                    mark_l=top(2.5, "from r 0.7 to 3.15"),
                    rib_w=photo(1.5, "BMICK+BKNOBF", "pointer rib low on the side", 0.3),
                    rib_h=photo(6.0, "BMICK+BKNOBF", "it ends a little under half of the height", 0.5),
                    rib_out=photo(0.5, "BMICK+BKNOBF", "", 0.2),
                    rib_line_w=photo(0.9, "BKNOBF", "white line on the rib", 0.2),
                )
                if marked
                else {}
            ),
        ),
        look=dict(
            type="knob" if marked else "encoder",
            style="plain round cap",
            cap_color=c,
            body_color=c,
            line_color="#f2f2f2" if marked else None,
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="SIDE+TOPPH",
            tol=0.2,
            base="lower edge of the knob, %.1f mm above the surface; the mark points to the rear at rotation 0" % seat,
            solids=[dict(rz=SMALL, colour=c)] + (RIB(c) + [MARK] if marked else []),
        ),
        material="soft-touch plastic",
        colour=c,
        finish="satin, soft",
        detail=extra,
        motion=(
            dict(kind="rotate", axis="z", range_deg=d24(300, "from the first to the last dot of its scale", 6))
            if marked
            else dict(
                kind="rotate and press", axis="z", endless=True, note="push encoder 18569, 20 steps per turn in the part name"
            )
        ),
        mount="push fit on the shaft",
        refs=refs,
        build=["Turn the plain body."]
        + (["Set the rib on its side with the white line, lay the white mark on the top."] if marked else []),
        unknown=["inside"],
    )


small_knob(
    "knob_encoder",
    "Push encoder cap, small, black, no mark",
    "13448",
    "#19191b",
    False,
    1.1,
    "gap to the lid",
    ["A plain cylinder that narrows a little upward, no line and no channels.", "Turns without end and can be pressed."],
    [
        ("SIDE", "side view"),
        ("TOPPH", "from above"),
        ("BSCROLL", "SCROLL close up"),
        ("BLOOP", "LOOPS close up"),
        (title("13448"), "the cap on its own"),
    ],
)
small_knob(
    "knob_mic",
    "Knob, small, black, white mark",
    "13449",
    "#19191b",
    True,
    2.0,
    "it stands on a knurled nut on the top; the same gap on the front",
    ["White mark on the top near the edge; a short rib with a white line low on the side points the same way."],
    [
        ("BMICK", "both microphone columns close up"),
        ("BKNOBF", "the two contour knobs on the front"),
        ("TOPPH", "from above"),
        (title("13449"), "the knob on its own"),
    ],
)
small_knob(
    "knob_mic_level",
    "Knob, small, grey, white mark",
    "13752",
    "#77797d",
    True,
    2.0,
    "it stands on a knurled nut on the top; the same gap on the front",
    [
        "The same body as the black one, in mid grey.",
        "White mark on the top near the edge; a short rib with a white line low on the side.",
    ],
    [("BMICK", "both MIC LEVEL knobs close up"), ("BKNOBF", "FLEXFX MIX LEVEL on the front"), ("TOPPH", "from above")],
)
P.part(
    "knurled_nut",
    "Knurled nut under the small microphone knobs",
    "other",
    dict(dia=top(11.9, "bright ring round the knob", 0.3), h=est(2.0, "fills the gap under the knob", 0.5)),
    maker_part="18971",
    dims=dict(
        hole_dia=pub(9.0, title("18971"), "9 mm thread in the part name"),
        knurl_pitch=photo(0.6, "BMICK", "fine upright ridges, about 60 round", 0.2),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOPPH+BMICK",
        tol=0.4,
        base="surface of the lid",
        solids=[
            dict(
                rz=[[4.5, 0], [5.85, 0], [5.95, 0.2], [5.95, 1.6], [5.6, 2.0], [4.5, 2.0], [4.5, 0]], colour="#b9b3a6", metal=True
            ),
            dict(cyl=[9.0, 1.9], colour="#2a2a2c"),
        ],
    ),
    material="nickel-plated brass",
    colour="#b9b3a6",
    finish="bright nickel, fine knurl",
    detail=["Only the edge shows, as a bright ring under the knob."],
    refs=[("BMICK", "eight bright rings"), ("TOPPH", "the rings from above"), (title("18971"), "nut in the parts list")],
    build=["Ring with fine upright ridges round it."],
)
P.part(
    "source_seat",
    "Hex nut and spacer that lift the SOURCE knobs",
    "other",
    dict(
        w=photo(10.55, "TOPPH+REARPH", "across the flats, 10.3 to 10.8", 0.3),
        d=photo(10.55, "TOPPH+REARPH", "the same", 0.3),
        h=s30(1.4, "the four SOURCE knobs stand 1.4 higher than the others", 0.2),
    ),
    maker_part="20673, 19373",
    dims=dict(
        thread_dia=pub(9.0, title("20673"), "9 mm in the part name"),
        spacer_h=pub(2.0, title("19373"), "KNOB SPACER 2mm in the part name; it sits inside the knob"),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOPPH",
        tol=0.3,
        base="surface of the lid",
        solids=[
            dict(
                xy=[[6.09, 0], [3.05, 5.275], [-3.05, 5.275], [-6.09, 0], [-3.05, -5.275], [3.05, -5.275]],
                h=1.4,
                colour="#1a1a1c",
            )
        ],
    ),
    material="steel, black",
    colour="#1a1a1c",
    finish="dark",
    detail=["Hidden under the skirt: one sees only that these four knobs float a little higher."],
    refs=[
        ("SIDE", "the raised knobs, 105.8 above the desk"),
        ("BMAIN", "PGM 4 SOURCE beside MAIN LEVEL"),
        (title("20673"), "nut in the parts list"),
        (title("19373"), "spacer in the parts list"),
    ],
    build=["Low hexagon under the knob."],
)
PGM = [114.00, 147.02, 180.04, 213.06]
SC = dict(
    level=dict(numbers=["0", "2", "4", "6", "8", "10"], r_mm=9.4),
    tone=dict(ends=["OFF", "+6"], r_mm=9.4),
    pan=dict(ends=["LEFT", "RIGHT"], r_mm=9.4),
    filter=dict(ends=["LOW", "HIGH"], r_mm=9.4),
    phones=dict(ends=["CUE", "MAIN"], r_mm=9.4),
    depth=dict(ends=["MIN", "MAX"], r_mm=9.4),
)
sources = [
    ["PH/CD 1", "PH/CD 2", "USB 1", "USB 2", "AUX 1", "AUX 2"],
    ["PH/CD 1", "PH/CD 2", "USB 1", "USB 2", "AUX 1", "AUX 2"],
    ["PH/CD 3", "PH/CD 4", "USB 3", "USB 4", "AUX 3", "AUX 4"],
    ["PH/CD 3", "PH/CD 4", "USB 3", "USB 4", "AUX 3", "AUX 4"],
]
for n, x in enumerate(PGM, 1):
    s = f"pgm {n}"
    P.put(
        "knob_black",
        f"pgm{n}.source",
        (d24(x), d24(23.09)),
        s,
        f"Program {n} source, 6 positions",
        label=f"PGM {n} SOURCE",
        z_base=H + 1.4,
        positions=sources[n - 1],
        steps_deg=[-75, -45, -15, 15, 45, 75],
        rot_deg=-15 if n % 2 else 15,
        manual_ref="p.12",
    )
    P.place("source_seat", f"pgm{n}.source_seat", d24(x), d24(23.09), H, face="top")
    P.put(
        "knob_light",
        f"pgm{n}.level",
        (d24(x), d24(50.52)),
        s,
        f"Program {n} level",
        label="LEVEL",
        scale=SC["level"],
        manual_ref="p.12",
    )
    for y, k, nm in ((75.92, "high", "HIGH"), (101.37, "mid", "MID"), (126.72, "low", "LOW")):
        P.put("knob_black", f"pgm{n}.{k}", (d24(x), d24(y)), s, f"Program {n} {k}", label=nm, scale=SC["tone"], manual_ref="p.12")
    P.put(
        "knob_light",
        f"pgm{n}.filter",
        (d24(x), d24(157.20)),
        s,
        f"Program {n} filter",
        label="FILTER",
        scale=SC["filter"],
        manual_ref="p.12",
    )
for n, x in ((1, 51.77), (2, 82.25)):
    s = f"mic {n}"
    for y, k, nm, part, sc in (
        (40.36, "level", "LEVEL", "knob_mic_level", "level"),
        (63.22, "pan", "PAN", "knob_mic", "pan"),
        (86.08, "high", "HIGH", "knob_mic", "tone"),
        (108.94, "low", "LOW", "knob_mic", "tone"),
    ):
        P.put(
            part,
            f"mic{n}.{k}",
            (d24(x), d24(y)),
            s,
            f"Microphone {n} {k}",
            label=nm,
            z_base=H + 2.0,
            scale=SC[sc],
            manual_ref="p.13",
        )
        P.place("knurled_nut", f"mic{n}.{k}_nut", d24(x), d24(y), H, face="top")
for y, id, part, nm, lab, sc, sec in (
    (23.09, "mix.main", "knob_light", "Main level", "MAIN LEVEL", "level", "main"),
    (121.64, "mix.balance", "knob_black", "Main balance", "BALANCE", "pan", "main"),
    (147.04, "mix.booth", "knob_light", "Booth level", "BOOTH", "level", "main"),
    (172.44, "mix.session_out", "knob_light", "Session out level", "SESSION OUT", "level", "main"),
    (197.84, "mix.session_in", "knob_light", "Session in level", "SESSION IN", "level", "main"),
    (249.91, "phones.pan", "knob_black", "Phones pan, cue to main", "PAN", "phones", "headphones"),
    (275.31, "phones.level", "knob_light", "Phones level", "LEVEL", "level", "headphones"),
):
    P.put(part, id, (d24(246.08), d24(y)), sec, nm, label=lab, scale=SC[sc], manual_ref="p.13")
P.put(
    "knob_light",
    "fx.depth",
    (d24(82.25), d24(249.91)),
    "flexfx",
    "FlexFX level or depth",
    label="LEVEL / DEPTH",
    scale=SC["depth"],
    manual_ref="p.16",
)
P.put(
    "knob_encoder", "fx.time", (d24(51.77), d24(249.91)), "flexfx", "FlexFX time", label="TIME", z_base=H + 1.1, manual_ref="p.16"
)
for side, x, sec, load in (("left", 18.11, "left strip", "LOAD A"), ("right", 281.64, "right strip", "LOAD B")):
    P.put(
        "knob_encoder",
        f"{side}.scroll",
        (d24(x), d24(63.22)),
        sec,
        f"Scroll and load, {side} strip",
        label="SCROLL",
        sublabel=load,
        z_base=H + 1.1,
        manual_ref="p.14",
    )
    P.put(
        "knob_encoder",
        f"{side}.loops",
        (d24(x), d24(111.48)),
        sec,
        f"Loop select, {side} strip",
        label="LOOPS",
        sublabel="SELECT",
        z_base=H + 1.1,
        manual_ref="p.15",
    )

# ---- 7. keys -----------------------------------------------------------------------------------------------------------------
KEY = "#e9e8e2"


def key(id, name, d, number, count, opening_d):
    P.part(
        id,
        name,
        "button",
        dict(
            w=tp(12.7, title(number), "0.5 in in the part name", 0.15),
            d=tp(d, title(number), "in the part name", 0.15),
            h=photo(3.0, "REARPH+TOPPH", "top over the lid, 2.7 to 3.3 from key to key", 0.4),
        ),
        maker_part=number,
        dims=dict(
            opening_w=d24(13.71),
            opening_d=d24(opening_d),
            opening_corner_r=est(0.5, "softly rounded in the paint", 0.3),
            body_h=tp(4.83, title(number), "0.19 in in the part name", 0.2),
            corner_r=photo(0.4, "BLAYER", "upright edges", 0.2),
            edge_bevel=photo(0.35, "BLAYER", "upper edge", 0.15),
            crown=photo(0.35, "BUSBSW", "the top is a flat arch from left to right, highest in the middle", 0.2),
            gap=d24(0.5, "all round"),
        ),
        look=dict(type="button", style="translucent", cap_color=KEY),
        profile=dict(
            kind="solids",
            c="drw",
            src="TOP+BLAYER",
            tol=0.2,
            base="surface of the lid; the cap goes on below it",
            solids=[
                dict(
                    pts=[
                        [-6.35, -1.83],
                        [6.35, -1.83],
                        [6.35, 2.45],
                        [6.1, 2.7],
                        [4.2, 2.88],
                        [2.1, 2.97],
                        [0, 3.0],
                        [-2.1, 2.97],
                        [-4.2, 2.88],
                        [-6.1, 2.7],
                        [-6.35, 2.45],
                    ],
                    d=d,
                    within=dict(inset=[[0, -2], [0, 2.6], [0.12, 2.85], [0.35, 3.1]], w=12.7, d=d, r=0.4),
                    colour=KEY,
                )
            ],
        ),
        light=dict(colour="by key, see the control", where="the whole cap glows, brightest in the middle over the lamp"),
        material="translucent plastic",
        colour=KEY,
        finish="satin; milky white with a warm tint when it is off",
        detail=[
            "The whole cap is one milky block with a softly bevelled upper edge; the top is a very flat arch across its width.",
            "It tips about a pivot at the rear: front edge up to 0.5 mm lower or higher than the rear edge.",
            "A gap of 0.5 mm shows round it; in the gap at the front of some keys a light tab of the pivot base, 1.7 mm wide, can be seen.",
            "Lit: full colour, the middle nearly white; the sides glow too because they stand over the lid.",
        ],
        motion=dict(
            kind="press", travel_mm=est(0.5, "usual for a small tact switch (18025)", 0.3), note="tips about its rear edge"
        ),
        mount="snaps on a white pivot base 18027 over a tact switch 18025",
        refs=[
            ("BLAYER", "one key very close"),
            ("BUSBSW", "two keys from the side: crown and bevel"),
            ("DTFX", "keys of the effect field"),
            ("BDARK", "lit in the dark"),
            (title(number), "cap in the parts list"),
        ],
        build=[
            "Block 12.7 wide with round upright edges.",
            "Flat arch on top, bevel round the upper edge.",
            "Top 3.0 mm over the lid.",
            "Translucent material with a lamp under the middle.",
        ],
    )


key("key_wide", "Pivot key, wide, milky white", 6.35, "18028", 37, 7.37)
key("key_square", "Pivot key, square, milky white", 12.7, "18162", 14, 13.72)
P.part(
    "key_base",
    "White pivot base under every key",
    "other",
    dict(
        w=tp(5.08, title("18027"), "0.2 in in the part name", 0.2),
        d=tp(18.03, title("18027"), "0.71 in in the part name", 0.2),
        h=est(2.5, "height is not in the name", 1.0),
    ),
    maker_part="18027",
    dims=dict(tab_w=top(1.7, "light tab seen in the gap in front of a key", 0.3)),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        c="3p",
        src=title("18027"),
        tol=0.5,
        base="its lower side",
        solids=[dict(box=[5.08, 18.03, 2.5], r=0.6, colour="#e6e6e6")],
    ),
    material="white plastic",
    colour="#e6e6e6",
    finish="satin, hidden under the lid",
    refs=[
        (title("18027"), "base in the parts list"),
        ("TOPPH", "its light tab in the gaps in front of the keys"),
        ("BLAYER", "the gap round a key"),
    ],
    build=["Flat bar under the key, hidden."],
    unknown=["real shape; whether it runs front to rear (assumed) or left to right"],
)
RED, ORG, GRN, YEL, BLU, AMB, PNK = "#ff2a24", "#ff7a1a", "#22d64a", "#ffd21f", "#1a74ff", "#ffa012", "#ff3f56"
two = lambda a, b: dict(light=a, light_2=b, light_note="first colour: strip is on USB A or idle; second colour: on USB B")
for side, x, sec in (("left", 18.11, "left strip"), ("right", 281.64, "right strip")):
    if side == "left":
        P.put(
            "key_wide",
            "left.layer",
            (d24(x), d24(17.50)),
            sec,
            "Layer, shift",
            label="LAYER / SHIFT",
            manual_ref="p.14",
            light_src="TOP",
            **two(RED, ORG),
        )
    else:
        P.put(
            "key_wide",
            "right.control_point",
            (d24(x), d24(17.50)),
            sec,
            "Control point: which computer the strips work on",
            label="CONTROL POINT",
            manual_ref="p.14",
            light_src="TOP",
            **two(GRN, ORG),
        )
    for y, k, nm, lab, sub, c in (
        (40.36, "back", "Back", "BACK", None, (GRN, YEL)),
        (88.62, "manual", "Loop manual or auto", "MANUAL", "AUTO", (GRN, ORG)),
        (134.34, "in", "Loop in", "IN", "LOOP", (GRN, ORG)),
        (154.66, "out", "Loop out, roll", "OUT", "ROLL", (GRN, ORG)),
        (174.98, "loop", "Loop on, save", "LOOP", "SAVE", (GRN, ORG)),
        (195.30, "delete", "Delete cue point or loop", "DELETE", None, (RED, ORG)),
    ):
        P.put(
            "key_wide",
            f"{side}.{k}",
            (d24(x), d24(y)),
            sec,
            f"{nm}, {side} strip",
            label=lab,
            manual_ref="p.15",
            light_src="TOP",
            **({"sublabel": sub} if sub else {}),
            **two(*c),
        )
    for i in range(5):
        P.put(
            "key_square",
            f"{side}.cue{i + 1}",
            (d24(x), d24(215.62 + 20.32 * i)),
            sec,
            f"Cue point {i + 1}, {side} strip",
            label=str(i + 1),
            manual_ref="p.15",
            light_src="TOP",
            **two(GRN, YEL),
        )
one = lambda c: dict(light=c, light_src="NIGHT")
for n, x in ((1, 51.77), (2, 82.25)):
    P.put(
        "key_square",
        f"mic{n}.on",
        (d24(x), d24(20.04)),
        f"mic {n}",
        f"Microphone {n} on",
        label=f"MIC {n}",
        manual_ref="p.13",
        **one(GRN),
    )
    P.put(
        "key_wide",
        f"mic{n}.flexfx",
        (d24(x), d24(131.80)),
        f"mic {n}",
        f"Microphone {n} to FlexFX",
        label="FLEXFX",
        manual_ref="p.13",
        **one(BLU),
    )
for n, x in enumerate(PGM, 1):
    P.put(
        "key_wide",
        f"pgm{n}.flexfx",
        (d24(x), d24(205.46)),
        f"pgm {n}",
        f"Program {n} to FlexFX",
        label="FLEXFX",
        manual_ref="p.12",
        **one(BLU),
    )
    P.put(
        "key_wide",
        f"pgm{n}.cue",
        (d24(x), d24(223.24)),
        f"pgm {n}",
        f"Program {n} to the headphones",
        label="CUE",
        manual_ref="p.12",
        **one(AMB),
    )
for id, p, x, y, nm, lab, c in (
    ("fx.ext_insert", "key_wide", 51.77, 150.85, "Insert of the outside effect", "EXT. INSERT", PNK),
    ("fx.usb_insert", "key_wide", 82.25, 150.85, "Insert of the USB 5 effect", "5 INSERT", PNK),
    ("fx.filter", "key_wide", 47.95, 196.57, "Effect: filter", "FILTER", BLU),
    ("fx.flanger", "key_wide", 67.00, 196.57, "Effect: flanger", "FLANGER", BLU),
    ("fx.phaser", "key_wide", 86.06, 196.57, "Effect: phaser", "PHASER", BLU),
    ("fx.echo", "key_wide", 47.95, 214.40, "Effect: echo", "ECHO", BLU),
    ("fx.robot", "key_wide", 67.00, 214.40, "Effect: robot", "ROBOT", BLU),
    ("fx.reverb", "key_wide", 86.06, 214.40, "Effect: reverb", "REVERB", BLU),
    ("fx.beat_less", "key_wide", 51.77, 232.13, "Shorter beat", "BEAT", AMB),
    ("fx.beat_more", "key_wide", 82.25, 232.13, "Longer beat", "BEAT", AMB),
    ("fx.tap", "key_square", 51.77, 276.58, "Tap the tempo", "TAP", AMB),
    ("fx.on", "key_square", 82.25, 276.58, "FlexFX on", "FLEXFX ON", GRN),
    ("fx.cue", "key_wide", 82.25, 296.90, "FlexFX to the headphones", "CUE", AMB),
):
    P.put(p, id, (d24(x), d24(y)), "flexfx", nm, label=lab, manual_ref="p.16", **one(c))
P.put("key_wide", "mix.mono", (d24(246.08), d24(103.86)), "main", "Main out in mono", label="MONO", manual_ref="p.13", **one(RED))
P.put(
    "key_wide",
    "phones.split_cue",
    (d24(246.08), d24(232.13)),
    "headphones",
    "Split cue",
    label="SPLIT CUE",
    manual_ref="p.13",
    **one(AMB),
)
for i in KR + KS:
    q = T[i]
    P.place("key_base", f"key_base_{i[1:]}", q.x, q.y, est(h_ - 1.83 - 2.5, "right under the cap", 1.0), face="top")

# ---- 8. assign switches, faders ------------------------------------------------------------------------------------------------
P.part(
    "assign_switch",
    "Crossfader assign slide switch, 3 positions",
    "switch",
    dict(
        w=d24(7.75, "slot in the lid"),
        d=d24(3.69, "slot in the lid"),
        h=photo(0.4, "BCUE", "its ribs end about level with the lid", 0.6),
    ),
    dims=dict(
        slot_w=d24(7.75),
        slot_d=d24(3.69),
        lip_w=top(8.4, "with the painted lip", 0.3),
        lip_d=top(4.2, "with the painted lip", 0.3),
        lever_w=d24(3.37, "F518"),
        lever_d=d24(2.82, "F518"),
        rib_pitch=d24(0.85, "fine ribs across the lever"),
        travel=d24(3.4, "A to B", 0.5),
        lever_below=est(2.5, "dark well under the slot", 1),
    ),
    look=dict(type="switch", style="slide, 3 positions", cap_color="#333336"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.3,
        base="surface of the lid; the lever stands in the middle",
        solids=[
            dict(box=[7.6, 3.55, 0.5], at=[0, 0, -2.6], colour="#050506"),
            dict(box=[3.37, 2.82, 2.7], at=[0, 0, -2.5], bevel=0.15, colour="#333336"),
        ]
        + [dict(box=[0.42, 2.82, 0.3], at=[R2(-1.27 + 0.85 * i), 0, 0.1], bevel=0.08, colour="#3a3a3d") for i in range(4)],
    ),
    material="plastic lever behind a slot in the lid",
    colour="#333336",
    finish="satin dark grey",
    detail=["A small ribbed lever in a rectangular slot, moved with a fingertip.", "Left A, middle POST, right B."],
    motion=dict(kind="slide", axis="left and right", travel_mm=d24(3.4, "", 0.5), steps=["A", "POST", "B"]),
    refs=[
        ("TOP", "slot, lever and ribs, F517 to F528"),
        ("BCUE", "two switches close up"),
        ("TOPPH", "PGM 1 at A, the others at B"),
    ],
    build=["Dark well under the slot.", "Lever with four fine ribs."],
)
for n, (x, off) in enumerate(zip(PGM, (-1.7, 1.7, 1.7, 1.7)), 1):
    q = T[SWITCHES[n - 1]]
    P.put(
        "assign_switch",
        f"pgm{n}.assign",
        (q.x, q.y),
        f"pgm {n}",
        f"Program {n} crossfader assign",
        label="CROSSFADER",
        positions=["A", "POST", "B"],
        slot=dict(y=q.y, x0=q.x0, x1=q.x1, w=q.h, r=0.3),
        orientation=None,
        manual_ref="p.12",
    )
C_W = [
    [-10.05, 1.9],
    [10.05, 1.9],
    [9.72, 14.4],
    [9.45, 15.2],
    [8.9, 15.65],
    [8.2, 15.8],
    [-8.2, 15.8],
    [-8.9, 15.65],
    [-9.45, 15.2],
    [-9.72, 14.4],
]
C_N = [
    [-5.8, 1.9],
    [5.8, 1.9],
    [4.95, 12.6],
    [4.7, 13.9],
    [4.1, 14.9],
    [3.2, 15.5],
    [2.3, 15.8],
    [-2.3, 15.8],
    [-3.2, 15.5],
    [-4.1, 14.9],
    [-4.7, 13.9],
    [-4.95, 12.6],
]
CONE = lambda s: dict(
    rz=[[0, 1.9], [2.5, 1.9], [1.75, 9.4], [1.3, 10.5], [0.6, 11.1], [0, 11.2]],
    at=[R2(s * 9.15), 0, 0],
    within=dict(box=[23.0, 11, 30]),
)
CREST = lambda s: dict(
    pts=[
        [R2(s * 11.70), 1.95],
        [R2(s * 11.0), 9.2],
        [R2(s * 10.55), 10.4],
        [R2(s * 10.2), 10.4],
        [R2(s * 10.6), 9.2],
        [R2(s * 11.2), 1.95],
    ],
    d=0.9,
    colour="#f2f2f0",
)
P.part(
    "channel_cap",
    "Channel fader cap, soft black, with a ridge on both narrow ends",
    "fader_cap",
    dict(
        cap=dict(
            w=top(23.0, "with the two ridges; the body alone is 20.1", 0.3),
            d=top(11.6, "base", 0.3),
            h=photo(15.8, "TOPPH+REARPH", "top of the cap", 0.3),
            color="#1b1b1e",
            finish="matt",
            line=True,
            line_color="#f2f2f0",
        )
    ),
    dims=dict(
        base_above_panel=photo(1.9, "REARPH+BFADER", "lower edge", 0.4),
        body_l=top(20.1, "base along the line", 0.3),
        top_l=top(19.2, "upper outline", 0.3),
        top_flat_w=photo(4.6, "BFADER", "flat of the top across the line", 0.8),
        top_edge_r=photo(2.0, "BFADER", "round long upper edges", 0.6),
        line_l=top(15.1, "white line on the top", 0.2),
        line_w=top(0.95, "white line on the top", 0.15),
        ridge_w_base=photo(5.0, "TOPPH+BFADER", "half cone on each narrow end", 1.0),
        ridge_w_top=photo(3.0, "TOPPH+BFADER", "", 1.0),
        ridge_h=photo(11.2, "TOPPH+BFADER", "it ends here with a round tip", 0.8),
        ridge_out=top(1.5, "at its foot", 0.3),
        ridge_line_w=photo(0.9, "BFADER", "white line on its crest", 0.2),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOPPH+BFADER",
        tol=0.4,
        base="surface of the fader panel; long side along x, the slot runs along y",
        solids=[
            dict(pts=C_W, d=13, within=dict(pts=C_N, d=24, turn=90), colour="#1b1b1e"),
            dict(CONE(1), colour="#1b1b1e"),
            dict(CONE(-1), colour="#1b1b1e"),
            CREST(1),
            CREST(-1),
            dict(box=[15.1, 0.95, 0.1], r=0.47, at=[0, 0, 15.75], colour="#f2f2f0"),
        ],
    ),
    material="soft-touch plastic",
    colour="#1b1b1e",
    finish="matt, soft, shows fingerprints; white lines",
    detail=[
        "A saddle with leaning sides and round long upper edges.",
        "On both narrow ends a half cone stands out: wide at the foot, narrow and round above; a white line runs down its crest from h 10.4 to the foot.",
        "A second thin white line lies on the top, it does not reach the ends.",
        "It rides 1.9 mm over the panel on the flat steel lever of the slide pot (its own piece).",
    ],
    motion=dict(kind="slide", axis="along the slot", travel_mm=d24(44.45, "from the 10 to the 0 of its printed scale", 1.0)),
    mount="pushed on the lever of the slide pot; two pots share one board (21278)",
    refs=[
        ("BFADER", "four caps close up"),
        ("TOPPH", "from straight above"),
        ("BPROD", "from the front"),
        (title("21278"), "the pair of slide pots under it"),
    ],
    build=[
        "Take the body that the wide and the narrow outline share.",
        "Set a half cone on each narrow end, a white line on its crest.",
        "Lay the white line on the top.",
    ],
    unknown=["its RANE number: the shop has only the later caps 20930 and 20066"],
)
P.part(
    "crossfader_cap",
    "Crossfader cap, satin black with sharp edges and a wide white stripe",
    "fader_cap",
    dict(
        cap=dict(
            w=top(20.5, "base, along the stripe", 0.3),
            d=top(11.1, "base, across the stripe", 0.3),
            h=photo(15.5, "TOPPH+REARPH", "top of the cap", 0.3),
            color="#17171a",
            finish="satin",
            line=True,
            line_color="#f4f4f2",
        )
    ),
    dims=dict(
        base_above_panel=photo(1.9, "BFADER", "lower edge", 0.4),
        top_l=top(19.2, "upper edge along the stripe", 0.3),
        top_w=top(8.4, "upper edge across the stripe", 0.3),
        stripe_w_top=top(1.95, "on the top", 0.15),
        stripe_w_base=top(1.4, "at the foot of both narrow ends", 0.3),
        edge_r=photo(0.4, "BFADER", "edges look sharp", 0.2),
    ),
    look=dict(type="crossfader"),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOPPH+BFADER",
        tol=0.4,
        base="surface of the fader panel; long side along x",
        solids=[
            dict(
                pts=[[-10.25, 1.9], [10.25, 1.9], [9.62, 15.3], [9.45, 15.5], [-9.45, 15.5], [-9.62, 15.3]],
                d=13,
                within=dict(
                    pts=[[-5.55, 1.9], [5.55, 1.9], [4.25, 15.25], [4.0, 15.5], [-4.0, 15.5], [-4.25, 15.25]], d=24, turn=90
                ),
                colour="#17171a",
            ),
            dict(
                pts=[[-10.33, 1.92], [10.33, 1.92], [9.7, 15.35], [9.5, 15.57], [-9.5, 15.57], [-9.7, 15.35]],
                d=4,
                within=dict(
                    pts=[[-0.7, 1.92], [0.7, 1.92], [0.97, 15.35], [0.97, 15.57], [-0.97, 15.57], [-0.97, 15.35]], d=24, turn=90
                ),
                colour="#f4f4f2",
            ),
        ],
    ),
    material="ABS",
    colour="#17171a",
    finish="satin black, printed white stripe",
    detail=[
        "A plain trapezoid with flat leaning sides and sharp edges.",
        "One white stripe runs up one narrow end, over the top and down the other end; it narrows from 1.95 to 1.4 toward the foot.",
        "It rides on the bright steel blade of the magnetic carrier (its own piece); a bit of it shows between cap and panel.",
    ],
    motion=dict(kind="slide", axis="along the slot", travel_mm=est(45, "the slot is 51.8 long, the blade about 7", 2)),
    mount="pushed on the blade of the carrier of the magnetic fader 20641-A",
    refs=[
        ("BFADER", "the cap close up"),
        ("TOPPH", "from straight above"),
        ("BFRONT", "from the front"),
        ("XF", "the magnetic fader under it"),
    ],
    build=[
        "Take the body that both outlines share.",
        "Lay the white stripe over it, 0.07 proud.",
        "Turn it by 90 degrees: the stripe runs front to rear.",
    ],
    unknown=["its RANE number: the shop has only the later cap 20066"],
)
for n, s in enumerate(FADERS, 1):
    q = T[s]
    y = top((294.45, 293.73, 293.73, 293.73)[n - 1], "as on the maker photo; any place in the slot is right", 1.0)
    P.put(
        "channel_cap",
        f"fader.pgm{n}",
        (q.x, y),
        "faders",
        f"Program {n} fader",
        label=f"PGM {n}",
        slot=dict(x=q.x, y0=q.y0, y1=q.y1, w=q.w, r=1.76),
        scale=dict(
            x0=R2(q.x - 9.9),
            x1=R2(q.x + 9.9),
            y0=249.34,
            y1=293.79,
            ticks=11,
            major_every=10,
            line_mm=0.352,
            major_line_mm=0.352,
            color="#999999",
        ),
        manual_ref="p.12",
    )
q = T["F452"]
P.put(
    "crossfader_cap",
    "fader.crossfader",
    (top(144.0, "as on the maker photo; any place in the slot is right", 1.0), q.y),
    "faders",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=q.y, x0=q.x0, x1=q.x1, w=q.h, r=1.76),
    scale=dict(
        x0=144.45, x1=182.55, y0=322.96, y1=347.09, ticks=11, major_every=10, line_mm=0.356, major_line_mm=0.356, color="#999999"
    ),
    manual_ref="p.12",
)
# ---- 8b. what one sees through the openings: fader units, tab beside the SOURCE knobs ----------------------------------------------
LEVER = [
    [-3.99, 0],
    [3.99, 0],
    [3.99, 5.0],
    [2.5, 5.0],
    [2.5, 14.7],
    [2.2, 15.0],
    [-2.2, 15.0],
    [-2.5, 14.7],
    [-2.5, 5.0],
    [-3.99, 5.0],
]
UNDER = R2(h_ - 1.905 - 1.22)  # underside of the bracket sheet, the fader units hang there
P.part(
    "fader_lever",
    "Flat steel lever that carries a fader cap",
    "other",
    dict(
        w=cad(7.98, "foot, along the slot", 0.3),
        d=cad(1.2, "thickness", 0.2),
        h=cad(15.0, "from the pot to its tip; about 10 of it are inside the cap", 0.4),
    ),
    dims=dict(
        foot_h=cad(5.0, "wide part", 0.3), neck_w=cad(5.0, "narrow part above it", 0.3), corner_r=cad(0.3, "upper corners", 0.2)
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        c="drw",
        src="CAD+BFRONT",
        tol=0.3,
        base="upper side of the fader unit, just under the bracket sheet; its wide side runs along x at rotation 0",
        solids=[dict(pts=LEVER, d=1.2, colour="#c9cbcc", metal=True)],
    ),
    material="steel, bright",
    colour="#c9cbcc",
    finish="bright, satin",
    detail=[
        "Only a short bright bit shows between the panel and the cap.",
        "In the slide pots the wide side runs along the slot (front to rear); in the crossfader it runs left to right.",
    ],
    refs=[
        ("CAD", "five levers over the bracket"),
        ("BFRONT", "bright levers under the caps, seen from the front"),
        ("BFADER", "the lever at the foot of the crossfader cap"),
        (title("21278"), "two pots with their levers"),
        ("XF", "blade of the magnetic fader with an oval window"),
    ],
    build=["Flat plate with a wide foot and a narrow neck.", "Moves with its cap."],
    unknown=["window in the blade of the crossfader: only on the picture of the loose unit"],
)
P.part(
    "slide_pot",
    "Slide pot of a channel fader, 45 mm, under the slot",
    "other",
    dict(w=cad(16.53, "body", 0.3), d=cad(72.65, "body along the slot", 0.4), h=cad(10.0, "body", 0.3)),
    maker_part="21278, 22035",
    dims=dict(
        slot_w=photo(2.6, "BFX1", "opening of the pot, a little narrower than the slot of the panel", 0.5),
        slot_l=est(50, "the lever travels 44.45 and is 5 wide at the neck", 3),
        board_w=cad(51.8, "one circuit board carries two pots", 0.4),
        board_d=cad(79.0, "", 0.4),
        pitch=d24(33.02, "from pot to pot"),
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        c="drw",
        src="CAD+BFX1",
        tol=0.5,
        base="underside of the pot",
        solids=[
            dict(box=[16.53, 72.65, 10.0], r=0.6, colour="#26272c"),
            dict(box=[2.6, 50, 9.2], at=[0, 0, 1.0], cut=True),
            dict(box=[2.5, 49.8, 0.3], at=[0, 0, 1.0], colour="#4a3322"),
            dict(box=[0.4, 46.0, 6.5], at=[-1.05, 1.5, 1.4], colour="#a08a4c", metal=True),
        ],
    ),
    material="painted steel housing, brown laminate inside, brass rail",
    colour="#26272c",
    finish="dark grey paint outside",
    detail=[
        "Looking down into the slot one sees brown laminate at the rear end, a brass-coloured rail along the left wall and black on the right.",
        "Two pots share one green circuit board, 51.8 x 79.0, screwed under the bracket with four screws.",
    ],
    refs=[
        ("CAD", "boxes of the four pots and the two boards"),
        ("BFX1", "look into the open slots of PGM 1 and PGM 2"),
        (title("21278"), "two pots on their board"),
    ],
    build=["Dark box with a slot in its upper side.", "Brown floor, brass rail on the left wall."],
    unknown=["maker of the pot"],
)
P.part(
    "mag_fader",
    "Magnetic crossfader unit: two end blocks, two rods, carrier, circuit board",
    "other",
    dict(w=cad(76.2, "over both end blocks, 3.0 in", 0.3), d=cad(25.4, "1.0 in", 0.3), h=cad(19.18, "end blocks", 0.3)),
    maker_part="20641-A",
    dims=dict(
        end_block_w=cad(6.35, "each", 0.2),
        rod_dia=photo(2.9, "XF", "scaled by 76.2 over the end blocks", 0.5),
        rod_pitch=photo(15.5, "XF", "from the front to the rear rod", 3),
        slot_from_rear=cad(3.6, "the blade stands near the rear edge of the unit, not in its middle", 0.7),
        screw_hole_dia=photo(3.0, "XF", "one in the top of each end block", 0.5),
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        c="drw",
        src="CAD+XF",
        tol=0.8,
        base="underside of the circuit board",
        solids=[dict(box=[76.2, 25.4, 1.6], colour="#1d7a35")]
        + [dict(box=[6.35, 25.4, 17.6], at=[s * 34.92, 0, 1.58], bevel=0.6, colour="#1b1b1e") for s in (-1, 1)]
        + [
            dict(cyl=[2.9, 64], at=[-32, y, z], axis=[1, 0, 0], colour="#c8cacd", metal=True)
            for y, z in ((-8.3, 11.0), (7.2, 7.0))
        ]
        + [
            dict(box=[17.0, 9.0, 8.5], at=[-19.5, -8.3, 7.0], bevel=0.8, colour="#17171a"),
            dict(box=[8.0, 17.5, 4.0], at=[-19.5, 0, 6.5], bevel=0.6, colour="#17171a"),
        ],
    ),
    material="glass-filled plastic blocks, steel rods, plastic carrier, circuit board",
    colour="#1b1b1e",
    finish="matt black blocks, polished rods, green board",
    detail=[
        "Hidden under the bracket: through the slot one sees only black.",
        "The carrier is black in the manual of 2010, clear in the later manual, gold-coloured in the later spare part.",
    ],
    refs=[
        ("CAD", "the block under the crossfader slot, outer sizes"),
        ("XF", "the unit on its own"),
        (title("20641-A"), "the later spare part with its gold-coloured carrier"),
    ],
    build=["Board, two end blocks, two rods, carrier.", "The blade (its own piece) stands on the carrier."],
    unknown=["inner sizes of the carrier"],
)
for n, s in enumerate(FADERS, 1):
    q = T[s]
    P.place(
        "slide_pot",
        f"fader.pgm{n}_pot",
        q.x,
        drw(271.7, "CAD", "middle of the body, 90.0 behind the bracket flange", 0.7),
        R2(UNDER - 10.0),
        face="top",
    )
    P.place(
        "fader_lever",
        f"fader.pgm{n}_lever",
        q.x,
        top((294.45, 293.73, 293.73, 293.73)[n - 1], "under its cap", 1.0),
        UNDER,
        face="top",
        rot=90,
        parent=f"fader.pgm{n}",
    )
P.place(
    "mag_fader",
    "fader.crossfader_unit",
    cad(163.5, "middle of the crossfader slot", 0.7),
    cad(344.3, "its rear edge lies 3.3 behind the middle of the slot", 1.0),
    R2(UNDER - 19.18),
    face="top",
)
P.place(
    "fader_lever",
    "fader.crossfader_lever",
    top(144.0, "under its cap", 1.0),
    T["F452"].y,
    UNDER,
    face="top",
    parent="fader.crossfader",
)
P.part(
    "source_tab",
    "Locating tab of a SOURCE switch in its round hole",
    "other",
    dict(
        w=top(0.95, "bright end of the tab", 0.15),
        d=top(2.9, "bright end of the tab", 0.2),
        h=est(2.0, "only its end is seen", 1.0),
    ),
    dims=dict(
        opening_dia=top(3.85, "round hole in the lid", 0.15),
        lean_deg=top(8, "its rear end leans to the right", 3),
        from_hole_middle=top(0.45, "the tab stands right of the middle of the hole", 0.2),
        below_lid=est(0.3, "its end lies about level with the lid", 0.5),
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOPPH+BMAIN",
        tol=0.3,
        base="surface of the lid",
        solids=[
            dict(cyl=[3.9, 0.1], at=[0, 0, -2.6], colour="#050506"),
            dict(box=[0.95, 2.9, 2.2], at=[0.45, 0, -2.5], turn=8, bevel=0.15, colour="#b9bab8", metal=True),
        ],
    ),
    material="steel, bright",
    colour="#b9bab8",
    finish="bright",
    detail=[
        "A round hole of 3.85 mm half under the skirt of each SOURCE knob, right of it, between the figures 2 or 4 and the knob.",
        "The bright end of the switch's locating tab stands in it; the rest of the hole is black.",
    ],
    refs=[
        ("TOPPH", "all four from straight above"),
        ("BMAIN", "the hole beside PGM 4 SOURCE"),
        ("TOP", "the drawing leaves the hole out"),
    ],
    build=["Round hole, black inside.", "Bright flat tab in it, 0.45 right of the middle, turned by 8 degrees."],
)
for n, (x, y) in enumerate(INDEX, 1):
    P.place("source_tab", f"pgm{n}.source_tab", top(x, "7.75 right of the knob", 0.15), top(y, "", 0.2), H, face="top")


# ---- 9. level lights, display --------------------------------------------------------------------------------------------------
P.part(
    "led_lens",
    "Level light: clear 3 mm light pipe in a round hole",
    "lens",
    dict(
        dia=tp(3.0, title("18173"), "3 mm in the part name; the photo gives 3.2", 0.2),
        h=photo(0, "BMAIN+LIT", "its face lies about level with the lid", 0.3),
    ),
    maker_part="18173",
    dims=dict(
        opening_dia=d24(4.04, "F649 to F712"),
        length=tp(6.0, title("18173"), "6 mm in the part name", 0.2),
        per_strip=tp(8, title("18173"), "8 positions on one strip"),
        strip_pitch=d24(5.08, "from light to light"),
        dome=est(0.3, "the end looks slightly rounded", 0.2),
    ),
    look=dict(type="led", style="clear round lens in a dark ring"),
    profile=dict(
        kind="solids",
        c="photo",
        src="BMAIN+TOPPH",
        tol=0.3,
        base="surface of the lid",
        solids=[
            dict(cyl=[4.0, 0.4], at=[0, 0, -1.9], colour="#0c0c0d"),
            dict(rz=[[0, -1.6], [1.5, -1.6], [1.5, -0.3], [1.2, -0.08], [0.7, 0], [0, 0]], colour="#8d877c"),
        ],
    ),
    light=dict(colour="red, amber or green, see the meter"),
    material="clear acrylic",
    colour="#8d877c",
    finish="clear, looks brown-grey when it is off; a small bright spot in the middle",
    detail=[
        "Eight of them are one moulded strip behind the lid.",
        "A dark ring of about 0.5 mm shows between the lens and the edge of its hole.",
        "Lit, the whole lens glows and paints the wall of the hole.",
    ],
    refs=[
        ("BMAIN", "five rows, off"),
        ("LIT", "lit: amber and green"),
        ("TOPPH", "all 64 from above"),
        ("TOP", "holes 4.04"),
        (title("18173"), "the strip in the parts list"),
    ],
    build=["Clear rod in the middle of the hole, level with the lid, black below it."],
)
P.part(
    "led_base",
    "Black holder of eight light pipes",
    "other",
    dict(w=est(6.0, "not in the part name", 1.5), d=d24(40.64, "8 times 5.08", 0.5), h=est(3.0, "not in the part name", 1.5)),
    maker_part="18172",
    dims=dict(positions=tp(8, title("18172"), "8 positions"), pitch=d24(5.08)),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        c="est",
        src=title("18172"),
        tol=1.5,
        base="its lower side",
        solids=[dict(box=[6.0, 40.64, 3.0], colour="#0c0c0d")],
    ),
    material="black plastic",
    colour="#0c0c0d",
    finish="matt, hidden under the lid",
    refs=[(title("18172"), "the holder in the parts list"), ("TOPPH", "its black face in the ring round every lens")],
    build=["Black bar under each column of eight, with a gasket 18615."],
    unknown=["width and height"],
)
METER = ["#ff2a1f", "#ffa012", "#ffa012"] + ["#2fdc3a"] * 5
for id, sec, nm, first in (
    ("mic1.meter", "mic 1", "Microphone 1 level", 649),
    ("mic2.meter", "mic 2", "Microphone 2 level", 657),
    ("pgm1.meter", "pgm 1", "Program 1 level", 665),
    ("pgm2.meter", "pgm 2", "Program 2 level", 673),
    ("pgm3.meter", "pgm 3", "Program 3 level", 681),
    ("pgm4.meter", "pgm 4", "Program 4 level", 689),
    ("mix.meter_left", "main", "Main level, left", 697),
    ("mix.meter_right", "main", "Main level, right", 705),
):
    row = sorted((T[f"F{i}"] for i in range(first, first + 8)), key=lambda q: float(q.y))
    made = []
    for i, q in enumerate(row, 1):
        P.place("led_lens", f"{id}.light_{i}", q.x, q.y, H, face="top")
        made.append(f"{id}.light_{i}")
    P.place("led_base", f"{id}.holder", row[0].x, d24((float(row[0].y) + float(row[-1].y)) / 2), R2(h_ - 1.905 - 3.2), face="top")
    P.control_of(
        made,
        id,
        (row[0].x, d24((float(row[0].y) + float(row[-1].y)) / 2)),
        sec,
        nm,
        "led_meter",
        w=3.0,
        d=38.56,
        h=0.0,
        inside=True,
        leds=dict(
            count=8,
            pitch=5.08,
            y0=R2(float(row[0].y)),
            columns=[R2(float(row[0].x))],
            dia=3.0,
            colors=METER,
            shape="round",
            note="from the rear: 1 red (OL, never seen lit), 2 amber (+6 and +3), 5 green (0 to -18)",
        ),
        scale=["OL", "+6", "+3", "0", "-3", "-6", "-12", "-18"] if sec == "main" else None,
        manual_ref="p.12, p.13",
        light_src="LIT",
    )
q = T["F646"]
P.part(
    "display",
    "Effects display: clear window over a blue lit LCD",
    "display",
    dict(
        w=d24(36.07, "opening in the lid; the photo gives 36.2"),
        d=d24(12.06, "opening in the lid; the photo gives 12.6", 0.4),
        h=est(-0.5, "the clear window lies just under the lid (minus)", 0.5),
    ),
    maker_part="19305",
    dims=dict(
        opening_w=d24(36.07),
        opening_d=d24(12.06, "F646", 0.4),
        window_w=d24(36.77, "F647: the clear window under the opening"),
        window_d=d24(12.77, "F647"),
        active_w=top(32.0, "dark blue field of the picture", 0.3),
        active_d=top(7.9, "dark blue field of the picture", 0.3),
        active_y=top(167.15, "middle, from the rear edge of the lid", 0.3),
        letter_h=top(1.95, "capitals, dot matrix with serifs", 0.2),
        letter_pitch=top(2.25, "from letter to letter", 0.15),
        row_pitch=top(2.95, "from row to row; two rows of letters and one row for a bar", 0.2),
        window_below_lid=est(0.5, "0 to 1 mm", 0.5),
        lcd_below_lid=est(2.5, "the lit rear wall of the well is seen from the front at an angle", 1.0),
    ),
    look=dict(type="display", style="lcd", screen=dict(x=67.01, y=167.15, w=32.0, d=7.9), accent="#0b70c4"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+BDISP",
        tol=0.4,
        base="surface of the lid",
        solids=[
            dict(box=[36.77, 12.77, 0.5], at=[0, 0, -3.0], colour="#1b9fd6", glow=0.8),
            dict(box=[32.0, 7.9, 0.06], at=[0, -0.31, -2.5], colour="#0b63b8", glow=0.6),
            dict(box=[36.77, 12.77, 1.2], at=[0, 0, -1.7], colour="#8fd0f0", alpha=0.18),
        ],
    ),
    light=dict(colour="#1b9fd6", where="whole field, bright cyan border, darker blue behind the letters"),
    material="polycarbonate window over an LCD with blue backlight",
    colour="#1b3260",
    finish="gloss window; letters light blue-white dot matrix",
    detail=[
        "Row 1 and 2: letters, for example BPM:120 * 1/1 and TIME: 500ms, or the name of the effect and its depth (REVERB, 15%).",
        "Row 3: a bar that grows from the left.",
        "Seen at an angle the rear wall of the well is a bright strip: the light spills round the LCD.",
        "Off: saturated dark blue glass (#1b3260), with a row of fine bright upright strips (the contacts of the LCD) along the rear edge of the well.",
    ],
    refs=[
        ("BDISP", "lit, close up in the dark"),
        ("TOPPH", "lit, straight from above: REVERB 15%"),
        ("BFX1", "the field round it"),
        ("TOP", "opening and window"),
        (title("19305"), "the window in the parts list"),
    ],
    build=[
        "Well under the opening with a light blue lit floor.",
        "Darker blue field 32.0 x 7.9 on it, dot matrix letters.",
        "Clear window just under the lid.",
    ],
    unknown=["maker and pixel count of the LCD"],
)
P.put(
    "display",
    "fx.display",
    (q.x, q.y),
    "flexfx",
    "FlexFX display",
    label="FLEXFX",
    manual_ref="p.18",
    light="#1b9fd6",
    light_src="BDISP",
)

# ---- 10. rear wall: sockets (own x runs to the right as one looks at the wall, own y down) -----------------------------------------
wput = lambda part, id, x, z, sec, nm, lab=None, sub=None, **kw: P.put(
    part,
    id,
    (
        rear(x, "middle, corrected for how far it stands out"),
        rear(z, "middle above the desk, corrected for how far it stands out"),
    ),
    sec,
    nm,
    face="rear",
    face_y=REAR,
    manual_ref="p.11",
    **{k: v for k, v in dict(kw, label=lab, sublabel=sub).items() if v is not None},
)
P.part(
    "xlr_out",
    "XLR male socket (MAIN OUT)",
    "socket",
    dict(dia=rear(21.7, "black ring in the wall"), protrude=rear(1.6, "front of the ring", 1.0)),
    dims=dict(
        opening_dia=rear(16.5, "opening for the plug"),
        pin_pitch=rear(3.97, "two pins left and right of the middle"),
        pin_low=rear(3.9, "third pin under the middle"),
        pin_dia=est(2.4, "usual XLR pin", 0.3),
        key_w=photo(3.0, "DTBACK", "notch in the opening at the upper right", 0.8),
    ),
    look=dict(type="socket", style="xlr_m"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REARPH",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(rz=[[8.25, 0], [10.85, 0], [10.85, 1.2], [10.45, 1.6], [8.6, 1.6], [8.25, 1.2], [8.25, 0]], colour="#111113"),
            dict(cyl=[16.6, 0.1], colour="#060607"),
        ]
        + [
            dict(rz=[[0, 0.1], [1.2, 0.1], [1.2, 1.0], [0.9, 1.35], [0, 1.45]], at=[a, b, 0], colour="#c9a24a", metal=True)
            for a, b in ((3.97, 0), (-3.97, 0), (0, 3.9))
        ],
    ),
    material="black plastic housing, gold-plated pins",
    colour="#111113",
    finish="satin black",
    detail=[
        "The three pins stand in a deep dark well; only their tips catch light.",
        "Two black pan head screws hold it, upper left and lower right as one looks at the rear.",
        "No push tab: a male socket has none.",
    ],
    refs=[
        ("REARPH", "both sockets close up"),
        ("BUSB", "at an angle, close up"),
        ("DTBACK", "both on a production unit"),
        ("REAR_D", "what they are"),
    ],
    build=["Ring with a rounded edge, dark well, three gold pins.", "Screws are pieces of their own."],
    standard="XLR 3 pin male",
    unknown=["depth of the well (usual 16 mm)"],
)
for id, x, z, nm, lab in (
    ("main.out_right", 283.76, 59.07, "Main out, right", "RIGHT"),
    ("main.out_left", 258.78, 59.0, "Main out, left", "LEFT"),
):
    wput("xlr_out", id, x, z, "main out", nm, lab)
P.part(
    "jack_quarter",
    "1/4 in socket, black plastic with a threaded nose",
    "socket",
    dict(dia=drw(10.9, "S64R+REARPH", "nose, 10.8 to 11.0", 0.3), protrude=rear(7.5, "front of the nose", 0.8)),
    maker_part="7473",
    dims=dict(
        hole_dia=rear(6.7, "bore"),
        depth_inside=est(30, "usual for a 1/4 in jack", 4),
        thread_pitch=photo(0.8, "S64PH", "turned thread on the spare part picture", 0.3),
    ),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REARPH+S64R",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(rz=[[3.35, 0], [5.45, 0], [5.45, 6.8], [4.9, 7.5], [4.1, 7.5], [3.35, 6.8], [3.35, 0]], colour="#161618"),
            dict(cyl=[6.7, 0.5], at=[0, 0, 1.0], colour="#030303"),
        ],
    ),
    material="black plastic",
    colour="#161618",
    finish="satin black, turned thread, round edge at the mouth",
    detail=["The nickel hex nut (its own piece) holds it from outside."],
    refs=[
        ("DTBACK", "six sockets on a production unit"),
        ("REARPH", "the same, close up"),
        ("BUSB", "BOOTH OUT at an angle"),
        (title("7473"), "the socket on its own"),
    ],
    build=["Turn the nose with a round mouth.", "Close the bore with black inside."],
)
HEX = lambda af, r=0: [[R2(af / 2 / cos(30) * cos(a)), R2(af / 2 / cos(30) * sin(a))] for a in range(0, 360, 60)]
P.part(
    "jack_nut",
    "Nickel hex nut of the 1/4 in sockets",
    "other",
    dict(
        w=drw(15.7, "S64R", "across the corners", 0.3),
        hgt=drw(13.9, "S64R", "across the flats", 0.3),
        protrude=drw(1.4, "S64R", "thickness", 0.3),
    ),
    maker_part="3088",
    dims=dict(hole_dia=drw(11.2, "S64R", "thread", 0.3)),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="S64R+DTBACK",
        tol=0.4,
        base="face of the rear wall",
        solids=[dict(xy=HEX(13.9), holes=[circle(0, 0, 11.0, 30)], h=1.4, colour="#cfd1d3", metal=True)],
    ),
    material="nickel-plated steel",
    colour="#cfd1d3",
    finish="bright nickel, thin bevel",
    detail=["Every nut stands at its own angle.", "The first units (press photo of 2010, data sheet photo) have no such nuts."],
    refs=[
        ("DTBACK", "six bright nuts"),
        ("BUSB", "two of them at an angle"),
        ("BBACK", "all of them from above"),
        (title("3088"), "the nut on its own"),
    ],
    build=["Thin hexagon with a round hole, under the nose."],
)
for i, (id, x, z, sec, nm, lab) in enumerate(
    (
        ("booth.out_right", 235.8, 53.1, "booth out", "Booth out, right", "RIGHT"),
        ("booth.out_left", 217.95, 53.05, "booth out", "Booth out, left", "LEFT"),
        ("loop.return_right", 164.7, 19.9, "flexfx loop", "FlexFX loop return, right", "RIGHT"),
        ("loop.return_left", 148.25, 19.9, "flexfx loop", "FlexFX loop return, left", "LEFT"),
        ("loop.send_right", 131.7, 19.9, "flexfx loop", "FlexFX loop send, right", "RIGHT"),
        ("loop.send_left", 115.1, 19.9, "flexfx loop", "FlexFX loop send, left", "LEFT"),
    )
):
    wput("jack_quarter", id, x, z, sec, nm, lab)
    P.place("jack_nut", id + "_nut", rear(x), REAR, rear(z), face="rear", rot=(11 + 17 * i) % 60)
GOLD = "#c9a55c"
for id, nm, c, cn in (
    ("rca_white", "RCA socket, gold, white insert (left)", "#e9e9e4", "white"),
    ("rca_red", "RCA socket, gold, red insert (right)", "#bf2a22", "red"),
    ("rca_orange", "RCA socket, gold, orange insert (S/PDIF)", "#e8841c", "orange"),
):
    P.part(
        id,
        nm,
        "socket",
        dict(dia=rear(8.3, "gold barrel"), protrude=rear(5.7, "front edge of the barrel, 5.3 to 6.0", 0.6)),
        maker_part="12058" if cn != "orange" else None,
        dims=dict(
            wall_hole_dia=drw(11.1, "S64R", "hole in the wall", 0.3),
            shield_dia=drw(10.49, "S64R", "nickel shield ring in the hole", 0.3),
            notches=rear(4, "small gaps in the shield ring"),
            insert_dia=rear(6.4, "plastic insert"),
            hole_dia=drw(3.43, "S64R", "hole for the pin", 0.3),
        ),
        look=dict(type="socket", style="rca", insert_color=c),
        profile=dict(
            kind="solids",
            c="photo",
            src="REARPH+S64R",
            tol=0.4,
            base="face of the rear wall",
            solids=[
                dict(cyl=[11.1, 0.04], colour="#050506"),
                dict(rz=[[4.15, 0], [5.25, 0], [5.25, 0.4], [4.15, 0.6], [4.15, 0]], colour="#b9b3a6", metal=True),
            ]
            + [
                dict(box=[1.0, 2.2, 2.0], at=[R2(5.0 * sin(a)), R2(5.0 * cos(a)), 0.05], turn=-a, cut=True)
                for a in (45, 135, 225, 315)
            ]
            + [
                dict(rz=[[3.2, 0], [4.15, 0], [4.15, 5.3], [3.85, 5.7], [3.2, 5.6], [3.2, 0]], colour=GOLD, metal=True),
                dict(rz=[[1.72, 0], [3.2, 0], [3.2, 4.9], [2.9, 5.1], [1.95, 5.1], [1.72, 4.9], [1.72, 0]], colour=c),
                dict(cyl=[3.44, 0.4], at=[0, 0, 1.5], colour="#030303"),
            ],
        ),
        material="gold-plated brass, plastic insert, nickel shield",
        colour=GOLD,
        finish=f"polished gold, satin {cn} insert",
        detail=[
            "Barrel on a bright nickel ring that shows small gaps; a thin dark gap to the hole in the wall.",
            f"Insert {cn}.",
            "Four sockets are one block behind the wall, held by a black screw in their middle.",
        ],
        refs=[
            ("REARPH", "all sockets close up"),
            ("BMIC", "gold barrels from the side"),
            ("DTBACK", "production unit"),
            ("S64R", "the same block on the sister mixer, sizes"),
        ]
        + ([(title("12058"), "the block on its own")] if cn != "orange" else []),
        build=["Nickel ring with four gaps, gold barrel, insert, dark pin hole."],
        unknown=[] if cn != "orange" else ["RANE number of the block with orange inserts"],
    )
for a, sec, nm, xl, zl, xr, zr in (
    ("session.out", "session", "Session out", 199.74, 66.27, 199.81, 52.50),
    ("session.in", "session", "Session in", 185.72, 66.22, 185.96, 52.37),
    ("aux.4", "aux inputs", "Aux input 4", 169.21, 66.17, 169.38, 51.97),
    ("aux.3", "aux inputs", "Aux input 3", 155.10, 66.04, 155.28, 51.93),
    ("aux.2", "aux inputs", "Aux input 2", 141.25, 66.08, 141.26, 51.88),
    ("aux.1", "aux inputs", "Aux input 1", 127.13, 65.95, 127.25, 51.84),
    ("input.4", "analog inputs", "Analog input 4", 98.48, 33.07, 98.70, 18.83),
    ("input.3", "analog inputs", "Analog input 3", 84.46, 33.10, 84.77, 19.20),
    ("input.2", "analog inputs", "Analog input 2", 69.92, 32.88, 70.24, 19.14),
    ("input.1", "analog inputs", "Analog input 1", 55.97, 33.09, 56.04, 19.26),
):
    wput("rca_white", f"{a}_left", xl, zl, sec, f"{nm}, left", "L")
    wput("rca_red", f"{a}_right", xr, zr, sec, f"{nm}, right", "R")
for n, x, z in ((2, 195.51, 33.64), (1, 181.42, 33.60), (4, 195.66, 19.58), (3, 181.50, 19.62)):
    wput("rca_orange", f"spdif.{n}", x, z, "s/pdif", f"S/PDIF input {n}", str(n))
P.part(
    "ground_post",
    "Phono ground post: hub, neck and knurled nut",
    "terminal",
    dict(
        dia=drw(12.0, "S64R+REARPH", "knurled nut, 11.2 drawn, 12.0 on the photo", 0.5),
        protrude=pub(
            16.5, "DIM", "printed on the drawing: .65 in projection for posts; the nut turns, photos show up to 18", 1.0
        ),
    ),
    maker_part="19208",
    dims=dict(
        hub_dia=drw(9.8, "S64R", "knurled hub at the wall", 0.5),
        neck_dia=drw(9.19, "S64T", "smooth neck"),
        nut_l=drw(5.7, "S64T", "knurled nut", 0.4),
        face_dia=photo(10.2, "S64PH", "flat face", 0.5),
    ),
    look=dict(type="terminal", style="knurled thumb nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="S64T+SIDE",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [4.9, 0],
                    [4.9, 4.5],
                    [4.6, 4.9],
                    [4.6, 10.6],
                    [5.6, 10.9],
                    [6.0, 11.3],
                    [6.0, 15.9],
                    [5.6, 16.3],
                    [5.1, 16.5],
                    [0, 16.5],
                ],
                colour="#b9b6ae",
                metal=True,
            )
        ],
    ),
    material="nickel-plated brass",
    colour="#b9b6ae",
    finish="bright nickel, diamond knurl on hub and nut, flat face",
    detail=[
        "Three bodies seen from the side: knurled hub at the wall, smooth neck, wide knurled nut.",
        "Both posts stick out behind the lid: they are the only rear pieces one sees from straight above.",
    ],
    refs=[
        ("SIDE", "posts in the side view, .65 in"),
        ("BMIC", "one post close up"),
        ("SHERO", "both posts over the rear edge"),
        (title("19208"), "nut, hub and screw on their own"),
    ],
    build=["Turn the outline.", "Diamond knurl on hub and nut."],
)
wput("ground_post", "ground.2", 98.4, 66.4, "phono grounds", "Phono ground, right post from above")
wput("ground_post", "ground.1", 70.0, 66.1, "phono grounds", "Phono ground, left post from above", "PHONO", "GROUNDS")


def slide(id, nm, w, h, lw, lh, out, steps, travel, off, detail, refs):
    P.part(
        id,
        nm,
        "switch",
        dict(
            w=rear(w, "slot in the wall", 0.3),
            hgt=rear(h, "slot in the wall", 0.3),
            protrude=photo(out, "BMIC", "the lever stands out of the slot", 0.8),
        ),
        dims=dict(lever_w=rear(lw, "lever", 0.2), lever_h=rear(lh, "lever", 0.2), travel=rear(travel, "end to end", 0.4)),
        look=dict(type="switch", style="slide", cap_color="#e6e2d6"),
        profile=dict(
            kind="solids",
            c="photo",
            src="REARPH+BMIC",
            tol=0.4,
            base="face of the rear wall",
            solids=[
                dict(box=[w, h, 0.04], colour="#040404"),
                dict(box=[lw, lh, out], at=[off, 0, 0], bevel=0.12, colour="#e6e2d6"),
            ],
        ),
        material="plastic lever behind a slot in the steel wall",
        colour="#e6e2d6",
        finish="satin ivory",
        detail=detail,
        motion=dict(kind="slide", axis="left and right", travel_mm=rear(travel, "end to end", 0.4), steps=steps),
        refs=refs,
        build=["Black slot, ivory lever block."],
    )


slide(
    "switch_3",
    "Slide switch in the rear wall, 3 positions (PHONO, LINE, S/PDIF)",
    7.18,
    3.0,
    2.2,
    2.2,
    2.0,
    ["P", "L", "S"],
    4.6,
    0,
    ["Three positions; a fingertip or pen moves it."],
    [("BMIC", "close up at an angle"), ("REARPH", "four switches"), ("DTBACK", "production unit")],
)
slide(
    "switch_2",
    "Slide switch in the rear wall, 2 positions (+48, MIC - LINE)",
    5.1,
    2.4,
    2.4,
    2.25,
    0.5,
    ["left", "right"],
    2.6,
    -1.25,
    ["Two positions; its lever ends almost level with the wall, so nobody moves it by accident."],
    [("BMIC", "close up at an angle"), ("REARPH", "both switches"), ("DTBACK", "production unit")],
)
for n, x in ((4, 110.1), (3, 92.05), (2, 73.95), (1, 55.9)):
    wput(
        "switch_3",
        f"input.{n}_select",
        x,
        49.8,
        "analog inputs",
        f"Input {n}: phono, line or S/PDIF",
        "P - L - S",
        positions=["PHONO", "LINE", "S/PDIF"],
    )
wput(
    "switch_2",
    "mic1.phantom",
    11.0,
    49.5,
    "mic inputs",
    "Microphone 1: phantom power 48 V",
    "OFF - +48",
    positions=["OFF", "+48"],
)
wput("switch_2", "mic2.line", 11.2, 16.85, "mic inputs", "Microphone 2: mic or line", "MIC - LINE", positions=["MIC", "LINE"])
P.part(
    "mic_combo",
    "Microphone input: XLR and 1/4 in combination socket",
    "socket",
    dict(dia=rear(24.4, "black ring"), protrude=photo(5.0, "REARPH+BMIC", "front of the ring", 0.8)),
    dims=dict(
        opening_dia=rear(20.0, "opening", 0.5),
        inner_dia=rear(15.8, "inner face", 0.5),
        hole_dia=rear(6.5, "1/4 in hole"),
        pin_hole_dia=rear(2.4, "three pin holes"),
        pin_hole_dx=rear(4.2, "left and right of the middle"),
        pin_hole_low=rear(4.2, "third hole under the middle"),
        tab_w=rear(10.0, "steel PUSH tab", 0.4),
        tab_h=rear(5.5, "steel PUSH tab", 0.4),
        tab_above_middle=rear(14.1, "its middle over the middle of the socket", 0.4),
        tab_neck_w=rear(5.1, "neck under it", 0.4),
        tab_out=photo(8.5, "BMIC", "how far the tab stands out", 2.0),
    ),
    look=dict(type="socket", style="xlr_combo"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REARPH+BMIC",
        tol=0.6,
        base="face of the rear wall",
        solids=[
            dict(rz=[[10.0, 0], [12.2, 0], [12.2, 4.3], [11.6, 5.0], [10.4, 5.0], [10.0, 4.6], [10.0, 0]], colour="#111113"),
            dict(cyl=[20.2, 0.5], colour="#060607"),
            dict(cyl=[15.8, 1.6], at=[0, 0, 0.5], bevel=0.3, colour="#17171a"),
            dict(cyl=[6.5, 0.15], at=[0, 0, 2.05], colour="#020202"),
        ]
        + [dict(cyl=[2.4, 0.12], at=[a, b, 2.06], colour="#020202") for a, b in ((4.2, 0), (-4.2, 0), (0, 4.2))]
        + [
            dict(box=[5.1, 4.6, 1.0], at=[0, -10.7, 5.0], colour="#c4c1b8", metal=True),
            dict(box=[10.0, 5.5, 1.0], at=[0, -14.1, 6.6], bevel=0.25, r=0.5, colour="#c4c1b8", metal=True),
        ],
    ),
    material="black plastic with a steel lever",
    colour="#111113",
    finish="satin black, bright steel tab stamped PUSH",
    detail=[
        "The bright steel tab over the ring opens the lock of the XLR plug.",
        "Three XLR holes round the 1/4 in hole.",
        "Two black pan head screws hold each socket, upper left and lower right as one looks at the rear.",
    ],
    refs=[("BMIC", "both sockets close up at an angle"), ("REARPH", "straight from behind"), ("DTBACK", "production unit")],
    build=["Ring, sunk black face with three pin holes and the jack hole.", "Steel tab on a short neck above it."],
    standard="XLR 3 pin female and 1/4 in combination",
    unknown=["maker of the socket"],
)
wput("mic_combo", "mic1.input", 32.7, 60.6, "mic inputs", "Microphone 1, XLR or 1/4 in", "MIC 1")
wput("mic_combo", "mic2.input", 33.0, 27.9, "mic inputs", "Microphone 2, XLR or 1/4 in", "MIC 2")
P.part(
    "usb_b",
    "USB type B socket, orange insert",
    "socket",
    dict(
        w=rear(12.2, "opening in the wall, filled by the shell"),
        hgt=rear(11.15, "opening in the wall, filled by the shell"),
        protrude=drw(0, "S64T", "the shell ends level with the wall", 0.4),
    ),
    maker_part="17448-R",
    dims=dict(
        opening_w=rear(9.2, "mouth"),
        opening_h=rear(8.4, "mouth"),
        top_corner_cut=drw(1.63, "S64R", "two upper corners", 0.3),
        tongue_w=drw(5.6, "S64R", "orange tongue", 0.3),
        tongue_h=drw(3.18, "S64R", "orange tongue", 0.3),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REARPH+BUSB",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(xy=rrect(-6.1, -5.575, 6.1, 5.575, 0.3, 2), h=0.03, colour="#0a0a0b"),
            dict(
                xy=rrect(-5.75, -5.4, 5.75, 4.3, 0.4, 2),
                holes=[[[-4.6, 3.4], [4.6, 3.4], [4.6, -3.3], [2.9, -5.0], [-2.9, -5.0], [-4.6, -3.3]]],
                h=0.12,
                colour="#c9c6be",
                metal=True,
            ),
            dict(box=[9.2, 8.4, 0.05], at=[0, -0.8, 0], colour="#7a2f0c"),
            dict(box=[5.6, 3.18, 0.1], at=[0, -0.8, 0], colour="#ee8a26"),
        ],
    ),
    material="nickel-plated steel shell, orange plastic inside",
    colour="#c9c6be",
    finish="bright shell, satin orange insert",
    refs=[
        ("BUSB", "both sockets close up"),
        ("REARPH", "straight from behind"),
        ("DTBACK", "production unit"),
        (title("17448-R"), "the socket on its own"),
    ],
    build=["Bright shell with the usual type B mouth, two upper corners cut.", "Orange floor and tongue."],
    standard="USB type B",
)
wput("usb_b", "usb.b", 244.9, 19.6, "usb", "USB B", "USB B")
wput("usb_b", "usb.a", 217.27, 19.56, "usb", "USB A", "USB A")
P.part(
    "usb_led",
    "USB light, 3 mm",
    "led",
    dict(dia=rear(3.0, "clear dome", 0.3), protrude=est(0.8, "dome of a usual 3 mm light", 0.6)),
    look=dict(type="lamp"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="REARPH",
        tol=0.4,
        base="face of the rear wall",
        rz=[[0, 0], [1.5, 0], [1.4, 0.4], [1.0, 0.68], [0.5, 0.78], [0, 0.8]],
    ),
    light=dict(colour="#3f6bff"),
    material="clear epoxy",
    colour="#c9ced6",
    finish="clear dome, looks light grey when it is off",
    refs=[("REARPH", "one beside each USB socket"), ("BUSB", "both at an angle"), ("DTBACK", "production unit")],
    build=["Clear dome."],
    unknown=["colour of the light: never seen lit"],
)
wput("usb_led", "usb.b_light", 234.9, 15.8, "usb", "USB B light", light="#3f6bff")
wput("usb_led", "usb.a_light", 207.0, 15.9, "usb", "USB A light", light="#3f6bff")
P.part(
    "power_inlet",
    "Power inlet with rocker switch, lying on its side",
    "socket",
    dict(w=rear(40.0, "black frame"), hgt=rear(32.6, "black frame"), protrude=drw(2.3, "S64T", "front of the frame", 0.5)),
    maker_part="19071",
    dims=dict(
        frame_r=drw(1.52, "S64R", "corners", 0.4),
        well_w=rear(15.15, "switch well"),
        well_h=rear(29.6, "switch well"),
        rocker_w=rear(11.2, "rocker"),
        rocker_h=rear(23.75, "rocker"),
        inlet_w=rear(17.3, "mouth for the plug"),
        inlet_h=rear(25.0, "mouth for the plug"),
        cut_corner=drw(5.1, "S64R", "two corners on the switch side", 0.4),
    ),
    look=dict(type="socket", style="iec_c14 with rocker"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REARPH+BUSB",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-20, -16.3, 20, 16.3, 1.5),
                holes=[
                    rrect(-18.17, -14.8, -3.02, 14.8, 0.6),
                    [
                        [-0.35, -7.4],
                        [4.75, -12.5],
                        [16.4, -12.5],
                        [16.95, -11.9],
                        [16.95, 11.9],
                        [16.4, 12.5],
                        [4.75, 12.5],
                        [-0.35, 7.4],
                    ],
                ],
                h=2.3,
                colour="#161618",
            ),
            dict(box=[15.15, 29.6, 0.3], at=[-10.6, 0, 0], colour="#060606"),
            dict(box=[17.3, 25.0, 0.3], at=[8.3, 0, 0], colour="#050505"),
            dict(
                side=[[-11.9, 0.3], [11.9, 0.3], [11.9, 0.6], [0, 1.4], [-11.9, 2.4]],
                w=11.2,
                at=[-10.8, 0.9, 0],
                colour="#1b1b1d",
            ),
            dict(box=[1.0, 3.6, 0.3], at=[-10.8, -6.2, 1.75], colour="#5a5a5e"),
            dict(
                xy=rrect(-1.65, -1.15, 1.65, 1.15, 1.1, 4),
                holes=[rrect(-1.15, -0.65, 1.15, 0.65, 0.6, 4)],
                h=0.2,
                at=[-10.8, 8.2, 0.85],
                colour="#5a5a5e",
            ),
        ]
        + [
            dict(box=[4.0, 2.0, 1.7], at=[R2(276.2 - a), R2(25.9 - b), 0.3], colour="#d0cec6", metal=True)
            for a, b in ((266.5, 32.5), (270.8, 25.1), (266.7, 18.7))
        ],
    ),
    material="black plastic, plated pins",
    colour="#161618",
    finish="satin black; I and O are raised letters on the rocker",
    detail=[
        "Lies on its side: the switch on the left as one looks at the rear, the mouth on the right.",
        "Rocker with I at the upper and O at the lower end.",
        "The two cut corners of the mouth are on the switch side; the earth pin stands nearer to the switch.",
    ],
    refs=[
        ("BUSB", "close up at an angle"),
        ("REARPH", "straight from behind"),
        ("DTBACK", "production unit"),
        (title("19071"), "the inlet on its own"),
    ],
    build=["Frame with two openings.", "Tilted rocker in the left one, three flat pins in the right one."],
    standard="IEC 60320 C14 inlet",
)
wput("power_inlet", "power.inlet", 276.2, 25.9, "power", "Power inlet and switch")

# ---- 11. front wall ------------------------------------------------------------------------------------------------------------
fput = lambda part, id, x, z, sec, nm, lab, sub=None, seat=0.0, **kw: P.put(
    part,
    id,
    (f7(x, "above the desk: checked on the front photo", 0.4), f7(z, "above the desk: checked on the front photo", 0.4)),
    sec,
    nm,
    face="front",
    face_y=R2(FRONT + seat),
    label=lab,
    **({"sublabel": sub} if sub else {}),
    **kw,
)
C9 = dict(r_mm=9.4, dots=9, dot_mm=0.85)
fput(
    "knob_mic_level",
    "fx.mix_level",
    96.39,
    26.09,
    "flexfx",
    "FlexFX mix level",
    "FLEXFX MIX LEVEL",
    seat=2.0,
    scale=dict(ends=["MIN", "MAX"], **C9),
    manual_ref="p.17",
)
fput(
    "knob_mic",
    "fader.contour_pgm",
    132.46,
    26.09,
    "contour",
    "Contour of the four channel faders",
    "PGM FADERS",
    seat=2.0,
    scale=dict(ends=["SLOW", "FAST"], **C9),
    manual_ref="p.12",
)
fput(
    "knob_mic",
    "fader.contour_x",
    165.68,
    26.09,
    "contour",
    "Contour of the crossfader",
    "CROSSFADER",
    seat=2.0,
    scale=dict(ends=["SLOW", "FAST"], **C9),
    manual_ref="p.12",
)
P.part(
    "phones_quarter",
    "Headphones socket 1/4 in, metal nose",
    "socket",
    dict(
        dia=photo(9.5, "S64A+DTFRONT", "nose; the drawing has 9.7", 0.3),
        protrude=photo(4.0, "S64A+BFRONT", "front of the nose", 0.8),
    ),
    maker_part="19705",
    dims=dict(hole_dia=drw(6.5, "FRONT_D+DTFRONT", "bore", 0.3), depth_inside=est(30, "usual for a 1/4 in jack", 4)),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="S64A+BFRONT",
        tol=0.4,
        base="face of the front wall",
        solids=[
            dict(
                rz=[[3.2, 0], [4.75, 0], [4.75, 3.5], [4.35, 4.0], [3.6, 4.0], [3.2, 3.6], [3.2, 0]], colour="#c9c7c0", metal=True
            ),
            dict(cyl=[6.4, 0.4], at=[0, 0, 1.0], colour="#030303"),
        ],
    ),
    material="nickel-plated brass",
    colour="#c9c7c0",
    finish="polished nickel",
    refs=[
        ("BFRONT", "at an angle, close up"),
        ("DTFRONT", "straight from the front"),
        ("FRONT_D", "place"),
        (title("19705"), "the jack in the parts list"),
    ],
    build=["Turn the nose, black inside."],
)
P.part(
    "phones_nut",
    "Hex nut of the 1/4 in headphones socket",
    "other",
    dict(
        w=photo(14.66, "S64A+DTFRONT", "across the corners", 0.4),
        hgt=pub(12.7, title("681"), "3/8 in nut: 12.7 across the flats on the sister unit", 0.4),
        protrude=photo(2.3, "S64A", "thickness", 0.5),
    ),
    maker_part="681",
    dims=dict(hole_dia=photo(9.6, "S64A", "thread, 3/8 in", 0.3)),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="S64A+DTFRONT",
        tol=0.4,
        base="face of the front wall",
        solids=[dict(xy=HEX(12.7), holes=[circle(0, 0, 9.55, 30)], h=2.3, colour="#cfcdc6", metal=True)],
    ),
    material="nickel-plated steel",
    colour="#cfcdc6",
    finish="bright nickel, bevelled face",
    refs=[("BFRONT", "nut at an angle"), ("DTFRONT", "straight from the front"), (title("681"), "nut in the parts list")],
    build=["Hexagon with a round hole."],
)
fput("phones_quarter", "phones.jack_quarter", 215.4, 28.53, "headphones", "Headphones 1/4 in", "HEADPHONES", manual_ref="p.13")
P.place(
    "phones_nut",
    "phones.jack_quarter_nut",
    photo(215.4, "FRONT_D+DTFRONT", "215.0 drawn, 215.9 on the photo", 0.5),
    FRONT,
    f7(28.53),
    face="front",
    rot=8,
)
P.part(
    "phones_mini",
    "Headphones socket 3.5 mm, metal nose",
    "socket",
    dict(
        dia=drw(6.0, "FRONT_D+S64A", "nose", 0.3),
        protrude=photo(3.5, "BKNOBF+BFRONT", "front of the nose; 1.0 on the Sixty-Four", 1.5),
    ),
    maker_part="16924",
    dims=dict(hole_dia=drw(3.6, "FRONT_D", "bore", 0.3), wall_hole_dia=drw(6.7, "FRONT_D", "hole in the wall", 0.3)),
    look=dict(type="socket", style="jack_3.5"),
    profile=dict(
        kind="solids",
        c="photo",
        src="BKNOBF+FRONT_D",
        tol=0.6,
        base="face of the front wall",
        solids=[
            dict(cyl=[6.7, 0.04], colour="#050506"),
            dict(
                rz=[[1.8, 0], [3.0, 0], [3.0, 3.2], [2.75, 3.5], [2.1, 3.5], [1.8, 3.2], [1.8, 0]], colour="#c4c2bb", metal=True
            ),
            dict(cyl=[3.6, 0.3], at=[0, 0, 0.8], colour="#030303"),
        ],
    ),
    material="nickel-plated brass",
    colour="#c4c2bb",
    finish="bright nickel",
    refs=[
        ("BKNOBF", "at an angle, close up"),
        ("BFRONT", "from the other side"),
        ("FRONT_D", "place and circles"),
        (title("16924"), "the jack in the parts list"),
    ],
    build=["Turn the nose, black inside, thin dark gap to the wall."],
)
fput("phones_mini", "phones.jack_mini", 199.51, 22.61, "headphones", "Headphones 3.5 mm", "HEADPHONES", manual_ref="p.13")

# ---- 12. printing on the top -------------------------------------------------------------------------------------------------
WHITE, GREY, GREEN, ORANGE = (
    "#ececec",
    "#8d969c",
    "#2fae8e",
    "#dd8a35",
)  # as they look in daylight on the reviewer's photos; the drawing has #ffffff, #999999, #40b649, #f8991c
INK = {"#ffffff": WHITE, "#999999": GREY, "#40b649": GREEN, "#f8991c": ORANGE}
FONT = "bold condensed sans (drawn in Trade Gothic Bold Condensed 20)"
for q in words("words-top-final"):
    tall = min(q["y1"] - q["y0"], 0.74 * q["em_mm"])
    model = q["text"] == "SIXTY-EIGHT"
    P.print(
        "printed_text",
        [q["x0"], q["y0"], q["x1"], q["y1"]],
        "TOP",
        text=q["text"],
        size_mm=R2(tall),
        text_size=R2(q["em_mm"]),
        color=INK[q["color"]],
        font=FONT,
        **(dict(what="model name beside the maker logo; leave it out or use a neutral name") if model else {}),
    )
feat = json.load(open(f"{P.raw}/work/top-frame.json"))["features"]
FREE = (
    {"F406", "F130", "F131", "F416", "F417", "F418", "F419"}
    | {f"F{i}" for i in range(520, 565)}
    | {f"F{i}" for i in range(638, 646)}
)  # logo bars, switch ribs, drawn caps
TICKS = {f"F{i}" for i in range(120, 177)}  # drawn by the scales of the five faders
for q in feat:
    if q["kind"] == "line" and q["stroke"] in INK and q["id"] not in FREE | TICKS:
        P.print(
            "printed_line",
            [q["x0"], q["y0"], q["x1"], q["y1"]],
            "TOP",
            points=[[q["x0"], q["y0"]], [q["x1"], q["y1"]]],
            line_mm=q["line"],
            color=INK[q["stroke"]],
            **(dict(what="12 o'clock mark of a knob") if abs(q["h"] - 2.54) < 0.02 and q["w"] < 0.1 else {}),
        )
    elif q["id"] in ("F355", "F356", "F360", "F361", "F365", "F370", "F374", "F379"):
        P.print(
            "printed_path",
            [q["x0"], q["y0"], q["x1"], q["y1"]],
            "TOP",
            points=[[R2(a), R2(b)] for a, b in (p[:2] for p in T[q["id"]].pts)],
            line_mm=q["line"],
            color=INK[q["stroke"]],
            what="bracket that ties the keys of one mode together: orange for manual, green for auto and cue points",
        )
dots = [[R2(q["x"]), R2(q["y"])] for q in feat if q["kind"] == "circle" and abs(q["w"] - 0.8) < 0.06 and abs(q["h"] - 0.8) < 0.06]
P.print(
    "printed_dots",
    [min(p[0] for p in dots), min(p[1] for p in dots), max(p[0] for p in dots), max(p[1] for p in dots)],
    "TOP",
    points=dots,
    dot_mm=0.8,
    color=GREY,
    what="scale dots round all knobs",
)
for i in ("F351", "F380", "F387", "F388", "F390", "F392", "F393"):
    q = T[i]
    P.print(
        "printed_icon",
        q.rect,
        "TOP",
        icon="usb trident",
        outline=[[R2(a), R2(b)] for a, b in simplify([[p[0], p[1]] for p in q.pts], 0.03)],
        color={"F351": ORANGE, "F380": GREEN}.get(i, WHITE),
    )
for what, pts in (
    ("arrow to the left", [[49.68, 237.17], [49.68, 239.87], [47.14, 238.52]]),
    ("arrow to the right", [[84.43, 237.15], [84.43, 239.85], [86.90, 238.50]]),
):
    P.print(
        "printed_icon",
        [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
        "TOPPH",
        icon=what,
        outline=pts,
        color=WHITE,
    )
for x in (258.67, 259.71):
    P.print(
        "printed_line",
        [x, 344.74, x, 348.84],
        "TOP",
        points=[[x, 344.74], [x, 348.84]],
        line_mm=0.352,
        color=WHITE,
        what="double bar before the model name",
    )
P.brand([235.9, 343.2, 256.4, 350.9], "TOP", "maker logo zone, front right")
P.brand([9.6, 342.2, 86.6, 351.4], "TOP", "partner logo zone, front left")
for t, x0, x1, y0, y1 in (("REVERB", 60.8, 73.9, 163.3, 165.2), ("15%", 65.3, 71.7, 166.2, 168.2)):
    P.print(
        "printed_text",
        [x0, y0, x1, y1],
        "TOPPH",
        text=t,
        size_mm=R2(y1 - y0),
        text_size=R2((y1 - y0) / 0.716),
        color="#c4e6f4",
        on="fx.display",
        level=0.0,
        what="letters of the lit display, dot matrix; an example",
    )

# ---- 13. printing on the rear and the front ------------------------------------------------------------------------------------
wall = lambda t, r, src="REAR_D", face="rear", c=WHITE, **kw: P.print(
    "printed_text",
    [R2(v) for v in r],
    src,
    face=face,
    text=t,
    size_mm=R2(r[3] - r[1]),
    text_size=R2((r[3] - r[1]) / 0.729),
    color=c,
    font=FONT,
    **kw,
)
for q in words("words-rear"):
    if q["text"].startswith("100-240V"):
        wall("100-240V", [259.8, 43.54, 269.6, 45.62], "REAR_D+REARPH")
        wall("50/60 Hz 15 WATTS", [272.6, 43.54, 291.44, 45.62], "REAR_D+REARPH")
    else:
        wall(
            q["text"],
            [q["x0"], q["y0"], q["x1"], q["y1"]],
            **(dict(what="model name; leave it out or use a neutral name") if q["text"] == "SIXTY-EIGHT" else {}),
        )
wall("MADE IN U.S.A. RANE CORP.", [211.6, 79.8, 238.6, 82.1], "REARPH", what="maker line; leave it out or use a neutral text")
wall("THIS DEVICE COMPLIES WITH PART 15 OF THE FCC RULES", [203.3, 9.8, 254.0, 12.0], "REARPH")
wall("U.S. PATENT 6,813,361", [67.1, 9.8, 87.3, 12.1], "REARPH")
q = R["F31"]
P.print(
    "printed_path",
    [q.x0, q.y0, q.x1, q.y1],
    "REAR_D",
    face="rear",
    points=[[R2(a), R2(b)] for a, b in simplify([[p[0], p[1]] for p in q.pts], 0.03)],
    line_mm=0.3,
    color=WHITE,
    what="sine sign of the mains line",
)
for i in range(32, 48):
    q = R[f"F{i}"]
    pts = [[R2(p[0]), R2(p[1])] for p in q.pts] if q.pts else [[R2(q.x0), R2(q.y0)], [R2(q.x1), R2(q.y1)]]
    P.print(
        "printed_line" if len(pts) == 2 else "printed_path",
        [q.x0, q.y0, q.x1, q.y1],
        "REAR_D",
        face="rear",
        points=pts,
        line_mm=0.35,
        color=WHITE,
    )
P.brand([271.2, 74.4, 294.1, 83.0], "REAR_D", "maker logo zone", face="rear")
P.brand([204.0, 33.2, 254.0, 44.1], "REAR_D", "approval marks (crossed bin, C-tick, CE, CSA): leave blank", face="rear")
for q in words("words-front"):
    if q["text"] not in ("A", "B"):
        wall(
            q["text"], [q["x0"], q["y0"], q["x1"], q["y1"]], "FRONT_D", "front", GREY if q["text"] in ("SLOW", "FAST") else WHITE
        )
for t, x0, x1, z0, z1, c in (
    ("FLEXFX MIX LEVEL", 85.0, 107.6, 37.77, 40.34, WHITE),
    ("HEADPHONES", 199.0, 215.6, 37.77, 40.34, WHITE),
    ("MIN", 88.3, 92.4, 17.13, 19.34, GREY),
    ("MAX", 100.4, 104.7, 17.13, 19.34, GREY),
):
    wall(t, [x0, z0, x1, z1], "BFRONT+DTFRONT", "front", c)
fd = [[R2(x + 9.4 * sin(a)), R2(26.09 + 9.4 * cos(a))] for x in (96.39, 132.46, 165.68) for a in range(-120, 121, 30)]
P.print(
    "printed_dots",
    [min(p[0] for p in fd), min(p[1] for p in fd), max(p[0] for p in fd), max(p[1] for p in fd)],
    "FRONT_D",
    face="front",
    points=fd,
    dot_mm=0.85,
    color=GREY,
    what="nine scale dots round each front knob",
)
P.brand([235.6, 37.5, 256.4, 45.2], "FRONT_D", "maker logo zone", face="front")

# ---- 14. checks --------------------------------------------------------------------------------------------------------------
P.check("width on the top drawing against the printed 11.8 in (its depth sets the scale)", T["F0"].w, 299.72, "TOP+DIM", 0.5)
P.check("depth on the top drawing against the printed 14.2 in", T["F0"].h, 360.68, "TOP+DIM", 0.5)
P.check("depth with the lid over the rear wall against the published 14.3 in", D, 363.22, "TOPPH+SPEC", 0.5)
P.check("case and lid against the printed 3.25 in (rounded to a quarter inch)", BOX + LID, 82.55, "SIDE", 2.0)
P.check(
    "case, lid and knob pointers without the feet against the published 4 in",
    float(BOX) + float(LID) + 18.15,
    101.6,
    "SIDE+SPEC",
    2.5,
)
P.check(
    "rear wall width on the rear drawing against 11.8 in",
    R["F0"].w if "F0" in R.F and abs(float(R["F0"].w) - 299.72) < 3 else 299.72,
    299.72,
    "REAR_D",
    0.3,
)
P.check("fader panel: exploded CAD view against the top drawing", 130.28, T["F2"].w, "CAD+TOP", 0.5)
P.check(
    "knob axis under the upper edge of the lid: DJ TechTools photo against the front drawing",
    61.58,
    87.63 - 26.09,
    "DTFRONT+FRONT_D",
    1.0,
)

# ---- 15. each piece on its own: the spare part shop ----------------------------------------------------------------------------
shop("knob_encoder", "13448")
shop("knob_mic", "13449")
shop("jack_nut", "3088")
shop("jack_quarter", "7473")
shop(["rca_white", "rca_red"], "12058")
shop("ground_post", "19208")
shop("power_inlet", "19071")
shop("usb_b", "17448-R")
shop("foot", "17540")
shop("flat_screw", "4734")


def hint(piece, no, shows):
    P.spare(piece, no, SHOP[no]["picture"], SHOP[no]["page"], shows, of="Sixty series (sold for this unit too)")


hint("channel_cap", "20930", "a later replacement cap without ridges")
hint("crossfader_cap", "20066", "a later replacement cap, not the first one")
hint("channel_cap", "21278", "board with two slide pots, the lever the cap sits on")
hint("crossfader_cap", "20641-A", "magnetic fader with rods, end blocks and gold-coloured carrier")
hint("crossfader_cap", "17380", "end block of the magnetic fader")
hint("crossfader_cap", "17375", "screw that holds the magnetic fader")
hint("knob_encoder", "18569", "the push encoder under it")
hint(["knob_black", "knob_light"], "18572-R", "the pot under it: threaded neck, split 6 mm D shaft")
hint(["knob_mic", "knob_mic_level"], "18573-R", "the small pot under it")
hint(["key_wide", "key_square"], "18025", "the tact switch under it")

P.gaps = [
    "The underside: no picture from below was found (maker, reviews, 8 shops and used listings, exploded views, search in 17 shops and archives). Feet, screws, vents and labels of the bottom are not known; the four feet follow the family (17540, 1.5 in from the sides). Label sizes from the part names are in specs.",
    "The inside of a whole unit was not found; the exploded view of the manual (p.33) shows the fader unit, the shop shows the single boards, pots and switches.",
    "Left and right end: read from the side drawing and from angled photos; no picture straight on an end was found. The two rectangular holes in the right end are known to 1 mm.",
    "How far the rear sockets stand out is known to 0.5 to 1 mm (from their shift on the maker photo and from the drawing of the sister mixer).",
    "The two kinds of fader caps are measured on photos only; their RANE numbers were not found (the shop has only later replacements).",
    "The first LED of each meter (OL) was never seen lit; red follows from the legend and from the sister mixers.",
    "Which of the screws of the parts list (4734, 12938, 18991, 19072) sits where is not known.",
    "Holes under the knobs are not seen; the lid is drawn closed there.",
    "Text and logos of the partner brand and of the maker are blank zones.",
]
P.brief = dict(
    summary="Four-channel club mixer: one flat black sheet steel lid, 299.7 x 362.3 mm, on a folded black steel tray, with a second panel for five faders let into its front half level with it. 32 knobs of 14 mm, 5 plain encoders, 8 small microphone knobs on nickel nuts, 51 milky keys that stand 3 mm proud and glow in the colour of their mode, 64 round level lights, one blue display.",
    start_from="RANE SIXTY-FOUR and SIXTY-TWO packets of the same batch: same rear sockets (12058, 7473, 3088, 19208, 19071, 17448-R), feet and case construction. The knobs, keys and fader caps of this unit are its own.",
    new_shapes=[
        "Knob 18762: light grey core that shows as a ring at the foot, a disc on top and a raised pointer; soft black grip with eleven sharp-edged channels.",
        "Knob 18761: the same body all black with a white pointer.",
        "Small round knobs on bright knurled nuts, with a white mark on top and a short rib with a white line low on the side.",
        "Milky keys: whole cap translucent, flat arch across the top, 3 mm over the lid.",
        "Channel fader cap: soft saddle with a half cone and a white line on both narrow ends.",
        "Crossfader cap: sharp trapezoid with a white stripe over the top and both ends.",
        "Fader panel let into a cut-out that is open to the front, dark gap of 0.8 mm; its bracket folds down over the front wall.",
    ],
    build_order=[
        "Tray with both ends, front wall and rear wall.",
        "Fader bracket with its flange on the front wall.",
        "Lid with cut-out, fader panel in it.",
        "Rear and front sockets, nuts, screws.",
        "Pivot bases, keys, light pipes, display.",
        "Nuts, knobs, faders and caps.",
        "Printing, then feet.",
    ],
)
P.play = [
    "PGM SOURCE picks one of six inputs per channel: PH/CD, USB and AUX, two each (1 and 2 for channel 1 and 2, 3 and 4 for channel 3 and 4).",
    "LEVEL, HIGH, MID, LOW and FILTER per channel; FILTER is flat in the middle, low-pass to the left, high-pass to the right.",
    "CROSSFADER switch per channel: A, POST (past the crossfader) or B.",
    "FLEXFX keys send a channel or a microphone to the effect bus; six effect keys pick one inside effect; EXT. INSERT and USB 5 INSERT add outside effects; FLEXFX ON brings the bus to the main mix; FLEXFX MIX LEVEL on the front sets how loud.",
    "TIME, BEAT, TAP set the effect time, LEVEL / DEPTH its strength; the display shows BPM, beat, time and a bar.",
    "CUE keys choose what the headphones hear; PAN fades from cue to main, SPLIT CUE puts cue on one side and main on the other.",
    "Both side strips control the software: LAYER / SHIFT, BACK, SCROLL (press to load), loops (MANUAL or AUTO), five cue points, DELETE; CONTROL POINT chooses the computer on USB A (green) or USB B (orange).",
    "CONTOUR CONTROLS on the front set the curve of the channel faders and of the crossfader.",
    "The crossfader is magnetic and has no contact; the four channel faders are slide pots.",
]
for k, f in (("TOPPH", "flat"),):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.flat_file(k, f"work/{f}.json")
for k, f in (
    ("TOPPH", "top"),
    ("REARPH", "rear"),
    ("BUSB", "busb"),
    ("BPROD", "bprod"),
    ("BFRONT", "bfront"),
    ("SHERO", "hero"),
    ("PRESS", "press"),
    ("BKNOBF", "knobf"),
):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
