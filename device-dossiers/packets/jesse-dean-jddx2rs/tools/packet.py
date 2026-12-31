"""Jesse Dean Designs JDDX2RS-A (built-in fader for the Numark PT01 Scratch) with the JDDX2R portable fader box beside it.
Run:  /home/user/envs/measure/bin/python tools/packet.py        (from the packet folder; needs the private raw folder, see fetch.py)

Frame of the fader while measuring: origin = middle of the round plate and of the bar under it, x right, y toward the player,
d = depth below the plate's top face. In the packet: X = X0 + x, Y = Y0 + y, Z = H - d (stand on the lowest piece, the connector).
Scale: outer diameter of the bare face plate = 44.45 mm (1.75 inch); it agrees with the trimmer (6.60), the connector pitch (2.00),
the pin grid of the trimmers (5.08) and the SO-8 chip on the same pictures. The box takes its scale from its shell, a Hammond 1551K
(80 x 40 x 20): its outline lies on the maker's picture to 0.06 mm."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from shapes2d import bracket, circle, pill, silk

ID = "jesse-dean-jddx2rs"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. SOURCES --------------------------------------------------------------------------------------------------------------------
S = P.source
S(
    "HERO",
    "rockandsoul_jddx2rsa_contactless_fader-5-1_1200x1200.jpg",
    title="JDDX2RS-A red, from the front and above, cap at the left stop (1200 px)",
    tag="photo",
    tol=0.15,
)
S(
    "RED",
    "jessedeancustoms_JDDX2RSA_CONTACTLESS_FADER-1.jpg",
    title="JDDX2RS-A red, from above and a little behind, cap at the right stop (1751 px)",
    tag="photo",
    tol=0.1,
)
S(
    "WHT",
    "jessedeancustoms_JDDX2RSA_CONTACTLESS_FADER-2.jpg",
    title="JDDX2RS-A white, from above, cap at the right stop (1698 px)",
    tag="photo",
    tol=0.1,
)
S(
    "BLK",
    "jessedeancustoms_JDDX2RSA_CONTACTLESS_FADER-6.jpg",
    title="JDDX2RS-A black with red cap, from above (1719 px)",
    tag="photo",
    tol=0.1,
)
S("WHT_F", "jessedeancustoms_JDDX2RSA_BWR-3-1.jpg", title="JDDX2RS-A white, from the front and above", tag="photo", tol=0.2)
S("BLK_F", "jessedeancustoms_JDDX2RSA_BWR-4.jpg", title="JDDX2RS-A black, from the front and above", tag="photo", tol=0.2)
S("BLUE", "jessedeancustoms_JDD_LIMITED_X2RSA-2-1.jpg", title="JDDX2RS-A limited: blue plate, silver cap", tag="photo", tol=0.2)
S(
    "PURPLE",
    "jessedeancustoms_JDD_LIMITED_X2RSA-1-1.jpg",
    title="JDDX2RS-A limited: purple plate, silver cap",
    tag="photo",
    tol=0.2,
)
S(
    "ABOVE",
    "ecommercedns_jddx2rs-a-above.png",
    title="JDDX2RS-A without plate and cap, straight from above",
    tag="photo",
    tol=0.15,
)
S(
    "OPEN",
    "ecommercedns_jddx2rs-a-open.png",
    title="JDDX2RS-A without plate from the front, and its board from below",
    tag="photo",
    tol=0.15,
)
S("COLOURS", "ecommercedns_jddx2rs-a-colours.png", title="JDDX2RS-A red, black and white side by side", tag="photo", tol=0.3)
S("PL_R", "jessedeancustoms_JDDX2RSA-FP-R.jpg", title="Bare face plate, red, straight from above", tag="photo", tol=0.05)
S("PL_BK", "jessedeancustoms_JDDX2RSA-FP-BK.jpg", title="Bare face plate, black, straight from above", tag="photo", tol=0.05)
S("PL_W", "jessedeancustoms_JDDX2RSA-FP-W.jpg", title="Bare face plate, white, straight from above", tag="photo", tol=0.05)
S("PL_B", "jessedeancustoms_JDDX2RSA-FP-B.jpg", title="Bare face plate, blue, straight from above", tag="photo", tol=0.05)
S("PL_P", "jessedeancustoms_JDDX2RSA-FP-P.jpg", title="Bare face plate, purple, straight from above", tag="photo", tol=0.05)
S("PL_CF", "jessedeancustoms_JDDCFRSA_PLATE-1.jpg", title="Carbon face plate for the JDDX2RS-A", tag="photo", tol=0.1)
S("CALIB", "manual/JDDX2RS-A_calibration.pdf", page=1, title="Maker's guide: setting the cut-in trimmers of the JDDX2RS-A")
S(
    "TEST",
    "manual/JDDX2RS_Testing.pdf",
    page=3,
    title="Maker's installation and test guide of the JDDX2RS, page 3: the fader from all sides",
    tag="photo",
    tol=0.2,
)
S(
    "TEST2",
    "manual/JDDX2RS_Testing.pdf",
    page=2,
    title="Maker's installation and test guide, page 2: opening in the PT01 Scratch and its plug",
)
S(
    "PINOUT",
    "manual/NUMARK_PT01_DVS_SEND_RETURN_DIAGRAM.pdf",
    page=1,
    title="Maker's wiring diagram: 4-pin JST PH 2.0 plug of the PT01 Scratch",
)
S(
    "PT01",
    "manual/PT01_Scratch_-_User_Guide_-_v1.2.pdf",
    page=4,
    title="Numark PT01 Scratch user guide, top view drawing",
    tag="drw",
    tol=0.5,
)
S("JST", "manual/ePH.pdf", page=2, title="JST data sheet, PH connector 2.0 mm: header B4B-PH-K-S and plug PHR-4")
S("BOURNS", "manual/A700000013768648.pdf", page=2, title="Bourns data sheet 3362: trimmer 1/4 inch square")
S(
    "OG",
    "rockandsoul_d4fa5cbf-0bdd-4697-b7f2-5f27323e892a.jpg",
    title="JDDX2R portable fader, from the front and above (1532 px)",
    tag="photo",
    tol=0.15,
)
S(
    "OG_M",
    "jessedeancustoms_jddx2r-og.jpg",
    title="JDDX2R portable fader, the maker's product picture (1500 px)",
    tag="photo",
    tol=0.2,
)
S(
    "HOOK",
    "jessedeancustoms_JDDX2RHOOKUPGUIDE_f2ca3ed1-7d1c-4f4c-adbf-67ac4da82ef7.jpg",
    title="Maker's hook-up guide of the JDDX2R: INPUT, AUX, OUTPUT",
)
S(
    "SHELL",
    "manual/1551KBK.pdf",
    page=1,
    title="Hammond data sheet 1551K: enclosure 80 x 40 x 20 mm, dimension drawing",
    tag="drw",
    tol=0.1,
)
S(
    "FF_SIDE",
    "ecommercedns_fidget-fader-side.png",
    title="Fidget Fader: the same shell without sockets, long side straight on",
    tag="photo",
    tol=0.2,
)
S(
    "FF_MAIN",
    "ecommercedns_fidget-fader-main.png",
    title="Fidget Fader: the same shell without sockets, front and top",
    tag="photo",
    tol=0.3,
)
S("FF_END", "ecommercedns_fidget-fader-angle.png", title="Fidget Fader: short end and top", tag="photo", tol=0.3)
S("CAP_1", "jessedeancustoms_chroma_cap__blk_1.jpg", title="Spare fader cap from above (newer cap shape)")
S("CAP_2", "jessedeancustoms_chroma_cap__blk_2.jpg", title="Spare fader cap, narrow end (newer cap shape)")

ph = lambda v, src, how, tol=0.1: photo(v, src, how, tol)

# ---- 2. BODY ------------------------------------------------------------------------------------------------------------------------
W = ph(58.10, "RED+HERO", "board end to end: four photos solved together", 0.1)
D = ph(
    44.45,
    "PL_R+PL_BK",
    "outer diameter of the round plate; the scale of this file: 1.75 inch, agrees with trimmer, connector pitch and chip on the same pictures",
    0.15,
)
DB = ph(1.48, "HERO+RED", "top of the plate down to the bar", 0.03)  # d = 1.48: top of the bar
TB = ph(1.49, "HERO", "edge of the bar", 0.04)
DBT = ph(11.49, "HERO+RED", "top of the plate down to the board", 0.13)
TBO = ph(1.50, "HERO+RED", "edge of the board, 1.37 to 1.55 on four photos", 0.1)
HC = pub(6.0, "JST", "height of the header B4B-PH-K-S", 0.1)
H = round(float(DBT) + float(TBO) + float(HC), 2)  # plate top above the lower end of the connector
X0, Y0 = float(W) / 2, float(D) / 2
X, Y, Z = (lambda x: round(X0 + x, 3)), (lambda y: round(Y0 + y, 3)), (lambda d: round(H - float(d), 3))
UND = float(DBT) + float(TBO)  # d of the board's underside

P.identity = dict(
    brand="Jesse Dean Designs",
    model="JDDX2RS-A",
    maker="Jesse Dean Designs, Southern California",
    category="fader (controller accessory)",  # the studio wants one of its own words; in our list: fader
    year_released=tp(2018, "OPEN", "SOCAL 2018 on the board; the first JDDX2RS came in February 2017"),
    status="sold by the maker and by shops; the first JDDX2RS is out of production",
    colours=["red", "black", "white", "blue (limited)", "purple (limited)"],
)
P.body(
    W,
    D,
    ph(H, "HERO+JST", "plate 1.48, bar 1.49, blocks 8.52, board 1.50 on the photos + connector 6.0", 0.2),
    est(0, "has no feet: it is screwed into the turntable", 0),
    corner_r=ph(22.2, "PL_R", "seen from above: a round plate with two bar ends", 0.1),
    published=dict(fader_length_mm=pub(36, "OPEN", "36MM FADER on the board; the cap itself moves 20.7 mm")),
    feet=dict(count=0),
    engine=dict(
        body_color="#2c2f32",
        face_color="#dc1f1e",
        top_color="#dc1f1e",
        legend_color="#f4f6f8",
        top_roughness=0.35,
        top_metalness=0.0,
    ),
)
RED_M, RED_D = "#dc1f1e", "#a9191b"  # solder mask over copper, and where the copper stops
FR4, ALU, BLACK, STEEL, NICKEL = "#d8cfc3", "#9f9793", "#2c2f32", "#b9bcc0", "#a7a391"
BOARD, BOARD_E, WHITE, SOLDER, TIN = "#a8161b", "#b9686c", "#f1efe9", "#c9cbce", "#b4b6b8"

# ---- 3. PIECES OF THE JDDX2RS-A -------------------------------------------------------------------------------------------------------
b_out, b_in = bracket()
P.part(
    "bracket",
    "Metal ring with two arms (carries everything)",
    "chassis",
    dict(
        w=ph(58.05, "RED+ABOVE", "arm end to arm end, four photos", 0.08),
        d=ph(44.17, "ABOVE", "outer edge of the ring", 0.1),
        h=TB,
    ),
    dims=dict(
        bar_d=ph(15.31, "RED+HERO", "width of the arms", 0.03),
        ring_outer_dia=ph(44.16, "ABOVE", "circle through 100 edge points", 0.06),
        ring_inner_dia=ph(30.34, "ABOVE", "circle through the inner edge", 0.06),
        rear_dia=ph(34.78, "ABOVE", "ring between the tabs at the rear", 0.08),
        rear_tab_w=ph(5.95, "ABOVE", "straight tab at the rear", 0.05),
        corner_tab_w=ph(5.85, "ABOVE", "tab at 45 degrees, rear right", 0.08),
        notch_w=ph(3.17, "ABOVE", "round notch left of the rear tab", 0.06),
        plate_screw_pitch=ph(36.0, "PL_R", "two threaded holes, rear and front", 0.05),
        thread_hole_dia=ph(2.5, "ABOVE", "clear hole; M3 thread", 0.15),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="ABOVE",
        tol=0.08,
        base="underside of the ring",
        solids=[
            dict(
                xy=b_out,
                holes=[b_in, circle(1.25, 0, -18.12), circle(1.25, 0, 18.12), circle(1.65, -25.53, 0), circle(1.65, 25.53, 0)],
                h=1.49,
                round=0.16,
            ),
            dict(rz=[[0, 1.14], [1.25, 1.14], [1.6, 1.50], [1.6, 1.8], [0, 1.8]], at=[0, -18.12, 0], cut=True),
            dict(rz=[[0, 1.14], [1.25, 1.14], [1.6, 1.50], [1.6, 1.8], [0, 1.8]], at=[0, 18.12, 0], cut=True),
            dict(rz=[[0, -0.2], [1.65, -0.2], [1.65, 0.1], [2.85, 1.5], [2.85, 1.8], [0, 1.8]], at=[-25.53, 0, 0], cut=True),
            dict(rz=[[0, -0.2], [1.65, -0.2], [1.65, 0.1], [2.85, 1.5], [2.85, 1.8], [0, 1.8]], at=[25.53, 0, 0], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="aluminium",
    colour=ALU,
    finish="bare metal, tumbled: soft matt grey with fine specks, every edge slightly rounded",
    detail=[
        "One flat piece: a ring 44.16 / 30.34 mm with an arm 15.3 mm wide to each side.",
        "At the rear the ring is only 34.8 mm across; a straight tab with the rear thread and a second tab at 45 degrees to the right reach out to the full 44.2 mm. Left of the straight tab a round notch.",
        "The left rear quarter keeps the full diameter up to the notch.",
    ],
    mount="lies under the round plate; its two threads take the plate screws; the arms are screwed onto the two black end blocks",
    refs=[
        ("ABOVE", "whole outline straight from above"),
        ("OPEN", "from the front, and its rear edge from below"),
        ("RED", "the arms beside the plate"),
        ("TEST", "the same ring on the first JDDX2RS"),
    ],
    build=[
        "Pull up the outline 1.49 mm and cut the ring opening.",
        "Tap the two holes for the plate screws (M3), countersink the two holes in the arms.",
        "Round all edges by about 0.15 mm.",
    ],
    unknown=["exact alloy"],
)
SLOT = pill(-15.86, 15.74, 0.15, 3.01)
CUT_L, CUT_R = (-4.0, -11.66), (3.86, -11.66)
holes = lambda g: [
    pill(-15.86 - g, 15.74 + g, 0.15, 3.01 + 2 * g),
    circle(1.9 + g, *CUT_L),
    circle(1.9 + g, *CUT_R),
    circle(1.6 + g, 0, -18.0),
    circle(1.6 + g, 0, 18.0),
]
rim = lambda r: circle(r, 0, 0, 180)
SINK = [[0, -0.2], [1.6, -0.2], [1.6, 0.30], [2.985, 1.482], [2.985, 1.8], [0, 1.8]]
P.part(
    "face_plate",
    "Round face plate",
    "plate",
    dict(dia=D, h=DB),
    dims=dict(
        slot_len=ph(31.59, "PL_R+PL_BK", "round ends included", 0.05),
        slot_w=ph(3.01, "PL_R+PL_BK", "", 0.04),
        slot_y=ph(0.15, "PL_R+PL_BK", "middle of the slot from the middle of the plate, toward the player", 0.05),
        cut_in_hole_dia=ph(3.8, "PL_B+RED", "two holes over the trimmers", 0.05),
        cut_in_hole_pitch=ph(7.86, "PL_R+PL_BK", "", 0.05),
        cut_in_hole_y=ph(-11.66, "PL_R+PL_BK", "from the middle of the plate to the rear", 0.05),
        screw_pitch=ph(36.0, "PL_R+PL_BK", "", 0.05),
        screw_hole_dia=ph(3.2, "PL_R+PL_BK", "", 0.08),
        countersink_dia=ph(5.97, "RED+HERO", "", 0.05),
        copper_dia=ph(42.8, "RED+HERO", "the bright colour stops here; the last 0.8 mm is darker", 0.3),
        dark_ring=ph(0.85, "RED+HERO", "darker band round the slot and the CUT-IN holes", 0.15),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="PL_R+RED",
        tol=0.06,
        base="underside of the plate",
        solids=[
            dict(xy=rim(22.225), holes=holes(0), h=0.03, colour=RED_D),
            dict(xy=rim(22.225), holes=holes(0), h=1.40, at=[0, 0, 0.03], colour=FR4),
            dict(xy=rim(22.19), holes=holes(0.02), h=0.02, at=[0, 0, 1.43], colour=RED_D),
            dict(
                xy=rim(21.4),
                holes=holes(0.85)[:3] + [circle(2.99, 0, -18.0), circle(2.99, 0, 18.0)],
                h=0.03,
                at=[0, 0, 1.45],
                colour=RED_M,
            ),
            dict(rz=SINK, at=[0, -18.0, 0], cut=True),
            dict(rz=SINK, at=[0, 18.0, 0], cut=True),
        ],
    ),
    look=dict(type="plate"),
    material="FR4 fiberglass (a printed circuit board) with coloured solder mask",
    colour=RED_M,
    finish="glossy solder mask with a very fine weave under it; the milled edges show the pale glass fibre with fine upright tool marks",
    detail=[
        "Colours: red, black, white; limited blue and purple. The shape is the same in all: slot, holes and screw pitch agree within 0.05 mm on the bare plates.",
        "Round the slot, round the two CUT-IN holes and along the rim the colour is darker: the copper under the lacquer stops there.",
        "The countersinks are bare: pale glass fibre round the black screw heads.",
        "White print (black on the white plate): CUT-IN under the two holes; the maker's signature in front of the slot stays blank.",
    ],
    printed=dict(colour="white; black on the white plate", what="CUT-IN; maker's signature (leave blank)"),
    mount="two black countersunk M3 screws into the metal ring",
    refs=[
        ("PL_R", "outline, slot and holes straight from above"),
        ("PL_BK", "black plate"),
        ("PL_W", "white plate"),
        ("PL_B", "blue plate"),
        ("PL_P", "purple plate"),
        ("HERO", "thickness, pale milled edge, darker bands"),
    ],
    build=[
        "Disc 44.45 x 1.48 mm in pale glass fibre, a thin coloured lacquer on both faces.",
        "Cut the slot, the two CUT-IN holes and the two countersunk screw holes.",
        "Lay the brighter colour (copper under the lacquer) 0.8 mm inside every edge.",
    ],
)


def screw(head, length, under=0.0, recess=3.0, thread=3.0, pitch=0.5):
    """countersunk M3 with cross recess: the height counts from the tip, the head ends at the top"""
    a, core, body = head / 2, thread / 2 - 0.31, thread / 2
    z, L = 0.35, [[0, 0], [core - 0.1, 0], [core, 0.1]]
    while z < length - 2.0:
        L += [
            [core, round(z, 3)],
            [body, round(z + pitch * 0.42, 3)],
            [body, round(z + pitch * 0.55, 3)],
            [core, round(z + pitch * 0.97, 3)],
        ]
        z += pitch
    L += [
        [body - 0.1, round(length - 1.62, 3)],
        [a - 0.05, round(length - 0.28, 3)],
        [a, round(length - 0.2, 3)],
        [a, round(length - 0.05, 3)],
        [a - 0.12, length],
        [0, length],
    ]
    cross = [dict(box=[recess, 0.62, 1.5], at=[0, 0, length - 1.1], turn=t, cut=True) for t in (0, 90)] + [
        dict(rz=[[0, length - 1.7], [0.35, length - 1.6], [0.8, length + 0.2], [0, length + 0.2]], cut=True)
    ]
    return [dict(rz=L)] + cross


P.part(
    "plate_screw",
    "Screw of the round plate",
    "screw",
    dict(
        dia=ph(5.54, "RED+HERO", "head", 0.06),
        h=ph(9.2, "HERO+WHT_F", "head to tip: the tip shows under the front edge of the plate", 0.3),
    ),
    dims=dict(
        thread_dia=ph(3.0, "ABOVE+HERO", "M3: thread hole 2.4 to 2.5, tip 2.9", 0.15),
        recess_w=ph(3.0, "RED", "cross, tip to tip", 0.2),
    ),
    profile=dict(kind="solids", c="photo", src="RED+HERO", tol=0.15, base="tip", solids=screw(5.54, 9.2)),
    look=dict(type="screw", style="phillips countersunk"),
    material="steel",
    colour="#1c1c1e",
    finish="black, satin; the cross is worn bright at its edges",
    refs=[
        ("RED", "head from above"),
        ("HERO", "head in its countersink; the tip under the plate"),
        ("TEST", "two black screws loose beside the first JDDX2RS"),
    ],
    build=["Countersunk M3 screw with cross recess, 9.2 mm long.", "Thread 0.5 mm pitch."],
    unknown=["exact length: 9 or 10 mm"],
)
P.part(
    "bar_screw",
    "Screw of the arm",
    "screw",
    dict(
        dia=ph(5.53, "RED+HERO+ABOVE", "head, four photos", 0.02),
        h=est(6.0, "enters the 8.5 mm high end block; the board screw comes from the other side, so it can not be longer", 1.0),
    ),
    dims=dict(recess_w=ph(3.0, "ABOVE", "cross, tip to tip", 0.2)),
    profile=dict(kind="solids", c="photo", src="ABOVE+HERO", tol=0.15, base="tip", solids=screw(5.53, 6.0)),
    look=dict(type="screw", style="phillips countersunk"),
    material="steel",
    colour="#1c1c1e",
    finish="black, satin",
    refs=[("ABOVE", "both heads straight from above"), ("HERO", "heads level with the arms"), ("OPEN", "from the front")],
    build=["The same countersunk cross-recess screw, shorter."],
    unknown=["length and thread inside the block"],
)
P.part(
    "end_block",
    "End block of the fader",
    "other",
    dict(
        w=ph(6.66, "RED+HERO", "from x 22.2 to 28.9", 0.06),
        d=ph(15.55, "RED+HERO", "from y -7.74 to 7.82", 0.1),
        h=ph(8.52, "HERO+RED", "from the ring down to the board", 0.13),
    ),
    dims=dict(
        rail_dia=ph(2.4, "HERO+RED", "holes for the two rails", 0.08),
        gate_w=ph(4.3, "RED", "flat oval mark on the rear face", 0.3),
        gate_h=ph(2.7, "RED", "", 0.5),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="HERO+RED",
        tol=0.12,
        base="top of the board",
        solids=[
            dict(inset=[[0, 0], [0, 7.3], [0.08, 7.42], [0.08, 8.32], [0.2, 8.52]], w=6.66, d=15.55, r=0.55),
            dict(box=[0.14, 15.75, 8.3], at=[0.15, 0, 0]),
            dict(box=[4.3, 0.12, 2.7], r=0.05, at=[0.05, -7.80, 1.3], colour="#3b3e41"),
        ],
    ),
    look=dict(type="other"),
    material="plastic (moulded)",
    colour=BLACK,
    finish="satin black, a thin mould line up the middle of the front and rear faces, a flat oval gate mark on the rear face",
    detail=[
        "Holds the two rails; the arm of the metal ring is screwed on from above, the board from below.",
        "The top 1 mm is set back a hair.",
    ],
    refs=[
        ("HERO", "front faces, mould line and rail"),
        ("RED", "rear faces with the oval mark"),
        ("WHT_F", "front faces"),
        ("OPEN", "from the front without the plate"),
    ],
    build=[
        "Box 6.66 x 15.55 x 8.52 mm with small corner radii.",
        "Mould line on front and rear, oval mark low on the rear face.",
        "Two holes for the rails.",
    ],
    unknown=["how deep the rails go in"],
)
P.part(
    "rail",
    "Steel rail",
    "other",
    dict(
        w=est(55.0, "44.4 mm between the blocks can be seen; each end goes about 5 mm into its block", 2.0),
        dia=ph(2.40, "HERO+RED+ABOVE", "seen through the slot, beside the blocks and from above", 0.08),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="ABOVE+HERO",
        tol=0.1,
        base="middle of the rail",
        solids=[dict(cyl=[2.40, 55.0], at=[-27.5, 0, 0], axis=[1, 0, 0])],
    ),
    look=dict(type="other"),
    material="polished steel",
    colour=STEEL,
    finish="polished, mirror like",
    detail=["The two rails lie 8.80 mm apart (y -4.30 and +4.50), their middle 6.97 mm below the top of the plate."],
    refs=[
        ("ABOVE", "both rails from above"),
        ("OPEN", "from the front"),
        ("HERO", "rear rail through the slot"),
        ("TEST", "the same rails on the first JDDX2RS"),
    ],
    build=["Round bar 2.4 mm, both ends in the end blocks."],
    unknown=["length inside the blocks"],
)
K = "#1e2021"
P.part(
    "carriage",
    "Carriage on the two rails",
    "other",
    dict(
        w=ph(19.4, "ABOVE", "outer faces of its four guides", 0.2),
        d=ph(13.8, "ABOVE", "", 0.2),
        h=ph(5.6, "OPEN+ABOVE", "from d 4.26 to about 9.8", 0.4),
    ),
    dims=dict(
        guide_w=ph(2.83, "ABOVE", "", 0.08),
        deck_w=ph(11.4, "ABOVE", "raised middle part that holds the stem", 0.2),
        deck_d=ph(4.57, "ABOVE", "", 0.15),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="ABOVE+OPEN",
        tol=0.2,
        base="its underside, 9.8 mm below the top of the plate",
        solids=[
            dict(box=[19.4, 13.8, 0.9], r=0.3, colour=K),
            dict(box=[13.8, 0.6, 3.6], at=[0, 6.6, 0], colour=K),
            dict(box=[13.8, 0.6, 3.6], at=[0, -6.63, 0], colour=K),
            dict(box=[11.4, 4.57, 5.54], r=0.25, at=[0, 0.19, 0], colour=K),
            dict(box=[1.1, 3.4, 3.2], at=[-6.2, 0.1, 0], colour=K),
            dict(box=[1.1, 3.4, 3.2], at=[6.2, 0.1, 0], colour=K),
        ]
        + [dict(box=[2.83, 4.83, 4.9], r=0.2, at=[s * 8.285, -4.52, 0], colour=K) for s in (-1, 1)]
        + [dict(box=[2.83, 5.32, 4.9], r=0.2, at=[s * 8.285, 4.19, 0], colour=K) for s in (-1, 1)]
        + [dict(box=[2.83, 3.7, 3.4], at=[s * 8.285, -0.27, 0], colour=K) for s in (-1, 1)]
        + [dict(cyl=[3.6, 3], at=[s * 7.75, -0.2, 2.6], cut=True) for s in (-1, 1)]
        + [dict(box=[9.4, 1.4, 2.5], at=[0, 0.1, 4.3], cut=True)],
    ),
    look=dict(type="other"),
    material="plastic (moulded)",
    colour=K,
    finish="satin black, a little grease on it",
    detail=[
        "Four guides, two on each rail, with a thin wall along each outer side; between the rails a raised deck with the slit for the stem.",
        "It slides 20.7 mm; rubber rings on the rails stop it softly.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=ph(20.7, "RED+HERO", "cap at both stops", 0.3)),
    refs=[
        ("ABOVE", "guides, side walls and deck straight from above"),
        ("OPEN", "from the front with the stem"),
        ("TEST", "the carriage of the first JDDX2RS from the side"),
    ],
    build=[
        "Floor plate, two side walls, four guides with a hole for the rail each.",
        "Raised deck in the middle with a slit for the stem.",
        "It slides on the rails as one piece with stem, magnet and cap.",
    ],
    unknown=["underside: always hidden by the board"],
)
STEM = [
    [-4.7, 0],
    [4.7, 0],
    [4.7, 0.55],
    [3.85, 0.75],
    [3.85, 1.75],
    [2.25, 2.0],
    [2.25, 6.3],
    [1.85, 6.7],
    [1.85, 15.4],
    [1.55, 15.75],
    [-1.55, 15.75],
    [-1.85, 15.4],
    [-1.85, 6.7],
    [-2.25, 6.3],
    [-2.25, 2.0],
    [-3.85, 1.75],
    [-3.85, 0.75],
    [-4.7, 0.55],
]
P.part(
    "stem",
    "Stem of the fader",
    "lever",
    dict(
        w=ph(9.4, "ABOVE+OPEN", "its foot with the two clips", 0.2),
        d=ph(1.05, "ABOVE", "sheet thickness", 0.08),
        h=ph(15.75, "OPEN+ABOVE", "foot 5 mm below, tip about 10.7 mm above the top of the plate", 0.9),
    ),
    dims=dict(
        tip_w=ph(3.70, "OPEN+ABOVE", "", 0.1),
        shoulder_w=ph(4.5, "OPEN+FF_SIDE", "the part that shows between plate and cap", 0.15),
        foot_w=ph(7.7, "ABOVE", "", 0.15),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="OPEN+ABOVE",
        tol=0.2,
        base="foot, 5.0 mm below the top of the plate",
        solids=[dict(pts=STEM, d=1.05, round=0.12)],
    ),
    look=dict(type="lever", style="flat fader stem"),
    material="nickel-plated steel",
    colour=NICKEL,
    finish="bright nickel",
    refs=[
        ("OPEN", "whole stem from the front"),
        ("ABOVE", "its top and the two clips"),
        ("FF_SIDE", "the part that shows under the cap"),
    ],
    build=["Flat strip 1.05 mm thick with a wider foot that is clipped into the carriage."],
    unknown=["exact height: two readings, 9.7 and 11.5 mm above the plate"],
)
P.part(
    "magnet",
    "Magnet under the carriage",
    "other",
    dict(
        w=est(3.0, "never shown: a small block for the two magnetic sensors", 1.5),
        d=est(3.0, "never shown", 1.5),
        h=est(1.0, "it has to pass over the board", 0.5),
    ),
    look=dict(type="other"),
    material="neodymium magnet (est)",
    colour="#b8babd",
    finish="nickel",
    refs=[
        ("OPEN", "the two magnetic sensors H1 and H2 on the board that read it"),
        ("CALIB", "contactless circuit with cut-in trimmers"),
    ],
    build=["Small block under the middle of the carriage; hidden."],
    unknown=["size, number and place of the magnets"],
)
RING = [[1.2 + 0.5 + 0.5 * math.cos(math.radians(a)), 0.5 + 0.5 * math.sin(math.radians(a))] for a in range(0, 361, 30)]
P.part(
    "o_ring",
    "Rubber ring on the rail",
    "ring",
    dict(
        dia=est(4.4, "fits the 2.4 mm rail with a 1 mm cord, as the two spare rings of the first JDDX2RS", 0.4),
        h=est(1.0, "44.4 between the blocks less 19.4 carriage less 20.7 travel leaves 4.3 mm for stops", 0.3),
    ),
    profile=dict(kind="solids", c="est", src=None, tol=0.4, base="one side of the ring", solids=[dict(rz=RING)]),
    look=dict(type="ring"),
    material="black rubber",
    colour="#161616",
    finish="matt",
    detail=["Soft stop between carriage and end block. The maker says: put onto the fader rail, on the connector side."],
    refs=[("TEST", "installation text: rings on the rail"), ("HERO", "dark ring where the front rail leaves the left block")],
    build=["Ring with a round section, pushed onto the rail against the end block."],
    unknown=["exact size"],
)
B_OUT = [[-29.05, 8.75], [-29.05, -8.62], [-15.0, -16.7], [14.75, -16.7], [29.05, -8.6], [29.05, 8.75]]
P.part(
    "board",
    "Circuit board",
    "other",
    dict(w=W, d=ph(25.45, "RED+OPEN+ABOVE", "from y -16.70 to 8.75", 0.12), h=TBO),
    dims=dict(
        rear_edge_w=ph(29.8, "OPEN+ABOVE", "straight rear edge between the two cut corners", 0.2),
        side_h=ph(17.4, "OPEN+ABOVE", "straight part of each end", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="OPEN+ABOVE",
        tol=0.12,
        base="its underside",
        solids=[
            dict(xy=B_OUT, h=0.04, colour=BOARD),
            dict(xy=B_OUT, h=1.42, at=[0, 0, 0.04], colour=BOARD_E),
            dict(xy=B_OUT, h=0.04, at=[0, 0, 1.46], colour=BOARD),
            dict(box=[2.9, 3.4, 0.01], at=[12.05, -0.25, 1.50], colour="#6e1013"),
            dict(box=[2.9, 3.4, 0.01], at=[-13.2, -0.25, 1.50], colour="#6e1013"),
        ],
    ),
    look=dict(type="other", style="circuit board"),
    material="FR4 circuit board, red solder mask, white print",
    colour=BOARD,
    finish="glossy red, pale pink milled edge",
    detail=[
        "Both rear corners are cut off at about 29.5 degrees.",
        "Above each magnetic sensor a window without copper looks darker.",
    ],
    printed=dict(colour="white", what="part names; JESSE DEAN DESIGNS / JDDX2RS-A CONTACTLESS V2.0 / 36MM FADER / SOCAL 2018"),
    mount="two black pan head screws from below into the end blocks",
    refs=[
        ("OPEN", "underside straight on with every part"),
        ("ABOVE", "top side through the ring"),
        ("RED", "rear corners beside the plate"),
        ("HERO", "front edge"),
    ],
    build=[
        "Pull up the outline 1.5 mm; red on both faces, pale edge.",
        "Place the parts of the underside and the two trimmers.",
        "Print the part names in white.",
    ],
)
P.part(
    "board_screw",
    "Screw of the board",
    "screw",
    dict(
        dia=ph(5.9, "OPEN", "head", 0.15),
        h=est(7.2, "head 2.1 and about 5 mm of thread: through the 1.5 mm board into the block", 1.0),
    ),
    dims=dict(head_h=est(2.1, "usual pan head of this width", 0.3), recess_w=ph(3.5, "OPEN", "cross, tip to tip", 0.3)),
    profile=dict(
        kind="solids",
        c="photo",
        src="OPEN",
        tol=0.2,
        base="tip of the thread; the head ends at the top",
        solids=[
            dict(
                rz=[[0, 0], [1.1, 0], [1.2, 0.15]]
                + [
                    q
                    for k in range(9)
                    for q in ([1.2, round(0.2 + 0.52 * k, 2)], [1.5, round(0.42 + 0.52 * k, 2)], [1.2, round(0.66 + 0.52 * k, 2)])
                ]
                + [[1.45, 5.1], [2.95, 5.1], [2.95, 6.0], [2.6, 6.75], [1.9, 7.1], [0, 7.2]]
            ),
            dict(box=[3.5, 0.8, 1.6], at=[0, 0, 5.9], turn=0, cut=True),
            dict(box=[3.5, 0.8, 1.6], at=[0, 0, 5.9], turn=90, cut=True),
        ],
    ),
    look=dict(type="screw", style="phillips pan head"),
    material="steel",
    colour="#1d1d1f",
    finish="black, satin",
    refs=[("OPEN", "both heads on the underside"), ("TEST", "underside of the first JDDX2RS with the same screws")],
    build=["Pan head screw with a cross recess."],
    unknown=["length"],
)
rays = [
    dict(
        box=[0.28, 0.75, 0.06],
        at=[round(1.95 * math.sin(math.radians(a)), 3), round(-0.1 - 1.95 * math.cos(math.radians(a)), 3), 4.86],
        turn=a,
        colour="#0f2740",
    )
    for a in range(-135, 136, 30)
]
P.part(
    "trimmer",
    "Cut-in trimmer",
    "knob",
    dict(
        w=ph(6.57, "ABOVE", "6.60 in the data sheet", 0.06),
        d=ph(6.45, "ABOVE", "", 0.12),
        h=ph(4.85, "HERO+ABOVE", "4.88 in the data sheet", 0.1),
    ),
    dims=dict(
        rotor_dia=ph(2.75, "ABOVE", "", 0.12),
        slot_w=ph(0.65, "ABOVE", "cross slot, 0.6 in the data sheet", 0.1),
        pin_dia=pub(0.46, "BOURNS", "", 0.03),
        pin_pitch=pub(2.54, "BOURNS", "", 0.05),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="ABOVE+BOURNS",
        tol=0.12,
        base="top of the board",
        solids=[
            dict(box=[6.57, 6.45, 4.85], r=0.12, bevel=0.08),
            dict(cyl=[2.95, 1.2], at=[0, -0.05, 4.05], cut=True),
            dict(rz=[[0, 3.9], [1.375, 3.9], [1.375, 4.72], [0, 4.72]], at=[0, -0.05, 0], colour="#b9bfbf"),
            dict(box=[2.5, 0.65, 1.0], at=[0, -0.05, 4.02], turn=0, colour="#20262b"),
            dict(box=[2.5, 0.65, 1.0], at=[0, -0.05, 4.02], turn=90, colour="#20262b"),
            dict(cyl=[0.55, 0.05], at=[-2.25, 1.75, 4.84], colour="#101418"),
        ]
        + rays,
    ),
    look=dict(type="knob", style="trimmer"),
    material="blue plastic, metal rotor",
    colour="#1d4f8f",
    finish="satin blue, model number 3362 and pin numbers 1 and 3 moulded in front of the rotor, a dial of short rays round it",
    detail=[
        "Type 3362 (1/4 inch square): the number is moulded on the part and shows through the CUT-IN hole.",
        "Turned with a small screwdriver through the plate: left one for the left end of the fader, right one for the right end.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=pub(270, "BOURNS", "mechanical angle", 5)),
    maker_part="3362P type",
    refs=[
        ("ABOVE", "both trimmers from above"),
        ("OPEN", "from the front, and their pins on the underside"),
        ("BOURNS", "data sheet of this type"),
        ("RED", "through the CUT-IN holes"),
    ],
    build=["Blue box with a round metal rotor and a cross slot.", "Three pins 0.46 mm go through the board."],
)
P.part(
    "pin_joint",
    "Solder joint of a trimmer pin",
    "terminal",
    dict(dia=ph(1.75, "OPEN", "solder cone", 0.15), h=ph(1.2, "OPEN", "height of the cone, seen askew", 0.4)),
    profile=dict(
        kind="solids",
        c="photo",
        src="OPEN",
        tol=0.2,
        base="underside of the board",
        solids=[dict(rz=[[0, 0], [0.87, 0], [0.62, 0.18], [0.36, 0.6], [0.25, 1.1], [0, 1.2]])],
    ),
    look=dict(type="terminal"),
    material="solder over a tinned pin, metal",
    colour=SOLDER,
    finish="bright",
    refs=[("OPEN", "six joints on the underside"), ("BOURNS", "pin layout 2.54 mm")],
    build=["Small bright cone round the pin."],
)
JX = lambda s, w, z0, z1, d0, d1: dict(box=[w, d1 - d0, z1 - z0], at=[s, (d0 + d1) / 2, z0])
P.part(
    "header",
    "4-pin connector (JST PH, 2.0 mm)",
    "socket",
    dict(w=pub(9.9, "JST", "B4B-PH-K-S", 0.1), d=pub(4.5, "JST", "", 0.1), h=HC),
    dims=dict(
        pitch=pub(2.0, "JST", "1.85 to 2.0 on the photos", 0.05),
        pin_w=pub(0.5, "JST", "", 0.03),
        pins_from_edge=pub(1.7, "JST", "row of pins from the long side with the wall slots", 0.05),
        tail=pub(3.4, "JST", "pins behind the board side", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="pub",
        src="JST",
        tol=0.15,
        base="board side; own y runs to the closed long side",
        solids=[
            JX(0, 9.9, 0, 1.2, -1.7, 2.8),
            JX(0, 9.9, 0, 6.0, 2.1, 2.8),
            JX(-4.6, 0.7, 0, 6.0, -1.7, 2.8),
            JX(4.6, 0.7, 0, 6.0, -1.7, 2.8),
            JX(-3.6, 2.7, 0, 6.0, -1.7, -1.1),
            JX(3.6, 2.7, 0, 6.0, -1.7, -1.1),
            JX(0, 9.9, 0, 3.0, -1.7, -1.1),
        ]
        + [dict(box=[0.5, 0.5, 5.2], at=[x, 0, 0.2], colour="#d0cdbf", metal=True) for x in (-3, -1, 1, 3)]
        + [dict(box=[0.5, 0.5, 2.2], at=[x, 0, -2.2], colour="#d0cdbf", metal=True) for x in (-3, -1, 1, 3)],
    ),
    look=dict(type="socket", style="jst_ph_4"),
    material="PA 66, white; tin-plated pins",
    colour="#e6e1cf",
    finish="matt cream white",
    detail=[
        "It lies along the cut corner at the rear right and opens downward; the plug of the PT01 Scratch goes straight in.",
        "Pins: yellow (3.3 V) and three white wires in the turntable's own plug.",
    ],
    maker_part="B4B-PH-K-S type",
    refs=[
        ("OPEN", "open side with four pins"),
        ("JST", "data sheet with all sizes"),
        ("RED", "its white edge beside the board"),
        ("PINOUT", "plug and wire order"),
    ],
    build=[
        "White tray with one low long side, four square pins 2.0 mm apart.",
        "The tails go through the board and are soldered on the top side.",
    ],
)
P.part(
    "header_joint",
    "Solder joint of a connector pin",
    "terminal",
    dict(dia=ph(1.6, "RED+ABOVE", "", 0.15), h=ph(1.0, "RED", "height of the ball, seen askew", 0.3)),
    profile=dict(
        kind="solids",
        c="photo",
        src="RED",
        tol=0.2,
        base="top of the board",
        solids=[dict(rz=[[0, 0], [0.8, 0], [0.72, 0.3], [0.5, 0.7], [0.2, 0.95], [0, 1.0]])],
    ),
    look=dict(type="terminal"),
    material="solder over a tinned pin, metal",
    colour=SOLDER,
    finish="bright",
    refs=[("RED", "four joints beside the plate"), ("ABOVE", "from above")],
    build=["Small bright ball round the pin."],
)


def chip(w, d, h, body, code=None, ends=0.42, top="#d0cbb8"):
    """chip part: body between two tinned ends; own x = long side"""
    e = [dict(box=[ends, d, h], at=[s * (w - ends) / 2, 0, 0], colour=TIN, metal=True) for s in (-1, 1)]
    e += [
        dict(box=[w - 2 * ends, d * 0.98, h - 0.08], at=[0, 0, 0], colour="#cfc9b4"),
        dict(box=[w - 2 * ends, d * 0.96, 0.08], at=[0, 0, h - 0.08], colour=body),
    ]
    e += [
        dict(rz=[[0, 0], [0.75, 0], [0.55, 0.1], [0.2, 0.35], [0, 0.4]], at=[s * (w / 2 + 0.02), 0, 0], colour=SOLDER, metal=True)
        for s in (-1, 1)
    ]
    return e + ([dict(box=[1.0, 0.45, 0.01], at=[0, 0, h], colour=code)] if code else [])


smd = "surface-mount part"
P.part(
    "resistor",
    "Chip resistor 1206",
    "other",
    dict(
        w=ph(3.07, "OPEN", "ten of them measured, with solder", 0.12),
        d=ph(1.48, "OPEN", "", 0.08),
        h=est(0.55, "usual 1206 resistor", 0.1),
    ),
    profile=dict(
        kind="solids", c="photo", src="OPEN", tol=0.12, base="board", solids=chip(3.07, 1.5, 0.55, "#17181a", "#b9b9b4")
    ),
    look=dict(type="other", style=smd),
    material="ceramic chip",
    colour="#17181a",
    finish="black top with a small light number, tinned ends",
    detail=["13 of them. Printed values that can be read: 361 on R2 and R5, 470 on R4 (about), 001 on R15."],
    refs=[("OPEN", "all resistors straight on"), ("TEST", "the first board with only one of them")],
    build=["Ceramic chip with a black top and two tinned ends."],
    unknown=["most printed values"],
)
P.part(
    "led",
    "Small LED L1",
    "led",
    dict(w=ph(3.25, "OPEN", "", 0.15), d=ph(1.46, "OPEN", "", 0.08), h=est(1.0, "usual 1206 LED", 0.2)),
    profile=dict(
        kind="solids",
        c="photo",
        src="OPEN",
        tol=0.15,
        base="board",
        solids=[dict(box=[0.75, 1.5, 0.5], at=[s * 1.24, 0, 0], colour=TIN, metal=True) for s in (-1, 1)]
        + [
            dict(box=[1.8, 1.45, 0.45], colour="#e8e4d6"),
            dict(box=[1.75, 1.35, 1.0], r=0.1, bevel=0.15, colour="#e9ecdf", alpha=0.75),
        ],
    ),
    look=dict(type="led", style=smd),
    material="clear resin on a chip base",
    colour="#e9ecdf",
    finish="clear, off in every picture",
    refs=[("OPEN", "L1 beside R13, plus sign at its rear end"), ("CALIB", "guide to setting the fader")],
    build=["Clear block between two tinned ends."],
    unknown=["light colour: never shown lit"],
)
P.part(
    "cap_small",
    "Tantalum capacitor, short (C2, C4)",
    "other",
    dict(w=ph(3.3, "OPEN", "", 0.12), d=ph(1.7, "OPEN", "", 0.12), h=est(1.6, "usual case A", 0.3)),
    profile=dict(
        kind="solids",
        c="photo",
        src="OPEN",
        tol=0.15,
        base="board",
        solids=[
            dict(inset=[[0, 0.1], [0, 0.8], [0.08, 1.6]], w=2.8, d=1.62, r=0.05),
            dict(box=[0.5, 1.2, 0.12], at=[1.45, 0, 0], colour=TIN, metal=True),
            dict(box=[0.5, 1.2, 0.12], at=[-1.45, 0, 0], colour=TIN, metal=True),
            dict(box=[0.12, 1.2, 0.7], at=[1.43, 0, 0], colour=TIN, metal=True),
            dict(box=[0.12, 1.2, 0.7], at=[-1.43, 0, 0], colour=TIN, metal=True),
            dict(box=[0.45, 1.5, 0.01], at=[1.05, 0, 1.6], colour="#6d6e6a"),
        ],
    ),
    look=dict(type="other", style=smd),
    material="moulded epoxy",
    colour="#2a2b28",
    finish="matt dark grey, lighter bar at the plus end, small light number",
    refs=[("OPEN", "C2 and C4 straight on"), ("ABOVE", "the other side of the same board")],
    build=["Dark block with sloping sides, tin strips at both ends."],
)
P.part(
    "cap_long",
    "Tantalum capacitor, long (C3, C5)",
    "other",
    dict(w=ph(4.7, "OPEN", "with its solder pads", 0.2), d=ph(1.85, "OPEN", "", 0.12), h=est(1.6, "usual case", 0.3)),
    profile=dict(
        kind="solids",
        c="photo",
        src="OPEN",
        tol=0.2,
        base="board",
        solids=[
            dict(inset=[[0, 0.1], [0, 0.8], [0.08, 1.6]], w=3.2, d=1.75, r=0.05),
            dict(box=[1.0, 1.5, 0.12], at=[1.8, 0, 0], colour=SOLDER, metal=True),
            dict(box=[1.0, 1.5, 0.12], at=[-1.8, 0, 0], colour=SOLDER, metal=True),
            dict(box=[0.12, 1.3, 0.7], at=[1.63, 0, 0], colour=TIN, metal=True),
            dict(box=[0.12, 1.3, 0.7], at=[-1.63, 0, 0], colour=TIN, metal=True),
            dict(box=[0.45, 1.6, 0.01], at=[1.2, 0, 1.6], colour="#6d6e6a"),
        ],
    ),
    look=dict(type="other", style=smd),
    material="moulded epoxy",
    colour="#2a2b28",
    finish="matt dark grey, light print 155 and a letter",
    refs=[("OPEN", "C3 and C5 straight on"), ("ABOVE", "the other side of the same board")],
    build=["Dark block with sloping sides and visible solder pads at both ends."],
)
P.part(
    "cap_ceramic",
    "Ceramic capacitor C1",
    "other",
    dict(w=ph(2.95, "OPEN", "", 0.12), d=ph(1.48, "OPEN", "", 0.1), h=est(0.9, "usual 1206 capacitor", 0.2)),
    profile=dict(
        kind="solids",
        c="photo",
        src="OPEN",
        tol=0.15,
        base="board",
        solids=[dict(box=[0.45, 1.5, 0.9], at=[s * 1.25, 0, 0], colour=TIN, metal=True) for s in (-1, 1)]
        + [dict(box=[2.1, 1.46, 0.88], at=[0, 0, 0])],
    ),
    look=dict(type="other", style=smd),
    material="ceramic",
    colour="#8a7763",
    finish="matt brown, tinned ends",
    refs=[("OPEN", "C1 beside the chip"), ("ABOVE", "the other side of the same board")],
    build=["Brown block with two tinned ends."],
)
LEG = lambda x, y, w, d: dict(box=[w, d, 0.12], at=[x, y, 0], colour=TIN, metal=True)
P.part(
    "sot",
    "Three-legged part (sensors H1, H2; transistors T1, T2)",
    "other",
    dict(w=ph(2.95, "OPEN", "body", 0.15), d=ph(3.4, "OPEN", "with its legs", 0.3), h=est(1.1, "usual SOT-23", 0.15)),
    dims=dict(body_d=ph(1.55, "OPEN", "", 0.12)),
    profile=dict(
        kind="solids",
        c="photo",
        src="OPEN",
        tol=0.15,
        base="board; own y toward the side with two legs",
        solids=[
            dict(inset=[[0.06, 0.08], [0, 0.6], [0.1, 1.1]], w=2.95, d=1.5, r=0.06),
            LEG(-0.95, 1.2, 0.45, 1.0),
            LEG(0.95, 1.2, 0.45, 1.0),
            LEG(0, -1.2, 0.45, 1.0),
        ],
    ),
    look=dict(type="other", style=smd),
    material="moulded epoxy, tinned legs",
    colour="#1b1c1d",
    finish="matt black",
    detail=["H1 and H2 are the magnetic sensors, one near each end of the travel; T1 and T2 switch the sound."],
    refs=[("OPEN", "H1, H2, T1 and T2 straight on"), ("CALIB", "what the two sensors are set to")],
    build=["Small black block, two legs on one long side, one on the other."],
    unknown=["exact type of the sensors"],
)
P.part(
    "ic",
    "Chip IC1 (8 legs)",
    "other",
    dict(w=ph(5.07, "OPEN", "body", 0.1), d=ph(3.86, "OPEN", "body", 0.1), h=est(1.6, "usual SO-8", 0.2)),
    dims=dict(over_legs=ph(6.0, "OPEN", "", 0.25), leg_pitch=ph(1.32, "OPEN", "1.27 is the standard", 0.06)),
    profile=dict(
        kind="solids",
        c="photo",
        src="OPEN",
        tol=0.12,
        base="board",
        solids=[
            dict(inset=[[0.12, 0.15], [0, 0.75], [0.15, 1.6]], w=5.0, d=3.9, r=0.06),
            dict(cyl=[0.6, 0.02], at=[-1.9, 1.35, 1.59], colour="#0b0b0b"),
        ]
        + [
            q
            for k in range(4)
            for s in (-1, 1)
            for q in (
                LEG(-1.905 + 1.27 * k, s * 2.65, 0.42, 0.8),
                dict(box=[0.42, 0.45, 0.12], at=[-1.905 + 1.27 * k, s * 2.05, 0.7], colour=TIN, metal=True),
                dict(box=[0.42, 0.12, 0.78], at=[-1.905 + 1.27 * k, s * 2.27, 0.04], colour=TIN, metal=True),
            )
        ],
    ),
    look=dict(type="other", style=smd),
    material="moulded epoxy, tinned legs",
    colour="#1a1b1c",
    finish="matt black",
    refs=[("OPEN", "IC1 in the middle of the board"), ("ABOVE", "the other side of the same board")],
    build=["SO-8 body with four bent legs on each long side."],
    unknown=["type: its print can not be read"],
)
P.part(
    "jumper",
    "Solder jumper PT-S / 2CH",
    "terminal",
    dict(
        w=ph(5.9, "OPEN", "three pads in the frame", 0.2),
        d=ph(1.9, "OPEN", "", 0.15),
        h=ph(0.45, "OPEN", "solder seen askew", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="OPEN",
        tol=0.2,
        base="board; own x to the PT-S side",
        solids=[dict(box=[1.75, 1.7, 0.04], at=[x, 0, 0], colour=TIN, metal=True) for x in (1.85, 0.05, -1.95)]
        + [
            dict(
                inset=[[0, 0], [0.15, 0.25], [0.5, 0.42], [0.8, 0.45]],
                w=3.5,
                d=1.7,
                r=0.5,
                at=[0.95, 0, 0.02],
                colour=SOLDER,
                metal=True,
            ),
            dict(
                inset=[[0, 0], [0.15, 0.2], [0.5, 0.35], [0.8, 0.38]],
                w=1.7,
                d=1.7,
                r=0.4,
                at=[-1.95, 0, 0.02],
                colour=SOLDER,
                metal=True,
            ),
        ],
    ),
    look=dict(type="terminal"),
    material="solder",
    colour=SOLDER,
    finish="bright",
    detail=[
        "The two pads on the PT-S side are joined: set for the PT01 Scratch. The other way round is for a two-channel mixer."
    ],
    refs=[("OPEN", "jumper in its white frame"), ("CALIB", "guide of the same board")],
    build=["Three tinned pads in a row; the two on the PT-S side under one drop of solder."],
)
P.part(
    "via",
    "Plated hole (vias and test points)",
    "terminal",
    dict(dia=ph(0.8, "OPEN", "", 0.1), h=est(0.05, "copper and tin on the board", 0.03)),
    dims=dict(hole_dia=ph(0.4, "OPEN", "", 0.1)),
    profile=dict(
        kind="solids",
        c="photo",
        src="OPEN",
        tol=0.1,
        base="board",
        solids=[
            dict(rz=[[0.2, 0], [0.4, 0], [0.4, 0.05], [0.2, 0.05], [0.2, 0]], colour="#d9d2c0", metal=True),
            dict(cyl=[0.4, 0.01], colour="#2a0708"),
        ],
    ),
    look=dict(type="terminal"),
    material="tinned copper",
    colour="#d9d2c0",
    finish="bright ring",
    refs=[("OPEN", "small rings on the underside"), ("ABOVE", "small rings on the top side")],
    build=["Tiny bright ring with a dark hole."],
)
P.part(
    "test_pad",
    "Test pad H1, H2",
    "terminal",
    dict(dia=ph(1.45, "OPEN", "", 0.12), h=est(0.05, "copper and tin on the board", 0.03)),
    dims=dict(hole_dia=ph(0.7, "OPEN", "", 0.12)),
    profile=dict(
        kind="solids",
        c="photo",
        src="OPEN",
        tol=0.12,
        base="board",
        solids=[
            dict(rz=[[0.36, 0], [0.72, 0], [0.72, 0.05], [0.36, 0.05], [0.36, 0]], colour="#c9c2ae", metal=True),
            dict(cyl=[0.72, 0.01], colour="#2a0708"),
        ],
    ),
    look=dict(type="terminal"),
    material="tinned copper",
    colour="#c9c2ae",
    finish="bright ring",
    refs=[("OPEN", "two pads with H2 and H1 under them"), ("CALIB", "where the voltage of the two sensors is read")],
    build=["Bright ring with a dark hole."],
)


def cap_solids(wb, wt, db, dt, h, colour, stripe, sw):
    """the older cap: four sloping sides, a full stripe over front, top and rear. own height from its underside"""
    front = [
        [-wb / 2, 0],
        [wb / 2, 0],
        [wt / 2 + 0.12, h - 1.35],
        [wt / 2 - 0.28, h - 0.45],
        [wt / 2 - 1.15, h],
        [-wt / 2 + 1.15, h],
        [-wt / 2 + 0.28, h - 0.45],
        [-wt / 2 - 0.12, h - 1.35],
    ]
    side = [
        [-db / 2, 0],
        [db / 2, 0],
        [dt / 2 + 0.02, h - 0.5],
        [dt / 2 - 0.25, h - 0.08],
        [dt / 2 - 0.6, h],
        [-dt / 2 + 0.6, h],
        [-dt / 2 + 0.25, h - 0.08],
        [-dt / 2 - 0.02, h - 0.5],
    ]
    grow = [[y * 1.0025, z if z == 0 else z + 0.025] for y, z in side]
    return [
        dict(pts=front, d=db + 1, within=dict(side=side, w=wb + 1), round=0.18, colour=colour),
        dict(
            pts=[[-sw / 2, 0], [sw / 2, 0], [sw / 2, h + 1], [-sw / 2, h + 1]],
            d=db + 1,
            within=dict(side=grow, w=4),
            colour=stripe,
        ),
        dict(box=[4.1, 1.5, 12.0], at=[0, 0, -0.01], cut=True),
    ]


CAPD = dict(
    line_w=ph(1.85, "RED+OG", "white stripe", 0.08),
    top_w=ph(8.45, "RED+HERO+OG", "", 0.12),
    top_d=ph(19.7, "RED+HERO+OG", "", 0.15),
    gap_under=ph(2.2, "RED+HERO", "underside above the plate", 0.2),
)
P.part(
    "fader_cap",
    "Fader cap, black",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(11.45, "RED+HERO+OG", "at its foot; 11.3 on the JDDX2RS-A, 11.6 on the JDDX2R", 0.2),
            d=ph(20.1, "RED+HERO+OG", "at its foot", 0.2),
            h=ph(14.15, "RED+HERO", "from 2.2 to 16.35 above the plate", 0.2),
            color="#1f2022",
            line=True,
            line_color="#f3f6f8",
        )
    ),
    dims=CAPD,
    profile=dict(
        kind="solids",
        c="photo",
        src="RED+HERO+OG",
        tol=0.15,
        base="its underside, 2.2 mm above the plate",
        solids=cap_solids(11.45, 8.45, 20.1, 19.7, 14.15, "#1f2022", "#f3f6f8", 1.85),
    ),
    look=dict(type="crossfader", style="wedge cap"),
    material="plastic with a soft touch coating",
    colour="#1f2022",
    finish="matt, slightly rubbery",
    detail=[
        "Narrower at the top; the two long sides slope, the two short ends are nearly upright.",
        "A white stripe runs over the whole front, top and rear.",
        "Colours: black cap on the red and white fader, red cap on the black one, silver on the limited blue and purple ones.",
        "Today's spare caps (Chroma Caps MK2: foot 12 x 22, top 9, 14 high) have a thin line on top and a short one low on the front instead.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=ph(20.7, "RED+HERO", "cap at both stops", 0.3)),
    mount="pushed onto the flat stem",
    refs=[
        ("RED", "from above, right stop"),
        ("HERO", "front, left stop"),
        ("OG", "the same cap in red, largest picture"),
        ("CAP_1", "today's spare cap, another shape"),
    ],
    build=[
        "Body both outlines share: front view and side view.",
        "Round every edge by about 0.2 mm, the top edges more.",
        "White stripe 1.85 mm wide over front, top and rear.",
        "Slit 4.1 x 1.5 mm in the foot for the stem.",
    ],
)
P.part(
    "host_plug",
    "Plug of the turntable (JST PHR-4, belongs to the PT01 Scratch)",
    "cable",
    dict(
        w=pub(9.8, "JST", "PHR-4", 0.1),
        d=pub(4.5, "JST", "", 0.1),
        h=est(8.0, "plug 6.35 in the data sheet, with its wires bent away", 1),
    ),
    dims=dict(wires=ph(4, "TEST2", "one yellow, three white", 0), wire_dia=est(1.1, "AWG 26 to 28 wire for this contact", 0.3)),
    profile=dict(
        kind="solids",
        c="pub",
        src="JST",
        tol=0.2,
        base="mating end",
        solids=[dict(box=[7.6, 3.2, 6.0], r=0.15, at=[0, 0, 0]), dict(box=[9.8, 4.4, 1.9], r=0.2, at=[0, 0, 4.45])]
        + [
            dict(
                path=[[x, 0, 5.5], [x, 0, 9], [x * 1.05, 0.5, 14], [x * 0.9, 4, 22], [x * 0.7, 12, 28], [x * 0.6, 24, 31]],
                dia=1.1,
                colour=c,
            )
            for x, c in ((-3, "#e6b52a"), (-1, "#e9e9e6"), (1, "#e9e9e6"), (3, "#e9e9e6"))
        ],
    ),
    look=dict(type="cable"),
    material="PA 66, white; PVC wires",
    colour="#ece8da",
    finish="matt",
    detail=["Not part of the fader: it hangs in the opening of the turntable and is moved from the old switch to the fader."],
    refs=[
        ("TEST2", "plug and wires in the opening of the PT01 Scratch"),
        ("PINOUT", "wire colours and order"),
        ("JST", "data sheet"),
    ],
    build=["White plug with one yellow and three white wires; only for a picture of the installation."],
    unknown=["length of the wires"],
)

# ---- 4. PLACES OF THE JDDX2RS-A ----------------------------------------------------------------------------------------------------------
STOP = ph(-10.35, "HERO+WHT_F", "middle of the cap at the left stop, as in the maker's front pictures; right stop +10.35", 0.3)
FX = X(STOP)
P.place("bracket", "bracket", X(0), Y(0), Z(1.48 + 1.49))
P.place("face_plate", "face_plate", X(0), Y(0), Z(1.48), parent="bracket")
UP, DOWN = (0, 0, 1), (0, 0, -1)
for n, y, t in (("rear", -18.0, 45), ("front", 18.0, 15)):
    P.place("plate_screw", f"plate_screw_{n}", X(0), ph(Y(y), "PL_R", "", 0.05), Z(9.2 - 0.02), rot=t, axis=UP, parent="bracket")
for n, x, t in (("left", -25.53, 20), ("right", 25.53, 5)):
    P.place("bar_screw", f"bar_screw_{n}", ph(X(x), "ABOVE+RED", "", 0.05), Y(0), Z(1.45 + 6.0), rot=t, axis=UP, parent="bracket")
for n, x in (("left", -25.55), ("right", 25.55)):
    P.place("end_block", f"end_block_{n}", ph(X(x), "RED+HERO", "", 0.06), Y(0.04), Z(DBT), parent="board")
for n, y in (("rear", -4.30), ("front", 4.50)):
    P.place(
        "rail",
        f"rail_{n}",
        X(0),
        ph(Y(y), "ABOVE+RED", "", 0.1),
        ph(Z(6.97), "HERO+RED", "height of the rails", 0.1),
        parent="end_block_left",
    )
P.place("carriage", "carriage", FX, Y(0), Z(9.8), parent="rail_rear")
P.place("stem", "stem", FX, ph(Y(-0.05), "RED+HERO", "middle of the cap", 0.15), Z(5.0), parent="carriage")
P.place("magnet", "magnet", FX, Y(0), Z(10.85), parent="carriage")
P.place(
    "fader_cap",
    "fader_cap",
    FX,
    ph(Y(-0.05), "RED+HERO", "middle of the cap", 0.15),
    ph(Z(-2.2), "RED+HERO", "underside of the cap", 0.2),
    parent="stem",
)
for n, x, ax in (("left_rear", -22.2, 1), ("left_front", -22.2, 1), ("right_rear", 22.2, -1), ("right_front", 22.2, -1)):
    P.place(
        "o_ring",
        f"o_ring_{n}",
        est(X(x), "against the end block", 0.5),
        Y(-4.30 if "rear" in n else 4.50),
        Z(6.97),
        axis=(ax, 0, 0),
        parent="rail_rear",
    )
P.place("board", "board", X(0), Y(0), Z(UND))
for n, x in (("left", -25.95), ("right", 25.95)):
    P.place(
        "board_screw",
        f"board_screw_{n}",
        ph(X(x), "OPEN", "", 0.1),
        ph(Y(0.35), "OPEN", "", 0.1),
        Z(UND - 5.1),
        axis=DOWN,
        rot=30 if n == "left" else 10,
        parent="board",
    )
for n, x in (("left", -3.88), ("right", 3.80)):
    P.place(
        "trimmer", f"trimmer_{n}", ph(X(x), "ABOVE+RED", "", 0.08), ph(Y(-11.58), "ABOVE+RED", "", 0.1), Z(DBT), parent="board"
    )
B = Z(UND)
for i, (x, y) in enumerate(((6.17, -11.6), (3.79, -14.2), (1.28, -11.57), (-1.34, -11.55), (-3.91, -14.07), (-6.39, -11.53))):
    P.place("pin_joint", f"pin_joint_{i + 1}", ph(X(x), "OPEN", "", 0.1), ph(Y(y), "OPEN", "", 0.1), B, axis=DOWN, parent="board")
JA, JC = 30.0, (19.70, -9.87)
P.place(
    "header",
    "header",
    ph(X(JC[0]), "RED+OPEN", "middle of the row of pins", 0.15),
    ph(Y(JC[1]), "RED+OPEN", "", 0.15),
    B,
    axis=DOWN,
    rot=-JA,
    parent="board",
)
for i, k in enumerate((-3, -1, 1, 3)):
    P.place(
        "header_joint",
        f"header_joint_{i + 1}",
        ph(X(JC[0] + k * math.cos(math.radians(JA))), "RED+ABOVE", "", 0.15),
        ph(Y(JC[1] + k * math.sin(math.radians(JA))), "RED+ABOVE", "", 0.15),
        Z(DBT),
        parent="board",
    )
P.place("host_plug", "host_plug", X(JC[0]), Y(JC[1]), B, axis=DOWN, rot=-JA, parent="header", shown=False)
PARTS_DOWN = [  # name, piece, x, y, turned (0 = own x along the board)
    ("R13", "resistor", 11.69, -12.13, 90),
    ("R10", "resistor", 6.16, -8.12, 90),
    ("R8", "resistor", 1.34, -8.06, 90),
    ("R9", "resistor", -1.48, -8.08, 90),
    ("R1", "resistor", -6.26, -8.06, 90),
    ("R15", "resistor", 0.75, -1.10, 90),
    ("R11", "resistor", -1.53, -1.01, 90),
    ("R3", "resistor", -13.57, -5.52, 0),
    ("R2", "resistor", -13.55, -3.36, 0),
    ("R5", "resistor", 9.07, 3.48, 0),
    ("R4", "resistor", 9.07, 5.80, 0),
    ("R7", "resistor", 4.51, 3.55, 90),
    ("R6", "resistor", -5.13, 4.92, 90),
    ("L1", "led", 9.37, -11.99, 90),
    ("C2", "cap_small", 8.88, -1.62, 90),
    ("C4", "cap_small", -4.15, -1.67, 90),
    ("C3", "cap_long", 3.27, -1.73, 90),
    ("C5", "cap_long", -9.93, -1.70, 90),
    ("C1", "cap_ceramic", -9.13, 3.41, 0),
    ("IC1", "ic", -0.45, 4.20, 90),
    ("H1", "sot", 13.10, 0.42, 90),
    ("H2", "sot", -14.15, 0.25, -90),
    ("T1", "sot", 6.04, -1.94, 180),
    ("T2", "sot", -7.07, -1.88, 180),
    ("PT-S_2CH", "jumper", -11.72, -11.0, 0),
]
for n, part, x, y, t in PARTS_DOWN:
    P.place(part, f"board.{n}", ph(X(x), "OPEN", "", 0.1), ph(Y(y), "OPEN", "", 0.1), B, axis=DOWN, rot=t, parent="board")
VIAS = [
    (8.51, -8.68),
    (14.41, -4.91),
    (11.11, -4.9),
    (10.65, -3.56),
    (7.52, -3.55),
    (4.24, -4.72),
    (1.58, -3.5),
    (-2.37, -3.49),
    (-5.55, -3.48),
    (-6.84, -4.6),
    (-7.99, -7.08),
    (-17.35, -7.93),
    (6.15, 2.26),
    (6.15, 6.01),
    (-5.14, 2.51),
    (-11.24, 2.28),
]
for i, (x, y) in enumerate(VIAS):
    P.place("via", f"via_{i + 1}", ph(X(x), "OPEN", "", 0.12), ph(Y(y), "OPEN", "", 0.12), B, axis=DOWN, parent="board")
    P.place("via", f"via_{i + 1}_top", ph(X(x), "OPEN", "", 0.12), ph(Y(y), "OPEN", "", 0.12), Z(DBT), parent="board")
for n, x in (("H2", 18.74), ("H1", 16.24)):
    P.place("test_pad", f"test_pad_{n}", ph(X(x), "OPEN", "", 0.1), ph(Y(4.84), "OPEN", "", 0.1), B, axis=DOWN, parent="board")
P.control_of(
    ["fader_cap", "stem", "carriage", "magnet"],
    "fader",
    (ph(FX, "HERO+WHT_F", "left stop", 0.3), ph(Y(-0.05), "RED+HERO", "", 0.15)),
    "fader",
    "Fader",
    "crossfader",
    src="RED+HERO",
    c="photo",
    tol=0.15,
    orientation="horizontal",
    cap=dict(w=11.45, d=20.1, h=14.15, color="#1f2022", finish="matt", line=True, line_color="#f3f6f8"),
    slot=dict(
        y=ph(Y(0.15), "PL_R", "middle of the slot", 0.05),
        x0=ph(X(-15.86), "PL_R", "", 0.05),
        x1=ph(X(15.74), "PL_R", "", 0.05),
        w=ph(3.01, "PL_R", "", 0.04),
    ),
    travel_mm=20.7,
    function="cuts the sound at both ends; the middle is open",
    manual_ref="fader",
)

# ---- 5. THE JDDX2R BOX ---------------------------------------------------------------------------------------------------------------------
BX, BY = 80.0 + 58.1 - 80.0 + 20.0, 0.0  # rear left corner of the box: 20 mm to the right of the fader
U = lambda x: round(BX + x, 3)
sh = lambda v, how, tol=0.1: drw(v, "SHELL", how, tol)
og = lambda v, how, tol=0.15: ph(v, "OG", how, tol)
QU = [0, 11.25, 22.5, 33.75, 45, 56.25, 67.5, 78.75, 90]
TOPB = [
    [round(0.609 + 3.015 * (1 - math.cos(math.radians(a))), 3), round(14.14 + 2.86 * math.sin(math.radians(a)), 3)] for a in QU
]
LIDB = [[round(3.02 * (1 - math.sin(math.radians(a))), 3), round(3.02 * (1 - math.cos(math.radians(a))), 3)] for a in QU]
BSLOT = pill(13.75 - 40, 65.1 - 40, -1.1, 2.45)
JACKS = [("input", 19.34), ("aux", 49.44), ("output", 60.81)]
JZ = 5.6
P.part(
    "x2r_shell",
    "JDDX2R: upper shell",
    "chassis",
    dict(w=sh(80.0, "over all"), d=sh(40.0, "over all"), h=sh(17.0, "box without its lid")),
    dims=dict(
        corner_r=sh(3.49, "corners seen from above"),
        top_edge_r=sh(2.9, "rounded edge of the closed side"),
        draft_deg=sh(2.47, "the walls lean in toward the top"),
        wall=sh(2.0, ""),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="SHELL",
        tol=0.1,
        base="seam with the lid, 3.0 mm above the desk",
        solids=[
            dict(inset=[[0, 0]] + TOPB, w=80.0, d=40.0, r=3.49),
            dict(inset=[[2.0, -1], [2.635, 0], [3.1, 15.0]], w=80.0, d=40.0, r=2.6, cut=True),
            dict(xy=BSLOT, h=4, at=[0, 0, 14], cut=True),
            dict(rz=[[0, 13], [1.6, 13], [1.6, 15.2], [3.1, 16.55], [3.1, 18], [0, 18]], at=[7.35 - 40, -1.0, 0], cut=True),
            dict(rz=[[0, 13], [1.6, 13], [1.6, 15.2], [3.1, 16.55], [3.1, 18], [0, 18]], at=[72.15 - 40, -1.0, 0], cut=True),
        ]
        + [dict(cyl=[5.95, 6], at=[x - 40, 22, JZ - 3.0], axis=[0, -1, 0], cut=True) for _, x in JACKS],
    ),
    look=dict(type="chassis"),
    material="ABS (general purpose), black",
    colour="#1f1f20",
    finish="fine matt grain on the walls, smoother top",
    detail=[
        "A Hammond 1551K standard box turned over: its closed side is the top, its lid the bottom.",
        "Holes: the slot, two countersunk screw holes, three sockets in the front wall that reach down to the seam.",
    ],
    maker_part="Hammond 1551KBK",
    refs=[
        ("SHELL", "dimension drawing of the enclosure"),
        ("OG", "the box with slot, screws and sockets"),
        ("OG_M", "maker's picture"),
        ("FF_SIDE", "the same shell from the side with the seam of the lid"),
        ("FF_END", "the same shell from its short end"),
    ],
    build=[
        "Rounded box with walls that lean in 2.5 degrees, hollow, 2 mm walls.",
        "Cut the slot, the two countersinks and the three socket holes.",
    ],
)
P.part(
    "x2r_lid",
    "JDDX2R: bottom lid",
    "panel",
    dict(w=sh(80.0, "over all"), d=sh(40.0, "over all"), h=sh(3.0, "visible part")),
    dims=dict(
        lip_h=sh(1.5, "rim that goes into the box"),
        screw_x=sh(68.5, "pitch along the box"),
        screw_y=sh(28.5, "pitch across the box"),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="SHELL",
        tol=0.1,
        base="desk",
        solids=[
            dict(inset=LIDB + [[0, 3.0]], w=80.0, d=40.0, r=3.49),
            dict(box=[73.88, 33.88, 1.5], r=1.5, at=[0, 0, 3.0]),
            dict(box=[71.9, 31.9, 4], r=1.0, at=[0, 0, 2.0], cut=True),
            dict(rz=[[0, -1], [2.9, -1], [2.9, 0.1], [1.65, 1.5], [1.65, 6], [0, 6]], at=[-34.25, -14.25, 0], cut=True),
            dict(rz=[[0, -1], [2.9, -1], [2.9, 0.1], [1.65, 1.5], [1.65, 6], [0, 6]], at=[34.25, 14.25, 0], cut=True),
        ],
    ),
    look=dict(type="panel"),
    material="ABS, black",
    colour="#1f1f20",
    finish="fine matt grain",
    detail=["Lies flat on the desk; no feet can be seen in any picture."],
    refs=[
        ("SHELL", "lid with its rim and two screws"),
        ("FF_SIDE", "seam 3 mm above the desk"),
        ("OG", "thin seam at the front left"),
    ],
    build=["Flat lid with a rounded lower edge and a rim that fits into the box.", "Two countersunk holes at opposite corners."],
    unknown=["whether there is a label on it: no picture from below"],
)
P.part(
    "x2r_lid_screw",
    "JDDX2R: screw of the lid",
    "screw",
    dict(
        dia=est(5.6, "head of a #4 countersunk screw, drawn about 5.8 wide", 0.3), h=sh(12.7, "#4 x 1/2 inch self-tapping", 0.3)
    ),
    dims=dict(thread_dia=est(2.84, "a #4 screw", 0.1)),
    profile=dict(kind="solids", c="drw", src="SHELL", tol=0.3, base="tip", solids=screw(5.6, 12.7, thread=2.84, pitch=0.9)),
    look=dict(type="screw", style="phillips countersunk"),
    material="steel",
    colour="#1c1c1e",
    finish="black",
    refs=[("SHELL", "two cover screws, their places and type"), ("FF_SIDE", "the closed box")],
    build=["Countersunk self-tapping screw with a cross recess."],
)
P.part(
    "x2r_fader_screw",
    "JDDX2R: screw of the fader",
    "screw",
    dict(dia=og(5.5, "head", 0.12), h=est(8.0, "through the 2 mm wall into the fader", 2)),
    dims=dict(sunk=og(0.45, "the head lies below the top face", 0.2)),
    profile=dict(kind="solids", c="photo", src="OG", tol=0.15, base="tip", solids=screw(5.5, 8.0)),
    look=dict(type="screw", style="phillips countersunk"),
    material="steel",
    colour="#161617",
    finish="black, a thin bright line on the rim",
    refs=[("OG", "both heads in their seats"), ("OG_M", "maker's picture")],
    build=["Countersunk M3 screw with cross recess, a little sunk."],
    unknown=["length"],
)
P.part(
    "x2r_jack",
    "JDDX2R: 3.5 mm stereo socket",
    "socket",
    dict(dia=og(5.15, "ring that shows in the hole", 0.15), protrude=est(0.1, "its face lies level with the wall", 0.2)),
    dims=dict(bore_dia=og(3.7, "", 0.12), recess_dia=og(5.95, "hole in the wall", 0.15)),
    profile=dict(
        kind="solids",
        c="photo",
        src="OG",
        tol=0.15,
        base="face of the wall, own height points out",
        solids=[
            dict(rz=[[1.85, -3.5], [2.575, -3.5], [2.575, -0.05], [2.45, 0.1], [2.0, 0.1], [1.85, -0.05], [1.85, -3.5]]),
            dict(cyl=[3.7, 0.2], at=[0, 0, -3.5], colour="#060606"),
            dict(box=[6.6, 5.9, 10.5], r=0.2, at=[0, 0.4, -14.0], colour="#111112"),
            dict(cyl=[3.7, 9], at=[0, 0, -10], cut=True),
            dict(box=[0.5, 1.6, 4.0], at=[1.75, 0, -8.5], colour="#c9b27a", metal=True),
        ],
    ),
    look=dict(type="socket", style="jack_3_5"),
    material="black plastic, metal contacts",
    colour="#3a3a3b",
    finish="satin black",
    refs=[("OG", "three sockets from the front"), ("OG_M", "maker's picture"), ("HOOK", "INPUT, AUX, OUTPUT and what goes in")],
    build=["Black ring with a 3.7 mm bore in a 5.95 mm hole; its body lies behind the wall."],
    unknown=["body behind the wall"],
)
P.part(
    "x2r_cap",
    "JDDX2R: fader cap, red",
    "fader_cap",
    dict(
        cap=dict(
            w=og(11.6, "at its foot", 0.15),
            d=og(20.1, "at its foot", 0.2),
            h=og(14.15, "", 0.2),
            color="#d8182d",
            line=True,
            line_color="#f6f4f8",
        )
    ),
    dims=CAPD,
    profile=dict(
        kind="solids",
        c="photo",
        src="OG",
        tol=0.15,
        base="its underside, 2.2 mm above the box",
        solids=cap_solids(11.45, 8.45, 20.1, 19.7, 14.15, "#d8182d", "#f6f4f8", 1.85),
    ),
    look=dict(type="crossfader", style="wedge cap"),
    material="plastic with a soft touch coating",
    colour="#d8182d",
    finish="matt",
    motion=dict(kind="slide", axis="x", travel_mm=pub(45, "OG", "45 mm dual rail fader in the maker's text", 1)),
    same_as="fader_cap",
    refs=[("OG", "largest picture of this cap"), ("OG_M", "maker's picture"), ("BLK", "the same red cap on the black JDDX2RS-A")],
    build=["The same cap as on the JDDX2RS-A, in red."],
)
P.part(
    "x2r_stem",
    "JDDX2R: stem",
    "lever",
    dict(
        w=ph(4.5, "FF_SIDE", "between box and cap", 0.15),
        d=est(1.05, "the same stem as in the JDDX2RS-A", 0.15),
        h=est(13.5, "from inside the box into the cap", 2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="FF_SIDE",
        tol=0.2,
        base="3 mm below the top face",
        solids=[
            dict(
                pts=[
                    [-2.25, 0],
                    [2.25, 0],
                    [2.25, 5.5],
                    [1.85, 6.0],
                    [1.85, 13.2],
                    [1.5, 13.5],
                    [-1.5, 13.5],
                    [-1.85, 13.2],
                    [-1.85, 6.0],
                    [-2.25, 5.5],
                ],
                d=1.05,
                round=0.1,
            )
        ],
    ),
    look=dict(type="lever", style="flat fader stem"),
    material="nickel-plated steel",
    colour="#8b826f",
    finish="bright nickel",
    refs=[("FF_SIDE", "stem between box and cap"), ("OPEN", "the same kind of stem on its own")],
    build=["Flat strip that goes through the slot."],
)
P.part(
    "x2r_fader",
    "JDDX2R: fader inside",
    "other",
    dict(
        w=est(74.0, "has to fit the 74.7 mm inside length", 2),
        d=est(15.0, "as the fader of the JDDX2RS-A", 3),
        h=est(11.0, "as the fader of the JDDX2RS-A", 2),
    ),
    dims=dict(travel=pub(45, "OG", "45 mm dual rail fader", 1)),
    profile=dict(
        kind="solids",
        c="est",
        src=None,
        tol=2,
        base="3.5 mm above the inside of the lid",
        solids=[
            dict(box=[10, 15, 9.5], r=0.4, at=[-32, 0, 1.5], colour=BLACK),
            dict(box=[10, 15, 9.5], r=0.4, at=[32, 0, 1.5], colour=BLACK),
            dict(box=[72, 17, 1.5], at=[0, 0, 0], colour="#1f4a2c"),
            dict(cyl=[2.4, 60], at=[-30, -4.4, 6.5], axis=[1, 0, 0], colour=STEEL, metal=True),
            dict(cyl=[2.4, 60], at=[-30, 4.4, 6.5], axis=[1, 0, 0], colour=STEEL, metal=True),
        ],
    ),
    look=dict(type="other"),
    material="steel rails, plastic blocks, circuit board",
    colour=BLACK,
    finish="as in the JDDX2RS-A",
    detail=["Hidden in the box; only a dark gap with a hint of a rail shows through the slot."],
    refs=[("OG", "dark fader behind the slot"), ("OPEN", "how the maker builds a dual rail fader")],
    build=["Two rails between two blocks; hidden."],
    unknown=["everything: no picture of the open box"],
)
CXB, CYB = U(40), 20.0
P.place("x2r_shell", "x2r.shell", CXB, CYB, 3.0)
P.place("x2r_lid", "x2r.lid", CXB, CYB, 0, parent="x2r.shell")
for n, x, y in (("a", 5.75, 5.75), ("b", 74.25, 34.25)):
    P.place(
        "x2r_lid_screw",
        f"x2r.lid_screw_{n}",
        drw(U(x), "SHELL", "", 0.1),
        drw(y, "SHELL", "", 0.1),
        12.75,
        axis=DOWN,
        parent="x2r.lid",
    )
for n, x in (("left", 7.35), ("right", 72.15)):
    P.place(
        "x2r_fader_screw",
        f"x2r.fader_screw_{n}",
        og(U(x), "", 0.15),
        og(19.0, "", 0.2),
        20 - 0.45 - 8.0,
        axis=UP,
        rot=30,
        parent="x2r.shell",
    )
BCX = 57.5
P.place("x2r_fader", "x2r.fader_body", CXB, og(18.9, "", 0.3), est(4.5, "between lid and sockets", 2), parent="x2r.shell")
P.place("x2r_stem", "x2r.stem", og(U(BCX), "middle of the cap", 0.2), og(18.9, "", 0.2), 17.0, parent="x2r.fader_body")
P.place(
    "x2r_cap",
    "x2r.cap",
    og(U(BCX), "middle of the cap", 0.2),
    og(19.1, "", 0.25),
    og(22.2, "underside of the cap", 0.4),
    parent="x2r.stem",
)
wall = lambda z: round(40.0 - 0.609 * (z - 3.0) / 14.14, 3)
for n, x in JACKS:
    P.place("x2r_jack", f"x2r.jack_{n}", og(U(x), "", 0.15), wall(JZ), og(JZ, "", 0.2), face="front", parent="x2r.shell")

# ---- 6. PRINTING ---------------------------------------------------------------------------------------------------------------------------
INK = "#f4f6f8"
P.text("CUT-IN", [X(-3.95), Y(-8.65), X(4.1), Y(-6.95)], "RED", color=INK, level=0.02)
P.brand(
    [X(-10.2), Y(4.9), X(9.6), Y(14.7)],
    "RED",
    "maker's signature with DESIGNS under it, white (black on the white plate)",
    level=0.02,
)
P.plane(
    "board_below",
    (0, float(D), B - 0.0),
    180,
    (float(W), float(D)),
    "OPEN",
    "underside of the circuit board, seen from below (own x right as seen from above, own y toward the rear)",
)
under = lambda x, y: (round(X(x), 3), round(float(D) - Y(y), 3))  # place on that plane


def board_text(words, x, y, size, turn=0, line=0.13, long=None):
    """letters of the board print as strokes. x, y = where the word starts (foot of its first letter), frame of the fader; read from below, rear edge up:
    right is -x, down is +y. turn: degrees, clockwise as read"""
    strokes, _ = silk(words, size, long)
    a, out = math.radians(turn), []
    for x0, y0, x1, y1 in strokes:
        q = []
        for u, v in ((x0, y0), (x1, y1)):
            r, s = u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a)
            q += under(x - r, y + s)
        out.append(q)
    P.print(
        "printed_lines",
        None,
        "OPEN",
        on="board_below",
        uv=[
            round(min(min(q[0], q[2]) for q in out), 2),
            round(min(min(q[1], q[3]) for q in out), 2),
            round(max(max(q[0], q[2]) for q in out), 2),
            round(max(max(q[1], q[3]) for q in out), 2),
        ],
        points_uv=out,
        line_mm=line,
        color=WHITE,
        text=words,
        size_mm=size,
    )


for words, y, long in (
    ("JESSE DEAN DESIGNS", 4.16, 11.2),
    ("JDDX2RS-A CONTACTLESS V2.0", 5.41, 16.5),
    ("36MM FADER", 6.62, 6.75),
    ("SOCAL 2018", 7.82, 6.4),
):
    board_text(words, -11.29, y, 0.87, long=long)
for words, x, y, t in (
    ("R13", 13.95, -12.75, -90),
    ("L1", 8.15, -11.2, -90),
    ("R10", 4.75, -6.9, -90),
    ("R8", 3.25, -7.15, -90),
    ("R9", -2.9, -7.15, -90),
    ("R1", -4.3, -7.15, -90),
    ("PT-S", -7.7, -8.25, 0),
    ("2CH", -12.55, -8.25, 0),
    ("R3", -15.85, -5.02, 0),
    ("R2", -15.85, -2.95, 0),
    ("C2", 9.8, -3.75, 0),
    ("C3", 3.45, -4.4, 0),
    ("R15", 0.7, -2.75, -90),
    ("R11", -0.65, -2.75, -90),
    ("C4", -3.05, -3.7, 0),
    ("C5", -9.2, -4.4, 0),
    ("H2", -13.25, -1.35, 0),
    ("T1", 6.6, 1.3, 0),
    ("T2", -6.5, 1.3, 0),
    ("H1", 14.1, 3.1, 0),
    ("R5", 12.45, 3.9, 0),
    ("R4", 12.45, 6.3, 0),
    ("R7", 6.65, 4.6, -90),
    ("R6", -6.55, 5.5, -90),
    ("C1", -8.05, 5.45, 0),
    ("IC1", 0.6, 7.8, 0),
    ("H2", 19.6, 7.3, 0),
    ("H1", 16.95, 7.3, 0),
):
    board_text(words, x, y, 1.0, t, 0.15)
P.print(
    "printed_frame", None, "OPEN", on="board_below", uv=[*under(-14.73, -9.67), *under(-8.71, -12.3)], line_mm=0.2, color=WHITE
)
P.brand(None, "OPEN", "skull with two crossed tonearms", on="board_below", uv=[*under(16.0, 2.2), *under(21.8, -3.9)])
P.plane("box_top", (U(0), 0, 20.0), 0, (80.0, 40.0), "OG", "top of the JDDX2R box")
P.plane("box_front", (U(0), wall(20.0), 20.0), 90 - 2.47, (80.0, 20.0), "OG", "front wall of the JDDX2R box")
P.text("JDDX2R", None, "OG", on="box_top", uv=[3.5, 33.2, 19.95, 36.3], color="#e8eef4")
P.brand(None, "OG", "skull with two crossed tonearms, light grey", on="box_top", uv=[66.9, 3.0, 77.2, 13.6])
for words, x0, x1, z0, z1 in (
    ("INPUT", 15.05, 25.45, 11.12, 13.75),
    ("AUX", 42.75, 50.0, 11.0, 13.6),
    ("OUTPUT", 55.15, 69.5, 10.95, 13.6),
):
    P.text(words, None, "OG", on="box_front", uv=[x0, 20 - z1, x1, 20 - z0], color="#dfe3e6")

# ---- 7. PROOF AND WORDS ----------------------------------------------------------------------------------------------------------------------
P.materials = [
    dict(part="face plate", material="FR4 fiberglass with solder mask", finish="gloss", color=RED_M, src="HERO"),
    dict(part="ring with arms", material="aluminium", finish="tumbled, matt", color=ALU, src="RED"),
    dict(part="JDDX2R shell", material="ABS", finish="fine grain", color="#1f1f20", src="OG"),
]
P.specs = dict(
    power="3.3 V from the turntable (yellow wire)",
    fader="dual rail, contactless (two magnetic sensors), cuts at both ends, cut-in set with two trimmers",
    cap_travel_mm=ph(20.7, "RED+HERO", "", 0.3),
)
P.io = [
    dict(panel="underside", what="4-pin JST PH 2.0 mm header for the plug of the PT01 Scratch", count=1),
    dict(panel="JDDX2R front", what="3.5 mm stereo sockets INPUT, AUX, OUTPUT", count=3),
]
P.check("trimmer, width", 6.57, 6.60, "BOURNS", 1.0)
P.check("trimmer, height above the board", 4.85, 4.88, "BOURNS", 1.5)
P.check("trimmer pins, first to third", 4.97, 5.08, "BOURNS", 2.5)
P.check("connector, first to last pin", 5.85, 6.0, "JST", 3.0)
P.check("JDDX2R shell, depth on the photo with the width set to 80", 40.35, 40.0, "SHELL", 1.0)
P.check("JDDX2R shell, height on the photo with the width set to 80", 20.16, 20.0, "SHELL", 1.0)
P.gaps = [
    "First version, still being refined.",
    "No picture straight from the right end: the maker and the shops show the fader from above, from the front, from below and at an angle only; looked for pictures on the maker's shop, Rock and Soul, Elevator, World of Stereo, Turntable Lab, Portablist, DJcity, Amazon, eBay and Reverb pictures and 17 shops with fetch.py search.",
    "Published outer size of the fader or the box: none found. The size in our list (100 x 60 x 30) fits neither.",
    "No feet on either unit.",
    "Underside and inside of the JDDX2R box: no picture.",
]
P.brief = dict(
    summary="JDDX2RS-A: a small contactless crossfader on a red circuit board, two steel rails between black blocks, a grey metal ring on top and a round coloured fiberglass plate with a slot; it replaces the scratch switch of the Numark PT01 Scratch. Beside it the JDDX2R, a small black plastic box with the same kind of fader, a red cap and three 3.5 mm sockets.",
    start_from="nothing: every shape is described here",
    new_shapes=["bracket", "face_plate", "carriage", "board", "x2r_shell"],
)
P.extra["units"] = [
    dict(
        id="jddx2rs_a",
        name="JDDX2RS-A, fader for the Numark PT01 Scratch",
        pieces=[k for k in P.parts if not k.startswith("x2r_")],
        x0=0,
        y0=0,
        w=float(W),
        d=float(D),
        h=H,
    ),
    dict(
        id="jddx2r",
        name="JDDX2R Portable Fader",
        pieces=[k for k in P.parts if k.startswith("x2r_")],
        x0=BX,
        y0=0,
        w=80.0,
        d=40.0,
        h=20.0,
    ),
]
P.extra["versions"] = [
    dict(name="JDDX2RS-A red (JDDX2RS-AR)", colours="red plate, white print, black cap", differs_in="shown here"),
    dict(name="JDDX2RS-A black (JDDX2RS-ABK)", colours="black plate, white print, red cap", differs_in="colours only"),
    dict(name="JDDX2RS-A white (JDDX2RS-AWT)", colours="white plate, black print, black cap", differs_in="colours only"),
    dict(name="JDDX2RS-A limited", colours="blue or purple plate, silver cap", differs_in="colours only"),
]
P.play = [
    "Fader: slides 20.7 mm left and right; the sound is off in the last bit at both ends and on in between.",
    "CUT-IN trimmers: a small screwdriver through the two holes sets how soon each end opens.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
