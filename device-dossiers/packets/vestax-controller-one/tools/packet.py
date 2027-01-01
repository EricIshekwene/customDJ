"""Vestax Controller One packet.  Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Plan: the line drawing on page 9 of the maker's manual.  The page shows only its front part, but the whole outline (376.0 x 480.0 mm) is in the file.
Heights, arm and panel place: four photos of one used unit, solved together (mean error 0.4 to 0.7 picture points).
Arm, platter and feet are those of the PDX-3000, turned a quarter: same distances between arm, platter and rest."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from quick import borrow, see

ID = "vestax-controller-one"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
f2 = lambda v: round(float(v), 2)
# ==== 1. SOURCES
M = "manual/ve-controller-one-manual-pdf.pdf"
P.source(
    "M9",
    M,
    page=9,
    title="Controller One owner's manual p.9: front part, control panel and rear as line drawings; the outline runs on past the visible part",
    tag="drw",
    tol=0.3,
)
for k, n, t in (
    ("M5", 5, "platter and balance weight"),
    ("M6", 6, "headshell (option) and slipmat"),
    ("M7", 7, "needle pressure bar"),
    ("M8", 8, "arm height gauge and its screw"),
    ("M12", 12, "panel keys explained"),
):
    P.source(k, M, page=n, title=f"Controller One owner's manual p.{n}: {t}")
P.source("GK", url="https://gakkidou.co.jp/products/51c44-6/", title="Used unit: 376 W x 160 H x 480 D mm, 10 kg", kind="page")
P.source("CDM", "photo/cdm_CONTROLLERONE.jpg", title="Maker's sheet of 2005: 100 mm fader in 16 steps, panel and keys")
P.source(
    "CDMP",
    url="https://cdm.link/2005/10/21/vestax-controller-one-turntable-as-musical-instrument/",
    title="News of October 2005",
    kind="page",
)
for k, n, t in (
    ("A", "376", "from the front left above"),
    ("B", "377", "from the rear right above, panel lit"),
    ("C", "378", "arm from above"),
    ("D", "379", "panel from above, lit"),
    ("E", "380", "platter without mat, from above"),
):
    P.source(k, f"photo/co_2018041100{n}.jpg", title=f"Real used unit, {t}", tag="photo", tol=1)
for n, t in (
    ("1", "setting up the arm"),
    ("1b", "fixing the platter"),
    ("2", "whole unit from the front"),
    ("3", "rear in three parts"),
    ("4", "start keys"),
    ("5", "front left corner"),
    ("6", "panel lit"),
    ("7", "pitch fader"),
    ("8", "jog dial"),
    ("9", "lever and mode keys"),
    ("10", "PEDAL-MIDI key"),
):
    P.source("G" + n, f"photo/ageofaudio_{n}.png", title=f"Real unit, {t}", tag="photo", tol=1)
P.source("OT", "photo/otaiweb_p1877.jpg", title="Dark red one, whole unit at an angle", tag="photo", tol=1)
for k, f, t in (
    ("GF", "photo/ageofaudio_dj-fresella-_control-one.png", "in use"),
    ("AFZ", "photo/audiofanzine_vestax-controller-one-51764.jpg", "small picture from straight above"),
    ("WO", "photo/pcdn_dj-woody-vestax-controller-one.jpg", "in use beside a mixer, from above"),
    ("TU", "photo/tumblr_tumblr_mebn6hVnxV1qi3050.jpg", "small picture"),
):
    P.source(k, f, title="Controller One, " + t, tag="photo", tol=2)
borrow(
    P,
    "vestax-pdx-3000",
    "PDX-3000",
    [
        "strobe_platter",
        "platter_bolt",
        "slip_mat",
        "spindle",
        "foot_ring",
        "foot_bell",
        "foot_pad",
        "arm_plate",
        "arm_plate_screw",
        "cone_base",
        "base_screw",
        "side_screw",
        "hub",
        "gauge",
        "height_bolt",
        "gimbal_block",
        "gimbal_screw",
        "arm_neck",
        "arm_tube",
        "rear_shaft",
        "locking_nut",
        "rest_post",
        "rest_saddle",
        "arm_clamp",
        "panel_screw",
        "rca_r",
        "rca_l",
        "midi_din",
        "cord_bush",
        "mains_cord",
    ],
    "PDX",
)
FU = {o["n"]: o for o in json.load(open(f"{P.raw}/work/full.json"))}
dt = lambda v, how="read on the drawing", tol=0.3: drw(f2(v), "M9", how, tol)
ph = lambda v, src="A+B", how="four photos solved together", tol=0.8: photo(f2(v), src, how, tol)
es = est
WHT, SIL, BLK, GLO = "#ececec", "#c6c8cb", "#0d0d0f", "gloss black lacquer, mirrors everything"
# ==== 2. WHAT IT IS
DESK = 97.0  # the lower fields (front keys, panel) above the desk
UP = 7.4  # platter and arm field above them
W, D, H = pub(376, "GK"), pub(480, "GK"), ph(DESK, "A+B", "foot edge on both photos; the lower key fields", 3)
CX, CY = 188.0, 240.0
PX, PY = 79.3, 85.7
TX, TY = 188.0, 271.65
P.identity = dict(
    brand="Vestax",
    model="Controller One",
    maker="Vestax Corporation",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2005, "CDMP", "shown in October 2005"),
    status="discontinued",
    naming='Show as "in the style of a turntable with note keys"; never as the maker\'s product.',
    colours=["gloss black", "dark red"],
)
P.body(
    W,
    D,
    H,
    ph(49, "A+B", "lower edge of the case", 3),
    corner_r=dt(17, "corner", 1),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(160, "GK", "state of the arm is not said"), weight_kg=pub(10, "GK")),
    feet=dict(count=4, dia_mm=None, centres_mm=None),
    engine=dict(body_color=BLK, face_color=BLK, top_color=BLK, legend_color=WHT, top_roughness=0.12, top_metalness=0.1),
)
P.materials = [
    dict(part="case", material="moulded plastic (est)", finish=GLO, color=BLK, src="G2"),
    dict(
        part="control panel",
        material="printed plate (est)",
        finish="satin to gloss black, displays shine through it",
        color="#111113",
        src="G6",
    ),
    dict(
        part="platter", material="cast aluminium", finish="black, silver top edge, bright strobe slots", color="#18181a", src="E"
    ),
    dict(part="arm", material="aluminium", finish="satin silver, base polished", color=SIL, src="C"),
]
P.specs = dict(
    motor="direct drive, quartz",
    speeds=["33 1/3", "45"],
    pitch_range="+-8, 10 or 60 %",
    fader="100 mm, 16 note steps",
    notes="8 keys play a scale from a record with one C tone",
    weight_kg=10,
    arm="straight, 9 mm height range, 0 to 5 g spring pressure",
)
P.io = [
    dict(panel="rear", what="OUTPUT RCA", count=2),
    dict(panel="rear", what="LINE / PHONO switch", count=1),
    dict(panel="rear", what="MIDI IN", count=1),
    dict(panel="rear", what="POWER switch", count=1),
    dict(panel="rear", what="mains cord, fixed", count=1),
]
P.check("depth of the whole outline in the drawing when its width is 376", 480.0, 480, "GK", 0.1)
P.check("fader scale on the panel drawing at the scale the photos give", 100.1, 100, "CDM", 0.5)
P.check("distance of the two RCA sockets on the rear drawing (PDX-3000: 14.0)", 14.0, 14.0, "M9", 0.1)
P.check("distance from arm to platter middle on the photos against the PDX-3000", 215.4, 215.0, "A+B", 1.5)
# ==== 3. CASE
OUT = [[f2(x - CX), f2(y - CY)] for x, y in FU[448]["segs"][0]]
OUT = [p for i, p in enumerate(OUT) if i == 0 or math.dist(p, OUT[i - 1]) > 0.8]
if math.dist(OUT[0], OUT[-1]) < 0.8:
    OUT.pop()
foot = [[x, y] for x, y in FU[450]["segs"][0]]
k0 = min(
    range(len(foot)), key=lambda i: math.hypot(foot[i][0] - 172.5, foot[i][1] - 30) if foot[i][0] > 165 else 1e9
)  # a point on the step beside the panel
ring = foot[k0:] + foot[:k0]
if min(q[1] for q in ring[1:6]) < ring[0][1] - 0.5:
    ring = ring[::-1]
PLAT = [[172.5, -16]]
for x, y in ring:  # the step only; the raised field runs out over the rear and left edge, where there is none
    if x < 9 and len(PLAT) > 30:
        break
    if x < 9 or y < 20:
        continue
    if y > 466:
        continue
    e = min(1, max(0, (y - 440) / 22))
    e = 7 * e * e * (3 - 2 * e)
    q = [x + (e if x > 188 else -e), y]
    if y > 460 and len(PLAT) > 1 and PLAT[-1][1] < 499 and x < 188 and not any(v[1] > 499 for v in PLAT):
        PLAT += [[PLAT[-1][0], 500], [q[0], 500]]
    if math.dist(q, PLAT[-1]) > 0.8:
        PLAT.append(q)
PLAT += [[-16, PLAT[-1][1] - 50], [-16, -16]]
PLAT = [[f2(x - CX), f2(y - CY)] for x, y in PLAT]
Z0 = 49.0
u = lambda z: f2(DESK + z - Z0)  # piece height from the height over the lower fields
roll = lambda top: [
    [0, f2(top - 7.0)],
    [0.5, f2(top - 4.6)],
    [1.5, f2(top - 2.9)],
    [3.2, f2(top - 1.35)],
    [5.5, f2(top - 0.4)],
    [8.0, top],
]
S_ = [[-0.5, -30], [0, 0], [1.6, 0.5], [3.6, 1.9], [6.0, 4.6], [7.8, 6.4], [9.2, 7.15], [10.4, UP], [10.5, 12]]
sol = [
    dict(xy=OUT, inset=[[2, u(-30)]] + [[a, u(z)] for a, z in roll(UP)], within=dict(xy=PLAT, inset=[[a, u(z)] for a, z in S_])),
    dict(
        side=[
            [452 - CY, u(UP)],
            [472 - CY, u(0.5)],
            [474.5 - CY, u(-0.42)],
            [476.8 - CY, u(-1.37)],
            [478.5 - CY, u(-2.92)],
            [479.5 - CY, u(-4.65)],
            [480.1 - CY, u(-7.3)],
            [520 - CY, u(-7.3)],
            [520 - CY, u(40)],
            [452 - CY, u(40)],
        ],
        w=150,
        cut=True,
    ),
    dict(xy=OUT, inset=[[5.0, 0], [1.2, 9.6], [1.2, 10.2], [0, 10.2]] + [[a, u(z)] for a, z in roll(0)]),
    dict(
        rz=[[0, u(0.9)], [166.4, u(0.9)], [166.4, u(UP - 1)], [167.2, u(UP)], [167.2, u(30)], [0, u(30)]],
        at=[0, f2(TY - CY), 0],
        cut=True,
    ),
    dict(
        rz=[[0, u(-0.1)], [59.0, u(-0.1)], [59.4, u(1.6)], [62.0, u(5.4)], [63.9, u(UP)], [64.2, u(30)], [0, u(30)]],
        at=[f2(PX - CX), f2(PY - CY), 0],
        cut=True,
    ),
    dict(box=[184, 8, 25], at=[f2(226 - CX), -236.9, u(-31.8)], cut=True),
]
P.part(
    "case",
    "Case",
    "chassis",
    dict(w=W, d=D, h=ph(UP + DESK - Z0, "A+B", "from its lower edge to the platter field", 2)),
    dims=dict(
        step_h=ph(UP, "A+B", "platter field over the key fields", 0.5),
        step_w=dt(10.4, "width of the slope"),
        edge_r=dt(8, "rounded upper edge"),
        well_dia=dt(332.8, "round the platter"),
        arm_dish_dia=ph(127.8, "C", "rim of the dish", 1.5),
    ),
    look=dict(type="chassis"),
    profile=dict(kind="solids", solids=sol, base="lower edge, 49 above the desk", c="drw", src="M9", tol=0.5),
    material="moulded plastic (est)",
    colour=BLK,
    finish=GLO,
    refs=[
        ("M9", "outline and both lines of the step"),
        ("A", "from the front"),
        ("B", "from the rear"),
        ("G2", "front"),
        ("G5", "corner, seam low on the wall"),
        ("G3", "rear recess"),
    ],
    build=[
        "Loft the outline up with a rounded edge; the platter and arm field stands 7.4 higher with an S-shaped slope 10 wide.",
        "The front middle slopes down to the front edge and carries the names.",
        "Cut the platter well, the arm dish and the rear recess.",
    ],
)
pan = next(
    o for o in json.load(open(f"{P.raw}/work/paths.json")) if abs(o["box"][0] - 126.7) < 0.2 and abs(o["box"][2] - 444.36) < 0.2
)["segs"][0]
G = 0.5986
X0, Y0 = 173.67, 11.35
pn = lambda x, y: (X0 + (x - 126.7) * G, Y0 + (y - 386.17) * G)
pxl = lambda X, Y: pn(X * 72 / 170, Y * 72 / 170)
MX, MY = X0 + 95.1, Y0 + 77.05
PAN = []
for q in ([f2(a - MX), f2(b - MY)] for a, b in (pn(x, y) for x, y in pan)):
    if not PAN or math.dist(q, PAN[-1]) > 0.7:
        PAN.append(q)
if math.dist(PAN[0], PAN[-1]) < 0.7:
    PAN.pop()
P.part(
    "panel",
    "Control panel",
    "panel",
    dict(w=dt(190.2, "outline"), d=dt(154.1, "outline"), h=es(1.5, "level with the field round it", 0.6)),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[dict(xy=PAN, inset=[[0, 0], [0, 1.45], [0.25, 1.6]])],
        base="1.5 under the field",
        c="drw",
        src="M9",
        tol=0.4,
    ),
    material="printed plate (est)",
    colour="#121214",
    finish="satin to gloss black",
    refs=[("M9", "outline"), ("D", "look"), ("B", "place")],
    build=["Flat plate with a fine gap round it."],
)
SP = [[f2(x - 70), f2(y - 380)] for x, y in FU[455]["segs"][0]]
SP = [p for i, p in enumerate(SP) if i == 0 or math.dist(p, SP[i - 1]) > 0.7]
SP = SP[:-1] if math.dist(SP[0], SP[-1]) < 0.8 else SP
P.part(
    "key_strip",
    "Strip of the eight note keys",
    "panel",
    dict(w=dt(129.1, "outline"), d=dt(135.2, "outline"), h=es(1.2, "nearly level", 0.5)),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[dict(xy=SP, inset=[[0, 0], [0, 1.1], [0.2, 1.25]])],
        base="1 under the platter field",
        c="drw",
        src="M9",
        tol=0.4,
    ),
    material="plastic",
    colour="#1a1b1d",
    finish="satin black, duller than the case",
    refs=[("M9", "outline"), ("G5", "look and gap")],
    build=["Flat curved strip with a fine gap round it."],
)


# ==== 4. PIECES
def key(id, name, a, h, refs):
    P.part(
        id,
        name,
        "button",
        dict(dia=dt(a, "circle"), h=ph(h, "A+B", "key middles on the photos", 0.5)),
        dims=dict(opening_dia=dt(a + 1.0, "hole", 0.4)),
        look=dict(type="button", style="round metal", hole_dia=f2(a + 1)),
        profile=dict(
            kind="solids",
            solids=[dict(rz=[[0, 0], [f2(a / 2 + 0.5), 0], [f2(a / 2 + 0.5), 0.12], [0, 0.12]], colour="#050506")]
            + [
                dict(
                    rz=[
                        [0, 0],
                        [f2(a / 2), 0],
                        [f2(a / 2), f2(h * 0.62)],
                        [f2(a / 2 * 0.97), f2(h * 0.74)],
                        [f2(a / 2 * 0.8), f2(h * 0.88)],
                        [f2(a / 2 * 0.45), f2(h * 0.97)],
                        [0, h],
                    ]
                )
            ],
            base="field",
            c="drw",
            src="M9",
            tol=0.3,
        ),
        material="plastic, silver paint",
        colour="#d2d4d6",
        finish="satin silver, slightly domed",
        motion=dict(kind="press", travel_mm=0.8),
        refs=refs,
        build=["Low round key with a soft dome in a dark gap."],
    )


key("key_note", "Small round key", 10.1, 2.3, [("M9", "eight on the strip"), ("G5", "close")])
key("key_pan", "Small round panel key", 11.0, 2.5, [("M9", "panel"), ("G7", "close")])
key("key_mid", "Round key", 16.0, 3.0, [("M9", "front and panel"), ("G4", "close"), ("G9", "panel")])
key("key_start", "START/STOP key", 27.0, 3.8, [("M9", "circle"), ("G4", "close")])
P.part(
    "led_red",
    "Red lamp",
    "led",
    dict(dia=dt(4.5, "circle"), h=ph(1.2, "G4", "round head", 0.4)),
    look=dict(type="led", color="#d01018"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.25, 0], [2.0, 0.6], [1.2, 1.05], [0, 1.2]], glow=0.5)],
        base="field",
        c="drw",
        src="M9",
        tol=0.3,
    ),
    material="clear red plastic",
    colour="#c01018",
    finish="clear",
    light=dict(colour="#ff1a22"),
    refs=[("M9", "six on the front fields"), ("G4", "close"), ("G5", "close")],
    build=["Small dome."],
)


def dot(id, name, c, glow, refs):
    P.part(
        id,
        name,
        "led",
        dict(dia=dt(3.2, "circle"), h=es(0.05, "behind the panel", 0.05)),
        look=dict(type="led", color=c),
        profile=dict(
            kind="solids",
            solids=[dict(dict(cyl=[3.2, 0.05]), **(dict(glow=glow) if glow else {}))],
            base="panel",
            c="drw",
            src="M9",
            tol=0.5,
        ),
        material="light window",
        colour=c,
        finish="flat",
        light=dict(colour="#ff3030"),
        refs=refs,
        build=["Flat spot level with the panel."],
    )


dot("dot_off", "Light window, off", "#8b8d90", 0, [("M9", "rings"), ("G7", "grey when off")])
dot("dot_on", "Light window, lit", "#ff3434", 1.0, [("D", "lit"), ("G9", "lit")])
SEG = dict(C="deg", d="bcdeg", E="adefg", F="aefg", G="acdef", A="abcefg", b="cdefg", c="deg")
SEG["0"] = "abcdef"


def seven(ch, w, h, t, x0=0.0):
    s, o = math.tan(math.radians(8)), []
    w2, h2 = w / 2 - t / 2, h / 2 - t / 2
    at = dict(
        a=(0, -h2, 1), g=(0, 0, 1), d=(0, h2, 1), f=(-w2, -h2 / 2, 0), b=(w2, -h2 / 2, 0), e=(-w2, h2 / 2, 0), c=(w2, h2 / 2, 0)
    )
    for k in SEG[ch]:
        x, y, lie = at[k]
        o.append(
            dict(
                box=[f2(w - 1.5 * t), t, 0.05] if lie else [t, f2(h / 2 - 1.1 * t), 0.05],
                at=[f2(x0 + x - y * s), f2(y), 0.03],
                colour="#ff2a2a",
                glow=1.0,
                **({} if lie else dict(turn=8)),
            )
        )
    return o


for i, ch in enumerate("CdEFGAbc"):
    P.part(
        f"digit_{i + 1}",
        f"Note display, {ch}",
        "display",
        dict(w=dt(8.1, "window"), d=dt(11.9, "window"), h=es(0.05, "behind the panel", 0.05)),
        look=dict(type="display", text=ch),
        profile=dict(
            kind="solids",
            solids=[dict(box=[8.1, 11.9, 0.03], colour="#0c0a0b")] + seven(ch, 4.9, 8.0, 0.9),
            base="panel",
            c="drw",
            src="M9",
            tol=0.4,
        ),
        material="display behind tinted plate",
        colour="#0c0a0b",
        finish="gloss",
        light=dict(colour="#ff2a2a"),
        refs=[("M9", "window and digit"), ("G7", "letters of the scale"), ("D", "lit")],
        build=["Dark window with one letter of seven bars."],
    )
P.part(
    "display_bpm",
    "Pitch display",
    "display",
    dict(w=dt(28.4, "window"), d=dt(11.9, "window"), h=es(0.05, "behind the panel", 0.05)),
    look=dict(type="display", text="00.0"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[28.4, 11.9, 0.03], colour="#0c0a0b")]
        + sum((seven("0", 6.1, 10.1, 1.1, x) for x in (-10.2, 0, 10.2)), [])
        + [dict(cyl=[1.1, 0.05], at=[4.0, 4.6, 0.03], colour="#ff2a2a", glow=1.0)],
        base="panel",
        c="drw",
        src="M9",
        tol=0.4,
    ),
    material="display behind tinted plate",
    colour="#0c0a0b",
    finish="gloss",
    light=dict(colour="#ff2a2a"),
    refs=[("M9", "window"), ("G6", "shows 00.0"), ("D", "lit")],
    build=["Dark window with three red digits."],
)
fl = [
    dict(box=[0.9, 0.9, 9.0], at=[f2(5.2 * math.cos(math.radians(a))), f2(5.2 * math.sin(math.radians(a))), 9.2], turn=a)
    for a in range(0, 360, 30)
]
P.part(
    "jog_knob",
    "Jog dial, turns without end and can be pushed",
    "encoder",
    dict(dia=dt(11.0, "circle"), h=ph(19.0, "B", "top of the knob", 1), top_dia=dt(7.0, "circle")),
    dims=dict(ring_dia=dt(13.4, "circle round it")),
    look=dict(type="knob", style="ribbed", cap_color=SIL, body_color="#151517", pointer_color="#ffffff"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [5.9, 0], [5.9, 1.0], [5.3, 1.4], [5.3, 7.6], [0, 7.6]], colour="#131315"),
            dict(
                rz=[[0, 7.6], [5.5, 7.6], [5.5, 8.4], [5.1, 8.6], [4.8, 16.4], [4.2, 18.0], [3.2, 18.8], [0, 19.0]],
                colour="#b9bcc0",
                metal=True,
            ),
        ]
        + [dict(s, colour="#c4c7ca", metal=True) for s in fl]
        + [dict(box=[0.8, 3.4, 0.5], at=[0, -2.6, 18.65], colour="#ffffff")],
        base="panel",
        c="drw",
        src="M9",
        tol=0.6,
    ),
    material="plastic, silver cap",
    colour="#b9bcc0",
    finish="satin silver, ribbed; black foot",
    motion=dict(kind="rotate"),
    refs=[("M9", "circles"), ("G8", "close"), ("B", "height")],
    build=["Ribbed silver cap on a black foot."],
)
P.part(
    "tune_knob",
    "TUNE knob",
    "knob",
    dict(dia=dt(6.6, "circle"), h=ph(10.0, "B", "top of the knob", 0.8)),
    look=dict(type="knob", style="smooth", cap_color="#141416", body_color="#141416", pointer_color="#f0f0f0"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.3, 0], [3.3, 0.2], [2.9, 0.4], [2.7, 9.4], [2.3, 10.0], [0, 10.0]]),
            dict(box=[0.5, 2.0, 0.2], at=[0, -1.5, 9.85], colour="#dddddd"),
        ],
        base="panel",
        c="drw",
        src="M9",
        tol=0.5,
    ),
    material="plastic",
    colour="#141416",
    finish="satin black",
    motion=dict(kind="rotate", sweep_deg=280),
    refs=[("M9", "circle"), ("G7", "beside the fader"), ("B", "height")],
    build=["Thin plain stick."],
)
CAPS = [
    [-8.5, 1.0],
    [8.5, 1.0],
    [8.4, 2.6],
    [6.6, 4.6],
    [5.3, 7.6],
    [4.7, 12.6],
    [4.2, 13.2],
    [-4.2, 13.2],
    [-4.7, 12.6],
    [-5.3, 7.6],
    [-6.6, 4.6],
    [-8.4, 2.6],
]
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=dt(17.2, "outline"),
            d=dt(17.0, "outline, along the fader"),
            h=ph(13.2, "B", "over the panel", 1.2),
            color="#c3c5c8",
            finish="satin silver",
            line=True,
            line_color="#ffffff",
        )
    ),
    look=dict(type="channel_fader", style="tall", cap_color="#c3c5c8"),
    profile=dict(
        kind="solids",
        solids=[
            dict(side=CAPS, w=17.2),
            dict(side=[[-0.75, 1.0], [0.75, 1.0], [0.75, 13.28], [-0.75, 13.28]], w=17.3, colour="#f6f6f6"),
            dict(side=[[-1.35, 1.0], [-0.75, 1.0], [-0.75, 13.26], [-1.35, 13.26]], w=17.26, colour="#17171a"),
            dict(box=[1.4, 5.0, 5], at=[0, 0, -3.5], colour="#9a9b9d"),
        ],
        base="panel",
        c="drw",
        src="M9",
        tol=0.7,
    ),
    material="plastic, silver",
    colour="#c3c5c8",
    finish="satin silver, white and black middle line",
    motion=dict(kind="slide", axis="x", travel_mm=100),
    refs=[("M9", "outline"), ("G7", "shape from the front"), ("D", "from above"), ("B", "height")],
    build=["Saddle with hollow sides and a narrow ridge."],
)
P.part(
    "fader_slot",
    "Slot of the pitch fader",
    "fader_slot",
    dict(w=dt(106.3, "outline"), d=dt(3.3, "outline"), h=es(0.06, "dark opening", 0.05)),
    look=dict(type="fader_slot"),
    profile=dict(kind="solids", solids=[dict(box=[106.3, 3.3, 0.06])], base="panel", c="drw", src="M9", tol=0.3),
    material="opening",
    colour="#020203",
    finish="dark",
    refs=[("M9", "outline"), ("G7", "look")],
    build=["Cut it open, or lay a black strip."],
)
P.part(
    "slot_screw",
    "Black screw of the fader",
    "screw",
    dict(dia=dt(4.9, "circle"), h=es(0.5, "flat head", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.45, 0], [2.2, 0.35], [0, 0.5]])]
        + [dict(box=b, at=[0, 0, 0.46], colour="#000000") for b in ([2.8, 0.6, 0.08], [0.6, 2.8, 0.08])],
        base="panel",
        c="drw",
        src="M9",
        tol=0.3,
    ),
    material="steel",
    colour="#1b1b1e",
    finish="black",
    refs=[("M9", "circles"), ("G7", "cross"), ("G8", "close")],
    build=["Flat head with a cross."],
)


def lever(id, pts, bx, by, hx, hy, lean):
    q = [[f2(a - bx), f2(b - by)] for a, b in pts]
    q = [p for i, p in enumerate(q) if i == 0 or math.dist(p, q[i - 1]) > 0.25]
    q = q[:-1] if math.dist(q[0], q[-1]) < 0.3 else q
    P.part(
        id,
        "PITCH BEND lever",
        "lever",
        dict(dia=dt(4.0, "circle", 0.8), h=ph(13.0, "A+B", "top of the lever", 1)),
        dims=dict(slot_len=dt(20.4, "opening", 0.6), slot_w=dt(4.9, "opening", 0.5)),
        look=dict(type="switch", style="toggle", positions=3),
        profile=dict(
            kind="solids",
            solids=[
                dict(xy=q, h=0.06, colour="#020203"),
                dict(rz=[[0, -1], [1.3, -1], [1.6, 11.5], [1.3, 12.6], [0, 13.0]], colour="#c9cbce", metal=True),
            ],
            base="field",
            c="drw",
            src="M9",
            tol=0.5,
        ),
        material="steel, slot open",
        colour="#c9cbce",
        finish="polished",
        motion=dict(kind="rocker", note="springs back to the middle; moves along its slot from # to b"),
        refs=[("M9", "slot and lever"), ("G5", "front one"), ("G9", "panel one")],
        build=["Thin round stick in a slanted slot."],
    )


lp = FU[453]["segs"][0]
LX, LY = (136.8 - 110.731) * 1.07198, (213.82 + 162.631) * 1.07198
lever("lever_front", lp, LX, LY, 0, 0, 0)
paths = json.load(open(f"{P.raw}/work/paths.json"))
L2X, L2Y = pn(319.61, 536.63)
lq = [
    o
    for o in paths
    if 14 < (o["box"][2] - o["box"][0]) < 40
    and abs((o["box"][0] + o["box"][2]) / 2 - 319.6) < 2.5
    and abs((o["box"][1] + o["box"][3]) / 2 - 536.6) < 2.5
]
lever("lever_panel", [pn(x, y) for x, y in lq[0]["segs"][0]], L2X, L2Y, 0, 0, 0)
P.part(
    "foot_stem",
    "Post between foot and case",
    "foot",
    dict(dia=es(30, "hidden in the shade", 6), h=ph(21, "A+B", "from the foot to the case floor", 4)),
    look=dict(type="foot"),
    material="plastic (est)",
    colour="#0c0c0d",
    finish="satin black",
    refs=[("A", "dark gap over the front left foot"), ("G5", "same")],
    build=["Plain cylinder."],
)
# arm pieces of its own
P.part(
    "weight",
    "Balance weight",
    "other",
    dict(dia=ph(25.0, "C", "sides", 0.8), h=ph(30.3, "C", "length", 0.8)),
    look=dict(type="other", style="cylinder"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[6.2, 0], [11.9, 0], [12.5, 0.6], [12.5, 26.6], [10.0, 30.3], [6.2, 30.3], [6.2, 0]])],
        base="front end; runs to the rear",
        c="photo",
        src="C+A",
        tol=1,
    ),
    material="aluminium or brass, plated",
    colour="#c3c5c8",
    finish="satin silver",
    motion=dict(kind="screw", note="turn to move along the shaft"),
    refs=[("C", "from above"), ("A", "from the front"), ("M5", "how it goes on")],
    build=["Plain cylinder with a bevelled rear end."],
)
P.part(
    "weight_gap",
    "Dark ring in front of the weight",
    "ring",
    dict(dia=ph(22.0, "C", "sides", 1), h=ph(2.0, "C", "length", 0.6)),
    look=dict(type="ring"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[6.2, 0], [11.0, 0], [11.0, 2.0], [6.2, 2.0], [6.2, 0]])],
        base="front end",
        c="photo",
        src="C+A",
        tol=1,
    ),
    material="rubber (est)",
    colour="#2b2c2e",
    finish="matt",
    refs=[("C", "between block and weight"), ("A", "same")],
    build=["Plain ring."],
)
P.part(
    "pressure_bar",
    "Needle pressure bar with scale",
    "other",
    dict(dia=ph(8.0, "C", "sides", 0.6), h=ph(67.7, "A+B+C", "both ends met in two photos", 1)),
    dims=dict(slot_len=ph(50, "B", "dark line", 3), slot_w=ph(1.2, "B", "dark line", 0.4)),
    look=dict(type="other", style="rod with a slot"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.6, 0], [4.0, 0.4], [4.0, 67.3], [3.6, 67.7], [0, 67.7]]),
            dict(box=[1.2, 0.3, 50], at=[0, -3.9, 9], colour="#1a1a1c"),
            dict(box=[6, 4, 10], at=[0, 4.2, 22]),
        ]
        + [
            dict(box=[f2(1.6 if i % 2 == 0 else 0.9), 0.1, 0.35], at=[2.2, -3.35, f2(16 + 4.5 * i)], colour="#222224", turn=35)
            for i in range(9)
        ],
        base="rear end; runs to the front",
        c="photo",
        src="A+B+C",
        tol=1,
    ),
    material="aluminium",
    colour="#cdcfd2",
    finish="satin silver, black scale",
    refs=[("C", "from above"), ("B", "slot"), ("M7", "use and names"), ("A", "from the front")],
    build=["Round rod on top of the block, with a long slot on its rear side."],
)
P.part(
    "pressure_knob",
    "Needle pressure knob",
    "knob",
    dict(dia=ph(10.5, "C", "width", 0.7), h=ph(5.5, "C", "length", 0.8)),
    look=dict(type="knob", style="knurled", cap_color="#1b1b1e", body_color="#1b1b1e"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -1.5], [1.5, -1.5], [1.5, 0], [5.0, 0], [5.25, 0.4], [5.25, 5.0], [4.9, 5.5], [0, 5.5]]),
            dict(box=[6.5, 0.9, 0.1], at=[0, 0, 5.45], colour="#050506"),
        ],
        base="bar",
        c="photo",
        src="C+B",
        tol=0.8,
    ),
    material="plastic",
    colour="#1b1b1e",
    finish="satin black, slot on top",
    motion=dict(kind="slide", note="loosen, slide along the scale 0 to 5 g, tighten"),
    refs=[("C", "from above"), ("B", "from the side"), ("M7", "use")],
    build=["Short round knob with a slot."],
)
# rear
P.part(
    "rear_sheet",
    "Rear sheet",
    "panel",
    dict(w=dt(180.0, "outline"), hgt=dt(22.6, "outline"), d=es(1.2, "sheet", 0.4)),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[dict(pts=[[-90, 0], [90, 0], [90, 22.6], [-90, 22.6]], d=1.2)],
        base="lower edge",
        c="drw",
        src="M9",
        tol=0.4,
    ),
    material="sheet steel",
    colour="#141416",
    finish="satin black",
    refs=[("M9", "outline"), ("G3", "look")],
    build=["Flat sheet in the rear recess."],
)
P.part(
    "power_rocker",
    "POWER rocker",
    "switch",
    dict(w=dt(21.0, "frame"), hgt=dt(15.0, "frame"), protrude=ph(4.0, "G3", "against its width", 1)),
    dims=dict(rocker_w=dt(15.0, "key"), rocker_h=dt(9.5, "key")),
    look=dict(type="switch", style="rocker", positions=2),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.2], [0.8, 2.0]], w=21.0, d=15.0, r=0.6),
            dict(box=[15.2, 9.7, 3], at=[0, 0, 0.9], cut=True),
            dict(pts=[[-7.5, 0.6], [7.5, 0.6], [7.5, 1.5], [0, 2.4], [-7.5, 4.0]], d=9.5),
            dict(cyl=[2.0, 0.1], at=[-4.0, 0, 3.2], axis=[0.22, 0, 0.975], colour="#f2f2f2"),
        ],
        base="sheet",
        c="drw",
        src="M9",
        tol=0.5,
    ),
    material="plastic",
    colour="#17171a",
    finish="satin black",
    motion=dict(kind="rocker", positions=2),
    refs=[("M9", "outline"), ("G3", "look")],
    build=["Frame with a tilted key and a white dot."],
)
P.part(
    "level_switch",
    "LINE / PHONO switch",
    "switch",
    dict(
        w=ph(5.5, "G3", "against the RCA sockets; drawn as 2.6", 0.7),
        hgt=ph(4.2, "G3", "against the RCA sockets", 0.6),
        protrude=es(0.6, "slide nearly level", 0.4),
    ),
    look=dict(type="switch", style="slide", positions=2),
    profile=dict(
        kind="solids",
        solids=[dict(box=[5.5, 4.2, 0.06], colour="#020203"), dict(box=[2.6, 3.1, 0.6], at=[-1.3, 0, 0])],
        base="sheet",
        c="photo",
        src="G3",
        tol=0.7,
    ),
    material="plastic",
    colour="#1c1c1f",
    finish="satin black",
    refs=[("M9", "place"), ("G3", "look")],
    build=["Small window with a slide."],
)
for k, c_, f_ in (
    ("arm_plate", "#c9c6bf", "brushed metal"),
    ("arm_plate_screw", "#3a3a3d", "dark zinc"),
    ("cone_base", "#d3d6da", "polished silver"),
    ("base_screw", "#6d6e71", "zinc"),
    ("side_screw", "#6d6e71", "zinc"),
    ("hub", "#cfd1d4", "satin silver"),
    ("gimbal_block", "#cbcdd0", "satin silver"),
    ("gimbal_screw", "#b9bbbe", "zinc"),
    ("arm_neck", "#cdcfd2", "satin silver"),
    ("arm_tube", "#d2d4d7", "satin silver"),
    ("rear_shaft", "#c6c8cb", "satin silver"),
    ("locking_nut", "#c9cbce", "satin silver, ribbed"),
    ("rest_post", "#9a9b9f", "satin grey"),
    ("height_bolt", "#c9c2a8", "nickel, ribbed"),
):
    P.parts[k]["colour"] = c_
    P.parts[k]["finish"] = f_
P.parts["gauge"]["colour"] = "#242528"
for s in P.parts["hub"]["profile"]["solids"]:
    s.pop("colour", None)
for k, r in dict(
    arm_plate="C",
    arm_plate_screw="C",
    cone_base="C",
    base_screw="C",
    side_screw="A",
    hub="A",
    gauge="A",
    height_bolt="C",
    gimbal_block="A",
    gimbal_screw="A",
    arm_neck="B",
    arm_tube="C",
    rear_shaft="C",
    locking_nut="B",
    rest_post="B",
    rest_saddle="A",
    arm_clamp="B",
    strobe_platter="E",
    platter_bolt="E",
    spindle="A",
    foot_ring="A",
    foot_bell="B",
    foot_pad="G5",
    rca_r="G3",
    rca_l="G3",
    midi_din="G3",
    panel_screw="G3",
    cord_bush="B",
    mains_cord="B",
).items():
    see(P, k, (r, "the same piece on this unit"))
P.parts["slip_mat"]["colour"] = "#26354a"
P.parts["slip_mat"]["finish"] = "felt, dark blue grey with white print"
see(P, "slip_mat", ("G2", "colour and print"), ("M6", "print"))
P.parts["mains_cord"]["profile"]["path"] = [
    [0, 0, 79],
    [0, -14, 78],
    [-4, -34, 66],
    [-14, -56, 34],
    [-30, -76, 2.4],
    [-70, -96, 2.4],
]
P.parts["mains_cord"]["references"].append(P.ref(("A", "way it hangs")))
# ==== 5. PLACES
pl, put = P.place, P.put
pl("case", "body", CX, CY, Z0)
pl("panel", "panel", f2(MX), f2(MY), f2(DESK - 1.5), parent="body")
pl("key_strip", "keys.strip", 70, 380, f2(DESK + UP - 1.0), parent="body")
for i, (x, y) in enumerate(((41, 53), (335, 53), (41, 424.4), (335, 424.4))):
    n = ("foot_rl", "foot_rr", "foot_fl", "foot_fr")[i]
    a = (ph(x, "A+B", "foot edge", 4), ph(y, "A+B", "foot edge", 5))
    pl("foot_stem", n + ".stem", *a, 32.0, parent="body")
    pl("foot_bell", n, *a, 2.4, parent=n + ".stem")
    pl("foot_ring", n + ".ring", *a, 3.6, parent=n)
    pl("foot_pad", n + ".pad", *a, 0, parent=n)
ZP = DESK + 2.3
pl("strobe_platter", "deck.platter", dt(TX), dt(TY), ph(ZP, "A+B", "silver edge 22.6 over the key fields", 0.6), parent="body")
pl("slip_mat", "deck.slip_mat", TX, TY, f2(ZP + 20.7), parent="deck.platter")
put("spindle", "deck.spindle", (dt(TX), dt(TY)), "deck", "Spindle", h_seat=f2(ZP + 20.7 - DESK))
for i, (x, y) in enumerate(((180.3, 250.3), (195.9, 291.5))):
    pl("platter_bolt", f"deck.platter_bolt_{i + 1}", ph(x, "E"), ph(y, "E"), f2(ZP + 20.7), face="top", parent="deck.platter")
# arm: the PDX-3000's places, turned a quarter round the arm middle (there 387.3, 87.3)
ARM = json.load(open("/mnt/project-files/measure/packets/vestax-pdx-3000/assembly.json"))["instances"]
ARM = {i["id"]: i for i in ARM}
num = lambda v: float(v["v"] if isinstance(v, dict) else v)
RING = f2(DESK - 0.1)  # ring plate in the dish


def arm(part, src, id=None, dz=0.0, parent=None, **k):
    i = ARM["tonearm." + src]
    a, b = num(i["x"]) - 387.3, num(i["y"]) - 87.3
    r = num(i.get("rot_deg") or 0)
    if i.get("axis"):
        x, y, z = i["axis"]
        k["axis"] = [round(y, 4), round(-x, 4), round(z, 4)]
        k["rot"] = r or None
    else:
        k["rot"] = r - 90
    if i.get("face") and not i.get("axis"):
        k["face"] = i["face"]
    pl(
        part,
        "tonearm." + (id or src),
        ph(PX + b, "C", "same place as on the PDX-3000, seen here", 1),
        ph(PY - a, "C", "same place as on the PDX-3000, seen here", 1),
        f2(num(i["z"]) - 86.2 + RING + dz),
        parent=parent,
        **k,
    )


arm("arm_plate", "ring_plate", parent="body")
for n in range(1, 7):
    arm("arm_plate_screw", f"ring_screw_{n}", parent="tonearm.ring_plate")
arm("cone_base", "base", parent="tonearm.ring_plate")
for n in (1, 2, 3):
    arm("base_screw", f"base_screw_{n}", parent="tonearm.base")
arm("side_screw", "side_screw", parent="tonearm.base")
arm("hub", "hub", dz=1.7, parent="tonearm.base")
arm("gauge", "height_gauge", parent="tonearm.base")
arm("height_bolt", "height_lock.screw", parent="tonearm.base")
arm("gimbal_block", "block", dz=1.7, parent="tonearm.hub")
arm("gimbal_screw", "bearing_screw_l", dz=1.7, parent="tonearm.block")
arm("gimbal_screw", "bearing_screw_r", dz=1.7, parent="tonearm.block")
AZ, SL = DESK + 37.6, 0.12  # arm axis over the desk at the arm middle and its rise toward the rest
nn = math.hypot(1, SL)
V = [round(1 / nn, 4), 0.0, round(SL / nn, 4)]
R_ = [-V[0], 0.0, -V[2]]


def along(part, id, s, ax, parent):
    pl(
        part,
        "tonearm." + id,
        ph(PX + s, "A+B+C", "along the arm", 1),
        ph(PY + 0.2, "A+B+C", "arm line", 1),
        ph(AZ + SL * s, "A+B+C", "arm line on three photos", 1.5),
        axis=ax,
        parent=parent,
    )


along("arm_neck", "neck", 12.7, V, "tonearm.block")
along("arm_tube", "tube", 5.4, V, "tonearm.neck")
along("rear_shaft", "rear_shaft", -10.0, R_, "tonearm.block")
along("weight_gap", "weight_gap", -22.2, R_, "tonearm.rear_shaft")
along("weight", "counterweight", -24.2, R_, "tonearm.rear_shaft")
along("locking_nut", "locking_nut.nut", 129.0, V, "tonearm.tube")
pl(
    "pressure_bar",
    "tonearm.pressure_bar",
    ph(49.8, "A+C", "both ends met in two photos"),
    ph(PY - 0.1, "B+C", "both ends met in two photos"),
    ph(DESK + 57.2, "A+C", "both ends met in two photos", 1.2),
    axis=(1, 0, 0),
    rot=0,
    parent="tonearm.block",
)
pl(
    "pressure_knob",
    "tonearm.pressure_knob",
    ph(71.8, "A+B+C", "met in three photos"),
    ph(PY - 3.6, "A+B+C", "met in three photos", 1.2),
    ph(DESK + 58.8, "A+B+C", "met in three photos", 1.2),
    axis=(0, -0.766, 0.643),
    parent="tonearm.pressure_bar",
)
RX = 155.0
ZR = AZ + SL * (RX - PX)
pl(
    "rest_post",
    "tonearm.rest_post",
    ph(RX, "A+B", "foot and top met in two photos", 1.5),
    ph(PY + 0.3, "A+B", "arm line", 1.5),
    f2(DESK + UP),
    rot=-90,
    parent="body",
)
pl("rest_saddle", "tonearm.arm_rest.saddle", f2(RX), f2(PY + 0.3), f2(ZR - 8.8), rot=-90, parent="tonearm.rest_post")
pl("arm_clamp", "tonearm.arm_clamp.strap", f2(RX - 6.1), f2(PY + 0.3), f2(ZR - 8.8), rot=-90, parent="tonearm.arm_rest.saddle")
# front fields: drawing places
mm = lambda x, y: (dt((x - 110.731) * 1.07198), dt((y + 162.631) * 1.07198))
fpx = lambda X, Y: mm(X * 72 / 170, Y * 72 / 170)
c = lambda part, i, at, g, name, **k: put(
    part, i, (dt(at[0]), dt(at[1])), g, name, **(dict(h_seat=0.1, **k) if g == "panel" else k)
)
for i, (X, Y) in enumerate(
    (
        (308.7, 348.6),
        (326.7, 390.3),
        (349.3, 429.3),
        (376.4, 465.3),
        (407.5, 498.3),
        (442.5, 527.6),
        (480.6, 552.2),
        (520.8, 572.7),
    )
):
    c("key_note", f"keys.front_{i + 1}", fpx(X, Y), "keys", f"Note key {i + 1}", h_seat=f2(UP + 0.25))
c("key_start", "deck.start_stop", mm(400.77, 235.84), "deck", "Start and stop", label="START/STOP")
c("key_mid", "deck.reverse", mm(372.82, 248.65), "deck", "Reverse play", label="REVERSE")
c("key_mid", "deck.speed", mm(419.88, 209.78), "deck", "33 or 45 rpm", label="33rpm", sublabel="45rpm")
c("key_mid", "deck.motor_off", mm(434.44, 190.05), "deck", "Motor off", label="MOTOR OFF")
c("key_mid", "pitch.up", mm(158.31, 235.78), "pitch", "Pitch up", label="UP")
c("key_mid", "pitch.quartz_lock", mm(174.66, 248.36), "pitch", "Quartz lock", label="QUARTZ LOCK")
c("key_mid", "pitch.down", mm(191.89, 259.39), "pitch", "Pitch down", label="DOWN")
for i, x, y, n in (
    ("deck.reverse_light", 359.75, 246.81, "Reverse is on"),
    ("deck.speed_light", 406.97, 212.52, "33 rpm is on"),
    ("deck.motor_light", 422.04, 194.56, "Motor is off"),
    ("pitch.up_light", 145.23, 239.98, "Pitch goes up"),
    ("pitch.quartz_light", 161.46, 253.01, "Quartz lock is on"),
    ("pitch.down_light", 178.84, 263.59, "Pitch goes down"),
):
    c("led_red", i, mm(x, y), i.split(".")[0], n)
c("lever_front", "pitch.bend_front", (LX, LY), "pitch", "Pitch bend, front", label="PITCH BEND")
# panel
K8 = [225.74 + 23.85 * i for i in range(8)]
c("jog_knob", "pitch.jog", pn(158.52, 429.63), "panel", "Jog dial: fine pitch, half tones")
c("key_pan", "pitch.memory", pn(191.96, 429.61), "panel", "Memory pitch", label="MEMORY PITCH")
c("dot_off", "pitch.memory_light", pn(191.96, 413.76), "panel", "Memory pitch is on")
c("display_bpm", "pitch.display", pxl(413.9, 1097.6), "panel", "Shows pitch or key")
for i, x in enumerate(K8):
    c("key_pan", f"keys.panel_{i + 1}", pn(x, 463.05), "panel", f"Note key {i + 1}")
    c("dot_on" if i == 0 else "dot_off", f"keys.light_{i + 1}", pn(225.44 + 23.89 * i, 479.77), "panel", f"Note {i + 1} plays")
    c(f"digit_{i + 1}", f"keys.display_{i + 1}", pn(225.5 + 23.88 * i, 498.15), "panel", f"Name of note {i + 1}")
c("tune_knob", "keys.tune", pn(417.64, 453.85), "panel", "Tune", label="TUNE")
c("key_pan", "pitch.range", pn(417.62, 498.15), "panel", "Range of the fader", label="RANGE")
for i, x, t, p in (("8", 408.33, "NORM 8", "dot_off"), ("10", 417.66, "10", "dot_off"), ("60", 426.71, "ALL 60", "dot_off")):
    c(p, f"pitch.range_{i}", pn(x, 478.93), "panel", f"Range {t}")
c("key_mid", "keys.note_pitch", pn(417.61, 531.6), "panel", "Note or pitch mode", label="NOTE", sublabel="PITCH")
c(
    "key_mid",
    "keys.button_fader",
    pn(417.61, 565.03),
    "panel",
    "Play with keys or with the fader",
    label="BUTTON",
    sublabel="FADER",
)
c("key_pan", "keys.pedal_midi", pn(417.67, 603.46), "panel", "Pedal by MIDI", label="PEDAL-MIDI")
c("key_pan", "keys.major_minor", pn(375.89, 531.6), "panel", "Major or minor", label="MAJOR", sublabel="MINOR")
c("key_pan", "keys.octave_down", pn(375.92, 558.35), "panel", "One octave down", label="OCT DOWN")
for i, x, y, n, p in (
    ("major", 354.16, 524.9, "Major", "dot_on"),
    ("minor", 354.16, 538.28, "Minor", "dot_off"),
    ("note", 395.95, 524.9, "Note mode", "dot_on"),
    ("pitch", 395.95, 538.28, "Pitch mode", "dot_off"),
    ("octave", 354.16, 558.34, "Octave down", "dot_off"),
    ("button", 395.95, 558.34, "Keys play", "dot_on"),
    ("fader", 395.95, 571.72, "Fader plays", "dot_off"),
    ("pedal", 395.95, 603.46, "Pedal is on", "dot_off"),
):
    c(p, f"keys.{i}_light", pn(x, y), "panel", n + " lamp")
c("lever_panel", "pitch.bend_panel", (L2X, L2Y), "panel", "Pitch bend, panel", label="PITCH BEND")
FX, FY = pn(309.0, 429.62)
sx = [pn(216.22, 0)[0], pn(401.8, 0)[0]]
T0 = pxl(532.3, 0)[0]
TS = (pxl(927.4, 0)[0] - T0) / 20
pl("fader_slot", "pitch.fader_slot", f2(sum(sx) / 2), f2(FY), DESK + 0.1, parent="panel")
for i, x in enumerate(sx):
    pl("slot_screw", f"pitch.fader_screw_{i + 1}", dt(x), dt(FY), DESK + 0.1, face="top", parent="panel")
c(
    "pitch_cap",
    "pitch.fader",
    (FX, FY),
    "panel",
    "Pitch fader, 100 mm",
    orientation="horizontal",
    slot=dict(y=f2(FY), x0=f2(sum(sx) / 2 - 53.1), x1=f2(sum(sx) / 2 + 53.1), w=3.3),
    scale=dict(x0=f2(T0), x1=f2(T0 + 20 * TS), y0=28.6, y1=46.4, ticks=21, major_every=10),
)
# rear: drawing x counts from the left as seen from behind
RY, RZ, XR = 5.4, DESK - 30.6, 316.0
pl("rear_sheet", "rear.sheet", ph(XR - 90, "B", "cords on the photo", 5), f2(RY + 0.6), f2(RZ), parent="body")
rr = lambda x, z: (dt(XR - x, "rear drawing", 1), dt(RZ + z, "rear drawing", 1))


def re_(part, i, x, z, n, **k):
    put(part, "rear." + i, rr(x, z), "rear", n, face="rear", face_y=RY, **k)


re_("rca_r", "out_right", 118.05, 12.0, "Output right", label="R")
re_("rca_l", "out_left", 132.05, 12.0, "Output left", label="L")
re_("midi_din", "midi_in", 90.0, 11.0, "MIDI in", label="MIDI IN")
re_("power_rocker", "power", 50.0, 11.6, "Power", label="POWER")
re_("level_switch", "level", 154.2, 13.4, "Line or phono level", label="LINE", sublabel="PHONO", group_label="LEVEL")
pl("cord_bush", "rear.cord_clamp", f2(XR - 18), RY, f2(RZ + 13), face="rear", parent="rear.sheet")
pl("mains_cord", "rear.mains_cord", f2(XR - 18), RY - 4, 0, parent="rear.cord_clamp")
for i, (x, z) in enumerate(((5.05, 9.0), (175.0, 9.0), (68.55, 6.6), (78.95, 11.0), (101.15, 11.0), (125.0, 5.0))):
    a = rr(x, z)
    pl("panel_screw", f"rear.screw_{i + 1}", a[0], RY, a[1], face="rear", parent="rear.sheet")


# ==== 6. PRINT
def tx(t, b, lev=None, **k):
    P.text(t, [f2(v) for v in b], src="M9", color=WHT, **(dict(level=lev) if lev else {}), **k)


# the words stand a few mm beside the places the drawing gives; read on the photos
for t, b in (
    ("MOTOR", (347.3, 389.6, 359.8, 392.0)),
    ("OFF", (350.2, 393.4, 357.4, 395.8)),
    ("#", (11.2, 396.8, 14.4, 400.2)),
    ("PITCH", (11.2, 405.45, 21.2, 407.95)),
    ("BEND", (11.4, 409.2, 21.1, 411.6)),
    ("33rpm", (335.7, 410.2, 345.9, 412.8)),
    ("45rpm", (335.2, 414.5, 345.5, 417.1)),
    ("b", (22.2, 411.3, 25.0, 414.3)),
    ("UP", (26.5, 430.8, 31.6, 433.2)),
    ("QUARTZ", (36.8, 444.15, 50.4, 446.65)),
    ("LOCK", (38.5, 447.95, 48.0, 450.45)),
    ("START/STOP", (307, 445.35, 328, 447.85)),
    ("REVERSE", (275, 453.15, 290, 455.65)),
    ("DOWN", (59.3, 456.05, 69.8, 458.55)),
):
    P.text(t, list(b), src="E" if b[0] < 27 or b[0] > 330 else "A", color=WHT)
P.print(
    "printed_ticks",
    [331.5, 410.0, 334.3, 412.8],
    "E",
    centre=[332.9, 411.4],
    r0=0.75,
    r1=1.4,
    marks=[[a, 0.25] for a in range(0, 360, 45)],
    color=WHT,
    note="small lamp sign: lamp on = 33 rpm",
)
LV = 0.15
for t, b in (
    ("MEMORY PITCH", (201.3, 22.0, 224.1, 24.3)),
    ("TUNE", (343.8, 44.7, 351.8, 46.9)),
    ("NORM", (337.9, 62.0, 346.9, 64.3)),
    ("ALL", (350.7, 62.1, 355.9, 64.2)),
    ("8", (341.5, 69.3, 342.9, 71.4)),
    ("10", (346.5, 69.3, 349.4, 71.4)),
    ("60", (351.7, 69.3, 354.8, 71.4)),
    ("45", (196.2, 73.0, 200.3, 75.8)),
    ("RANGE", (342.7, 85.0, 353.0, 87.3)),
    ("MAJOR", (304.8, 89.3, 315.0, 91.6)),
    ("NOTE", (331.5, 89.5, 338.3, 91.7)),
    ("PITCH", (288.8, 91.5, 297.3, 93.8)),
    ("BEND", (289.1, 94.6, 297.1, 96.8)),
    ("MINOR", (305.0, 97.3, 314.7, 99.6)),
    ("PITCH", (331.4, 97.5, 338.3, 99.7)),
    ("#", (279.2, 100.9, 281.4, 103.9)),
    ("b", (293.1, 108.6, 295.5, 111.4)),
    ("OCT DOWN", (303.7, 109.1, 315.9, 111.4)),
    ("BUTTON", (330.2, 109.3, 339.6, 111.4)),
    ("FADER", (331.1, 117.4, 338.8, 119.4)),
    ("PEDAL-MIDI", (327.9, 136.4, 341.9, 138.4)),
):
    tx(t, b, LV)
P.text("33", [189.1, 73.0, 193.2, 75.8], src="D", color="#ff3434", level=LV, note="lit red while 33 rpm is on")
bar = lambda x0, y0, x1, y1, w, **k: P.print(
    "printed_line",
    [f2(min(x0, x1)), f2(min(y0, y1)), f2(max(x0, x1)), f2(max(y0, y1))],
    "M9",
    points=[[f2(x0), f2(y0)], [f2(x1), f2(y1)]],
    line_mm=w,
    color=WHT,
    level=LV,
    **k,
)
bar(206.1, 74.4, 208.3, 74.4, 0.55)
bar(213.0, 74.4, 215.5, 74.4, 0.55)
bar(214.25, 73.1, 214.25, 75.7, 0.55)
bar(232.75, 24.2, 232.75, 26.2, 0.5)
bar(331.4, 25.2, 334.2, 25.2, 0.4)
bar(332.8, 23.8, 332.8, 26.6, 0.4)
for i in range(21):
    bar(T0 + TS * i, 28.6, T0 + TS * i, 35.2, 0.6 if i in (0, 20) else 0.3)
    bar(T0 + TS * i, 39.8, T0 + TS * i, 46.4, 0.6 if i in (0, 20) else 0.3)
JX, JY = pn(158.52, 429.63)
arc = [[f2(JX + 9.8 * math.sin(math.radians(a))), f2(JY - 9.8 * math.cos(math.radians(a)))] for a in range(-142, 143, 8)]
P.print(
    "printed_path",
    [f2(JX - 9.8), f2(JY - 9.8), f2(JX + 9.8), f2(JY + 8)],
    "M9",
    points=arc,
    line_mm=0.5,
    color=WHT,
    level=LV,
    note="arc round the jog dial, an arrow at each end",
)
for s in (-1, 1):
    a = math.radians(146 * s)
    x, y = JX + 9.8 * math.sin(a), JY - 9.8 * math.cos(a)
    P.print(
        "printed_icon",
        [f2(x - 1.2), f2(y - 1.2), f2(x + 1.2), f2(y + 1.2)],
        "M9",
        icon="arrow head",
        outlines=[[[f2(x - s * 1.3), f2(y + 0.5)], [f2(x + s * 0.9), f2(y + 1.1)], [f2(x + s * 0.5), f2(y - 1.2)]]],
        color=WHT,
        level=LV,
    )
P.plane("name_slope", (128, 452, DESK + UP), 16.3, (120, 22.9), "M9", "the sloping front middle with the names")
P.brand([162.0, 455.8, 214.4, 462.8], "G2", "maker logo and name, red", on="name_slope")
P.text("CONTROLLER ONE", [162.0, 466.8, 214.2, 471.0], src="M9", color="#f2f2f2", on="name_slope", note="fat slanted letters")
P.brand([95, 215, 285, 330], "G2", "maker logo and words on the slipmat, white, slanted", level=f2(ZP + 22.2 - DESK))


def rt(t, x0, z0, x1, z1):
    P.text(t, [f2(XR - x1), f2(RZ + z0), f2(XR - x0), f2(RZ + z1)], src="G3", face="rear", color=WHT)


rt("POWER", 62.5, 13.9, 71.7, 16.1)
rt("MIDI IN", 95.7, 18.2, 104.8, 20.3)
rt("R", 110.4, 14.2, 112.2, 16.3)
rt("L", 138.5, 14.2, 140.0, 16.3)
rt("LINE", 145.0, 12.4, 150.2, 14.1)
rt("PHONO", 159.5, 12.4, 167.4, 14.2)
rt("LEVEL", 151.3, 7.6, 158.8, 9.4)
rt("OUTPUT", 135.6, 3.6, 147.0, 5.8)
for a, b in ((111.9, 121.5), (128.5, 134.0), (148.6, 167.5)):
    P.print(
        "printed_line",
        [f2(XR - b), f2(RZ + 4.7), f2(XR - a), f2(RZ + 4.7)],
        "G3",
        face="rear",
        points=[[f2(XR - b), f2(RZ + 4.7)], [f2(XR - a), f2(RZ + 4.7)]],
        line_mm=0.35,
        color=WHT,
    )
# ==== 7. CAMERAS, GAPS
for k in "ABCE":
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(k, f"work/cam-{k}.json")
P.gaps = [
    "Underside (bottom): pictures were looked for, none found. The case floor is left plain; the feet are those of the PDX-3000, which look the same from above.",
    "Left and right end, straight: pictures were looked for, none found; both walls are plain on the slanted photos.",
    "Inside: pictures were looked for, none found.",
    "Another shop page gives 454 x 162 x 365 mm. Those are the sizes of the PDX-3000; the outline in the manual is exactly 376 x 480 mm.",
    "Height over the desk is the loosest number (3 mm): it rests on the foot edges in two photos and on the published 160 mm, which is then the top of the needle pressure knob.",
    "Where the rear sheet stands from left to right is known only from where the cords come out (5 mm).",
    "The rear drawing has OUTPUT above the sockets; on the real unit it stands below them, as measured here.",
    "The headshell was an option and is left off.",
    "Two listings with more photos refuse access from here (links in the notes).",
]
P.brief = dict(
    summary="Turntable played like an instrument: gloss black case, deeper than wide, a straight silver arm across the rear, eight note keys on a curved strip along the platter and a control panel with red displays at the rear right.",
    start_from="vestax-pdx-3000: same platter, arm base, arm and feet, the arm turned a quarter; case, panel and keys are new.",
    new_shapes=[
        "Case with two levels and an S-shaped slope between them.",
        "Curved key strip and curved control panel.",
        "Needle pressure bar on top of the arm block.",
        "Saddle-shaped silver fader cap.",
    ],
)
P.play = [
    "START/STOP, REVERSE, 33/45 and MOTOR OFF at the front right.",
    "In note mode the eight keys on the strip or on the panel play a scale: the platter changes speed.",
    "The 100 mm fader bends the pitch by 8, 10 or 60 %, or steps through 16 notes.",
    "Levers PITCH BEND: # faster, b slower. The jog dial shifts by half tones.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
