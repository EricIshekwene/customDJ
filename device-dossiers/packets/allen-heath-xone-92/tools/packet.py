"""Allen & Heath Xone:92 packet, original edition of 2003 in its dark (grey-green) finish. Run from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/allen-heath-xone-92/ (links and checksums are in sources.json).

Axes: x from the left side, y from the rear edge toward the player, z up from the desk.
Top: maker photo of the dark original laid flat on 418 printed marks (median error 0.03 mm, 90 % within 0.08 mm).
Rear: straight photo of a dark original, camera solved on 41 marks (median 0.19 mm). Heights: rings and outlines laid over nine
close-ups of the same dark unit, cameras solved on 21 to 386 printed marks each (median 0.03 to 0.14 mm); the dimension drawing of the
Limited Edition was only the starting guess."""

import os, sys, json, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "allen-heath-xone-92"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
RAW = P.raw if isinstance(P.raw, str) else str(P.raw)
WHITE, INK, BLACK = "#eef0ee", "#101012", "#161617"

# ---- 1. sources -------------------------------------------------------------------------------------------------------------
P.source(
    "TOP", "reverb_lk1gfhu5snfiuowirysx.jpg", title="Maker photo of the dark original, straight from above", tag="photo", tol=0.15
)
FILES = [q["file"] for q in json.load(open(f"{RAW}/sources.json")) if q.get("file")]
full = lambda start: next(f for f in FILES if os.path.basename(f).startswith(start))
for k, f, t in (
    ("B00", "00-", "whole unit from the front left and above"),
    ("B01", "01-", "whole unit from the front and above"),
    ("B04", "04-", "straight from above"),
    ("B05", "05-", "rear half from above"),
    ("B06", "06-", "EQ field from above"),
    ("B07", "07-", "close-up: toggles, wide knobs, CUE key"),
    ("B08", "08-", "front half from above"),
    ("B09", "09-", "close-up: return faders, DUCK switches, keys"),
    ("B10", "10-", "close-up: channel fader caps and meters"),
    ("B12", "12-", "close-up: BOOTH, MONO, MUTE, CUE ACTIVE"),
    ("B13", "13-", "close-up: main meter, TEMPO, START/STOP"),
    ("B14", "14-", "close-up: headphone section"),
    ("B15", "15-", "close-up: TEMPO ADJ, START/STOP, phono caps"),
    ("B16", "16-", "close-up: filter keys lit and unlit, printed dots"),
    ("B17", "17-", "close-up: FREQ knob, FILTER ON key, XFADE CURVE knob"),
    ("B18", "18-", "close-up: LFO section"),
    ("B20", "20-", "low view of the front left corner: left end and front"),
):
    P.source(
        k, full(f"bonedo_{f}"), title=f"Bonedo test photo of a dark original (serial X92/X 644312), {t}", tag="photo", tol=0.2
    )
P.source("REAR", full("bonedo_11-"), title="Bonedo test photo of a dark original, straight rear", tag="photo", tol=0.25)
for i, t in enumerate(
    (
        "front left",
        "rear half of the top",
        "front half from above",
        "front right",
        "rear left corner of the unit",
        "rear right half, close",
    ),
    1,
):
    P.source(
        f"C{i}",
        f"cuesale_Allen-Heath-Xone-92-DJ-Mixer-used-{i}.jpg",
        title=f"Used dark original at Cuesale, {t}",
        tag="photo",
        tol=0.4,
    )
P.source("SILB", "reverb_ftmf3efnqmkxxl1y6ild.jpg", title="Used original (light version), underside", tag="photo", tol=2)
P.source("SILR", "reverb_irnplf1knuoml2lott2h.jpg", title="Used original (light version), straight rear", tag="photo", tol=0.4)
P.source(
    "SILT", "reverb_wrdoddfkwpk0zzxmqlkn.jpg", title="Used original (light version), straight from above", tag="photo", tol=0.4
)
P.source(
    "DRAW",
    "Xone92-Limited-Edition-UG-iss_2.pdf",
    page=31,
    title="User guide of the Limited Edition, p.31: dimension drawing of the shared case (front, side, rear)",
    tag="drw",
    tol=0.15,
)
P.source(
    "PANEL",
    "Xone92-Limited-Edition-UG-iss_2.pdf",
    page=7,
    title="User guide of the Limited Edition, p.7: panel drawing",
    tag="drw",
    tol=0.15,
)
P.source(
    "SPECS",
    "Xone92-Limited-Edition-UG-iss_2.pdf",
    page=30,
    title="User guide of the Limited Edition, p.30: specifications, size and weight",
)
P.source("M2B", "thomann_19524258.jpg", title="MK2 at Thomann, straight underside (same pan)", tag="photo", tol=0.5)
P.source("M2R", "thomann_19524260.jpg", title="MK2 at Thomann, straight right end (same pan)", tag="photo", tol=0.4)
P.source("M2F", "thomann_19524255.jpg", title="MK2 at Thomann, straight front (same pan)", tag="photo", tol=0.4)
P.source("PG", "bopdj_003-144_1.jpg", title="Spare Penny+Giles crossfader, 45 mm")
P.source(
    "SVC",
    url="https://www.mikrocontroller.net/attachment/548146/xone92.pdf",
    title="Service manual AP5296 with the parts list (link only: the site turned our reader away)",
    kind="page",
)
P.source(
    "FCF",
    url="https://www.fullcompass.com/prod/163736-xone-aj5320-fader-knob-for-xone-92",
    title="Full Compass: fader knob AJ5320 as a spare",
    kind="page",
)

T = P.drawing("work/top_snap.json", "TOP")
R_ = P.drawing("work/rear_snap.json", "REAR")
rd = lambda n: {f["id"]: f for f in json.load(open(f"{RAW}/readings/{n}.json"))["features"]}
BX, REST, PRN, RPR = rd("org_boxes"), rd("org_rest"), rd("org_print"), rd("rear_print")
CH = {n: rd(f"org_ch{n}") for n in (1, 2, 3, 4)}
MC = {1: rd("org_mic1"), 2: rd("org_mic2")}
FL = {1: rd("org_fil1"), 2: rd("org_fil2")}

# ---- 2. body ----------------------------------------------------------------------------------------------------------------
W = pub(320, "SPECS", "width; the plate measures 319.5 to 320 on the flat photo", 0.5)
D = pub(358, "SPECS", "depth of the top plate on the dimension drawing", 0.5)
FOOT = drw(4.0, "DRAW", "foot under the pan; 4.25 seen on the rear photo", 0.3)
H = drw(88.0, "DRAW", "84.0 from the pan bottom to the plate top, on 4 mm feet", 0.3)
PLATE = drw(2.07, "DRAW", "edge of the top plate; 1.9 to 2.2 on the rear photo", 0.15)
P.identity = dict(
    brand="Allen & Heath",
    model="Xone:92",
    maker="Allen & Heath Limited",
    category="mixer",
    decks=4,
    mixer_channels=4,
    year_released=est(2003, "year given with the task; no dated maker page was read", 1),
    status="discontinued, followed by the Limited Edition and the MK2",
    naming='Show as "in the style of a 4-channel club mixer"; never as the maker\'s product.',
    colours=["dark grey-green (this packet)", "light silver-grey (early version)"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.0, "TOP", "corner of the top plate", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=pub(376, "SPECS", "with the earth post"),
        height_mm=pub(106, "SPECS", "with knobs and feet"),
        weight_kg=pub(7, "SPECS", "Limited Edition"),
    ),
    measured=dict(
        overall_height_mm=photo(106.3, "B12+B09+B01", "tall knob 18.3 above the plate", 0.4),
        overall_depth_mm=photo(376.0, "B04+B05", "phono caps to -20.7, earth post to -17.6; bare case 358", 1.0),
    ),
    feet=dict(count=4, dia_mm=20.7, centres_mm=[[50.0, 49.4], [270.6, 49.4], [50.0, 308.5], [270.6, 308.5]]),
    engine=dict(
        body_color="#1b1b1d", face_color="#1d1d1f", top_color="#43545a", legend_color=WHITE, top_roughness=0.5, top_metalness=0.25
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="steel sheet 2 mm",
        finish="grey-green powder coat with a fine metallic sparkle, satin; white and black screen print",
        color="#43545a",
        src="B00",
    ),
    dict(part="black fields", material="screen print", finish="gloss black, slightly raised look", color=BLACK, src="B13"),
    dict(
        part="pan",
        material="folded steel sheet",
        finish="black powder coat, fine leather-like texture",
        color="#1b1b1d",
        src="REAR",
    ),
]
P.specs = dict(
    power="100-240 V~, 50/60 Hz, 30 W",
    fuse="T500mA L 250V 20 mm",
    weight_kg=7,
    channels="4 stereo + 2 mic/return",
    crossfader="Penny+Giles, 45 mm",
    unpacked="320 x 376 x 106 mm (Limited Edition guide, same case)",
)
P.io = [
    dict(panel="rear", what="channel 1 to 4 PHONO and LINE in, RCA pairs", count=8),
    dict(panel="rear", what="MIX 1 out, XLR male", count=2),
    dict(panel="rear", what="MIX 2 and BOOTH out, 6.35 mm", count=4),
    dict(panel="rear", what="AUX 1 and AUX 2 out, 6.35 mm", count=4),
    dict(panel="rear", what="RECORD out, RCA", count=2),
    dict(panel="rear", what="MIC 1 and 2, XLR female", count=2),
    dict(panel="rear", what="RETURN 1 and 2, 6.35 mm", count=4),
    dict(panel="rear", what="MIDI OUT, 5-pin DIN", count=1),
    dict(panel="rear", what="mains socket, fuse, power button, earth post", count=4),
    dict(panel="top", what="headphones 6.35 mm and 3.5 mm", count=2),
]
P.check("height with knobs", 106.3, 106, "SPECS", 1.0)
P.check("depth with earth post (358 + 17.6)", 375.6, 376, "SPECS", 0.5)
P.check("plate top above the pan bottom, rear photo of the dark unit (87.9 - 4.25)", 83.75, 84.0, "DRAW", 0.8)
P.check("channel pitch, EQ rings 1 to 4 on the flat photo / 3", (T["ro_4_106"].x - T["ro_1_106"].x) / 3, 35.0, "PANEL", 0.3)
P.check("plate screws across the front, flat photo of the original", 200.0, 200.0, "PANEL", 0.3)

# ---- 3. helpers --------------------------------------------------------------------------------------------------------------
c60 = lambda r: [[round(r * math.cos(math.radians(60 * k)), 3), round(r * math.sin(math.radians(60 * k)), 3)] for k in range(6)]
cc = lambda af: af / math.cos(math.radians(30)) / 2
ring = lambda r0, r1, z0, z1: [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]


def star(point, valley, n=60):
    f = lambda i: (point + valley) / 4 + (point - valley) / 4 * math.cos(6 * 2 * math.pi * i / n)
    return [[round(f(i) * math.cos(2 * math.pi * i / n), 3), round(f(i) * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


def turn(q, deg):
    a = math.radians(deg)
    return [round(q[0] * math.cos(a) - q[1] * math.sin(a), 3), round(q[0] * math.sin(a) + q[1] * math.cos(a), 3)]


def rrect(w, d, r, cx=0.0, cy=0.0, n=6):
    o = []
    for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(n + 1):
            t = math.radians(a + 90 * i / n)
            o.append([round(cx + sx * (w / 2 - r) + r * math.cos(t), 3), round(cy + sy * (d / 2 - r) + r * math.sin(t), 3)])
    return o


circ = lambda dia, cx=0.0, cy=0.0, n=28: [
    [round(cx + dia / 2 * math.cos(2 * math.pi * i / n), 3), round(cy + dia / 2 * math.sin(2 * math.pi * i / n), 3)]
    for i in range(n)
]
ON = "ring and outline laid over the solved close-up"

# ---- 4. case -----------------------------------------------------------------------------------------------------------------
PANH = drw(81.9, "DRAW", "84.0 less the 2.07 plate", 0.2)
U = lambda k: 320 - float(R_[k].x)  # rear readings run from the left as seen from behind
V = lambda k: 88 - float(R_[k].y)
hole = lambda dia, x, z: dict(cyl=[dia, 10], at=[round(x - 160, 2), -174, round(z - 4, 2)], axis=[0, -1, 0], cut=True)
CASE = [
    dict(inset=[[1.4, 0], [0.4, 0.4], [0, 1.4], [0, 81.9]], w=320, d=358, r=0.5),
    dict(box=[317.0, 355.0, 82], at=[0, 0, 1.5], cut=True),
]
for sg in (-1, 1):  # gap line and notches are 1.2 deep: behind them the wall is folded inward, no light comes through
    CASE += [
        dict(box=[281, 1.2, 1.3], at=[0.2, sg * 178.5, 80.7], cut=True),
        dict(box=[1.2, 318, 1.3], at=[sg * 159.5, 0.5, 80.7], cut=True),
    ]
    CASE += [dict(box=[2.2, 1.2, 2.9], at=[x - 160, sg * 178.5, 79.1], cut=True) for x in (19.5, 301.0)] + [
        dict(box=[1.2, 2.2, 2.9], at=[sg * 159.5, y - 179, 79.1], cut=True) for y in (20.0, 339.0)
    ]
for z in (61, 51, 41, 31):
    CASE += [
        dict(box=[330, 37.4, 3.1], at=[0, 60.8 - 179, z - 1.55 - 4], cut=True),
        dict(cyl=[3.1, 330], at=[-165, 42.1 - 179, z - 4], axis=[1, 0, 0], cut=True),
        dict(cyl=[3.1, 330], at=[-165, 79.5 - 179, z - 4], axis=[1, 0, 0], cut=True),
    ]
CASE += [dict(cyl=[4.0, 330], at=[-165, y - 179, 66.0], axis=[1, 0, 0], cut=True) for y in (61.0, 179.5, 297.8)]
CASE += [
    dict(box=[3.9, 43.5, 6], at=[x - 160, 239 - 179, -2], r=1.9, cut=True)
    for x in (200.9, 210.9, 220.9, 230.9, 240.9, 250.9, 260.9, 270.9)
]
for n in "4321":
    for s in "lr":
        CASE += [hole(11.2, U(f"line{n}{s}"), V(f"line{n}{s}")), hole(11.2, U(f"line{n}{s}"), 74.0)]
CASE += (
    [hole(23.2, U(k), V(k)) for k in ("xm_mix1l", "xm_mix1r", "xf_mic1", "xf_mic2")]
    + [hole(9.8, U(k), V(k)) for k in ("rc_recl", "rc_recr")]
    + [hole(15.8, U("din"), V("din")), hole(13.0, U("fuse"), V("fuse")), hole(10.97, U("power"), V("power"))]
)
CASE += [dict(box=[31.0, 12, 22.5], at=[U("iec") - 160, -176, V("iec") - 11.25 - 4], cut=True)] + [
    hole(9.0, U(k), V(k))
    for k in (
        "jk_boothl",
        "jk_boothr",
        "jk_mix2l",
        "jk_mix2r",
        "jk_aux2l",
        "jk_aux2r",
        "jk_aux1l",
        "jk_aux1r",
        "jk_ret2l",
        "jk_ret2r",
        "jk_ret1l",
        "jk_ret1r",
    )
]
P.part(
    "case_pan",
    "Folded steel pan: bottom, front, rear and both ends",
    "chassis",
    dict(w=W, d=D, h=PANH),
    look=dict(type="chassis"),
    dims=dict(
        wall_t=est(1.5, "usual sheet of a mixer pan this size; not seen in section", 0.4),
        vent_len=photo(40.5, "B00", "end slots y 40.5 to 81.0", 0.5),
        vent_h=photo(3.1, "B00+M2R", "slot height", 0.4),
        vent_pitch=photo(10.0, "B00+M2R", "four slots, centres 61, 51, 41, 31 above the desk", 0.3),
        end_hole_dia=photo(4.0, "M2R", "threaded holes for rack ears", 0.3),
        end_hole_z=photo(70.0, "B00", "18 below the plate top", 0.4),
        bottom_slot_w=photo(3.9, "M2B", "eight slots", 0.3),
        bottom_slot_len=photo(43.5, "M2B", "y 217.2 to 260.7", 0.5),
        bottom_slot_pitch=photo(10.0, "M2B", "x 200.9 to 270.9", 0.2),
        relief_w=photo(2.2, "REAR+B01", "notch in the top edge", 0.4),
        relief_h=photo(2.9, "REAR+B01", "notch in the top edge", 0.5),
        gap_under_plate=photo(1.2, "REAR+B01+B00", "dark line under the plate between the notches", 0.4),
        bottom_bend_r=photo(1.4, "REAR+B00", "bend at the bottom edge", 0.5),
    ),
    profile=dict(
        kind="folded sheet",
        solids=CASE,
        base="bottom of the pan, 4 mm above the desk; x and y from the middle",
        c="photo",
        src="REAR+B00+B01+M2B",
        tol=0.4,
    ),
    material="folded steel sheet",
    colour="#1b1b1d",
    finish="black powder coat with a fine leather-like texture, satin",
    detail=[
        "Both ends carry four round-ended vent slots near the rear and three threaded holes in a row for rack ears.",
        "The top edge is folded inward between two small notches on every wall: a dark gap line runs under the plate there; the end pieces touch the plate.",
        "One field of eight round-ended slots in the bottom, on the right half of the unit.",
        "Three flat hexagon marks (press nuts) and two round marks show through the paint of the bottom on the MK2; the light original shows two of them.",
    ],
    refs=[
        ("DRAW", "84 mm from pan bottom to plate, slots and holes of the ends"),
        ("REAR", "rear wall of the dark unit"),
        ("B00", "left end and front"),
        ("B20", "corner, slots, notches"),
        ("B01", "front wall"),
        ("SILB", "underside of an original: feet and one vent field in the same places"),
        ("M2B", "straight underside of the MK2"),
        ("M2R", "straight right end of the MK2"),
    ],
    build=[
        "Fold a pan 320 x 358 x 81.9 with a 1.4 mm outer bend at the bottom.",
        "Cut the four slots and three holes of each end.",
        "Cut the eight bottom slots.",
        "Cut the notches and the 1.2 mm gap line of the top edge.",
        "Cut the holes of the rear sockets (assembly.json has the centres).",
    ],
    unknown=["sheet thickness", "inner flanges and standoffs", "underside label of the original: none seen on the light unit"],
)
P.part(
    "top_cover",
    "Top plate (faceplate)",
    "plate",
    dict(w=W, d=D, h=PLATE),
    look=dict(type="plate"),
    dims=dict(corner_r=photo(1.0, "TOP", "corner", 0.4)),
    material="steel sheet, 2 mm",
    colour="#43545a",
    finish="grey-green powder coat with fine metallic sparkle, satin; white print, gloss black fields, black dot fields",
    maker_part="AA5336",
    detail=[
        "One flat plate that ends flush with the pan on all sides.",
        "Held by eight black countersunk screws.",
        "The black fields are printed, not separate pieces.",
    ],
    refs=[
        ("TOP", "outline, openings and print"),
        ("B04", "a second unit from above"),
        ("B13", "sparkle of the paint and gloss of the black fields"),
        ("PANEL", "panel drawing of the Limited Edition: same hole pattern"),
        ("SVC", "part number"),
    ],
    build=[
        "Flat plate 320 x 358 x 2.07.",
        "Cut every opening from assembly.json.",
        "Countersink the screw holes.",
        "Print the black fields first, then the dots, then the white.",
    ],
    unknown=["exact paint code"],
)
PSX = [115.7, 128.2, 193.2, 204.2]
XW, XD = photo(95.4, "TOP", "crossfader plate x 112.3 to 207.7", 0.15), photo(20.4, "TOP", "y 330.3 to 350.7", 0.15)
P.part(
    "xfader_plate",
    "Crossfader plate, let into the top plate",
    "panel",
    dict(w=XW, d=XD, h=est(2.0, "same sheet as the top plate", 0.4)),
    look=dict(type="plate"),
    dims=dict(
        opening_w=est(96.0, "a dark hairline all round, about 0.3", 0.3),
        opening_d=est(21.0, "a dark hairline all round, about 0.3", 0.3),
        slot_len=photo(52.2, "TOP", "x 133.8 to 186.1", 0.15),
        slot_w=photo(2.6, "TOP", "y 339.5 to 342.1", 0.15),
        sunk=est(0.3, "narrow shadow at its left and rear edge on the solved photo", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rrect(95.4, 20.4, 0.4),
                holes=[rrect(52.2, 2.6, 0.3, 159.94 - 160, 340.8 - 340.53)] + [circ(5.3, x - 160, 340.8 - 340.53) for x in PSX],
                h=2.0,
            )
        ],
        base="its underside, 2.3 below the top face",
        c="photo",
        src="TOP",
        tol=0.15,
    ),
    material="steel sheet",
    colour="#43545a",
    finish="same grey-green paint as the top plate",
    maker_part="AA7492",
    detail=["Its own small plate with four screws: the outer two hold the plate, the inner two the crossfader."],
    refs=[
        ("TOP", "outline and slot"),
        ("B00", "hairline round it"),
        ("C3", "a used unit: it takes the light a little differently from the top plate"),
        ("SVC", "part number"),
        ("PANEL", "hole pattern"),
    ],
    build=["Plate 95.4 x 20.4 x 2 in an opening 0.3 wider all round.", "Slot 52.2 x 2.6 and four countersunk holes."],
    unknown=["how deep it is sunk"],
)
P.part(
    "foot",
    "Round rubber foot with a glossy rivet",
    "foot",
    dict(dia=photo(20.7, "M2B", "outer ring", 0.4), h=FOOT),
    look=dict(type="foot"),
    dims=dict(rivet_dia=photo(6.6, "M2B", "glossy black disc in the middle", 0.5)),
    profile=dict(
        kind="revolve",
        rz=[[0, 1.2], [3.2, 1.2], [3.4, 0.3], [5.2, 0], [8.2, 0], [9.3, 0.5], [10.0, 1.6], [10.35, 3.0], [10.35, 4.0]],
        base="desk",
        c="photo",
        src="M2B+DRAW",
        tol=0.5,
    ),
    material="rubber",
    colour="#101011",
    finish="matt, two fine rings, glossy rivet",
    maker_part="AK0102",
    refs=[
        ("M2B", "four feet straight from below"),
        ("SILB", "the same feet on an original"),
        ("DRAW", "4 mm high"),
        ("SVC", "part number"),
    ],
    detail=["Two fine rings run round the glossy rivet."],
    build=["Turn the outline.", "Set a glossy disc in the middle."],
    unknown=["exact step heights"],
)


# ---- 5. screws and nuts --------------------------------------------------------------------------------------------------------
def csk(id, name, sink, head, h, sock, refs, **kw):
    P.part(
        id,
        name,
        "screw",
        dict(dia=head, h=h),
        look=dict(type="screw"),
        dims=dict(
            opening_dia=sink,
            torx_point_to_point=sock,
            sunk_below_plate=est(0.2, "bright rim of the countersink round the head", 0.2),
        ),
        profile=dict(
            kind="revolve",
            rz=[[float(head) / 4, 0], [float(head) / 2, round(float(h) - 0.35, 2)], [float(head) / 2, float(h)], [0, float(h)]],
            solids=[
                dict(rz=[[float(head) / 4, 0], [float(head) / 2, float(h) - 0.35], [float(head) / 2, float(h)], [0, float(h)]]),
                dict(xy=star(float(sock), float(sock) * 0.72), h=2, at=[0, 0, float(h) - 0.8], cut=True),
            ],
            base="lowest point of the head",
            c="photo",
            src="TOP",
            tol=0.2,
        ),
        standard="screw_countersunk_torx",
        material="steel",
        colour="#232325",
        finish="black, glossy",
        refs=refs,
        build=["Turn the head.", "Cut the six-lobed socket 0.8 deep."],
        detail=["Black head in a countersink whose rim shines."],
        **kw,
    )


csk(
    "plate_screw",
    "Countersunk Torx screw of the top plate and the channel faders",
    drw(6.14, "PANEL", "countersink, 16 circles; the same on the photo", 0.1),
    photo(5.6, "B13", "head in its countersink", 0.3),
    est(1.7, "M3 countersunk head", 0.2),
    est(2.8, "T10 fits an M3 head", 0.2),
    [
        ("TOP", "sixteen heads"),
        ("B13", "close up"),
        ("B10", "close up with the bright rim"),
        ("SVC", "AB5564, M3 x 12, and AB3329"),
    ],
    maker_part="AB5564, AB3329",
    unknown=["which of the two numbers sits where"],
)
csk(
    "small_screw",
    "Countersunk Torx screw of the crossfader plate and the return faders",
    drw(5.0, "PANEL", "countersink, 8 circles; the same on the photo", 0.1),
    photo(4.6, "B01", "head in its countersink", 0.4),
    est(1.4, "M2.5 countersunk head", 0.3),
    est(2.4, "T8 fits this head", 0.3),
    [("TOP", "eight heads"), ("B01", "crossfader plate"), ("B00", "return faders"), ("PANEL", "circles")],
    unknown=["thread size"],
)
PNH = [[2.67, 0], [2.67, 1.2], [2.1, 1.8], [1.1, 2.15], [0, 2.2]]
P.part(
    "socket_screw",
    "Pan head Torx screw of the rear sockets",
    "screw",
    dict(dia=R_["s_mic2a"].w, h=est(2.2, "M3 pan head", 0.3)),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=est(2.8, "T10", 0.2)),
    profile=dict(
        kind="revolve",
        rz=PNH,
        solids=[dict(rz=PNH), dict(xy=star(2.8, 2.0), h=3, at=[0, 0, 1.2], cut=True)],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.2,
    ),
    standard="screw_pan_torx",
    material="steel",
    colour="#1a1a1c",
    finish="black",
    refs=[("REAR", "fifteen heads"), ("C6", "close up"), ("SILR", "light unit: the same places")],
    detail=["Black head with a six-lobed socket."],
    build=["Turn the head, cut the socket."],
)
P.part(
    "pot_nut",
    "Hexagon nut of the potentiometers",
    "ring",
    dict(dia=drw(12.7, "DRAW", "across corners, 11 across flats", 0.2), h=photo(2.2, "B12", "visible under the tall knob", 0.3)),
    look=dict(type="ring"),
    dims=dict(af=drw(11.0, "DRAW", "across flats", 0.2), washer_dia=est(12.6, "thin edge under the nut", 0.6)),
    profile=dict(
        kind="solids", solids=[dict(xy=c60(cc(11.0)), h=2.2, holes=[circ(7.0)])], base="top plate", c="photo", src="B12", tol=0.3
    ),
    standard="pot_nut_m7_af11",
    material="steel",
    colour="#3a3a3c",
    finish="dark, polished edges that shine",
    refs=[("B12", "under BOOTH"), ("B09", "under the mic EQ"), ("C6", "under the rear row of AUX knobs"), ("DRAW", "side view")],
    detail=["Shows as a dark hexagon with bright edges under every tall knob; under the wide knobs only a low view shows it."],
    build=["Hexagon 11 across flats, 2.2 high, small chamfer."],
    unknown=["washer under it"],
)

P.part(
    "ear_nut",
    "Threaded insert behind each rack ear hole",
    "ring",
    dict(dia=est(6.0, "press nut for the ear screw; only its bright bore shows", 1), h=est(3.0, "press nut", 1)),
    look=dict(type="ring"),
    dims=dict(bore_dia=est(3.4, "M4 thread seen as a bright ring inside the 4 mm hole", 0.4)),
    profile=dict(
        kind="revolve",
        rz=[[1.7, 0], [3.0, 0], [3.0, 3.0], [1.7, 3.0], [1.7, 0]],
        base="inner face of the end wall",
        c="est",
        src="B00",
        tol=1,
    ),
    material="zinc-plated steel",
    colour="#cfcfca",
    finish="bright",
    refs=[
        ("B00", "bright ring in all three holes of the left end"),
        ("B20", "the same, from low down"),
        ("M2R", "MK2, right end"),
    ],
    detail=["Seen from outside: a bright ring just inside the hole."],
    build=["Ring with an M4 thread behind the wall."],
    unknown=["type of insert"],
)

# ---- 6. knobs -----------------------------------------------------------------------------------------------------------------
KT = [
    [5.9, 2.4],
    [6.3, 2.6],
    [6.28, 3.1],
    [6.05, 3.7],
    [5.65, 4.3],
    [5.42, 4.7],
    [5.36, 6.0],
    [5.2, 11.0],
    [5.06, 16.4],
    [4.95, 17.2],
    [4.6, 17.8],
    [3.4, 18.1],
    [0, 18.3],
]
KW = [
    [7.6, 1.4],
    [7.95, 1.6],
    [7.9, 2.6],
    [7.7, 3.9],
    [7.1, 4.8],
    [6.15, 5.6],
    [6.05, 6.0],
    [5.85, 10.0],
    [5.62, 14.0],
    [5.45, 14.6],
    [5.0, 15.0],
    [3.4, 15.2],
    [0, 15.3],
]


def knob(id, name, rz, r_mid, z0, z1, top, fl, skirt, refs, **kw):
    S = [dict(rz=rz)]
    for a in (60, 120, 180, 240, 300):
        x, y = turn([0, -r_mid - 0.32], a)
        S.append(dict(cyl=[1.45, z1 - z0], at=[x, y, z0], cut=True))
    r = rz[-3][0]
    S += [
        dict(box=[1.15, r + 0.4, 0.3], at=[0, -(r + 0.4) / 2 - 0.5, top - 0.32], r=0.5, colour=WHITE),
        dict(box=[1.15, 0.6, top - skirt - 0.7], at=[0, -r_mid + 0.1, skirt], colour=WHITE),
    ]
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=photo(2 * max(q[0] for q in rz), "B07+B12+B16", ON, 0.3),
            h=photo(top, "B12+B07+B16", ON, 0.3),
            top_dia=photo(2 * r, "B12+B07", "rim of the top", 0.3),
        ),
        look=dict(
            type="knob", style="knob_pointer fluted soft-touch", body_color="#1a1a1b", cap_color="#1f1f20", pointer_color=WHITE
        ),
        dims=dict(
            underside_above_plate=photo(rz[0][1], "B12+B07", ON, 0.3),
            body_dia=photo(2 * r_mid, "B12+B07", ON, 0.3),
            pointer_w=photo(1.15, "B12+B07", "white line", 0.15),
            flute_w=drw(1.45, "DRAW", "round-ended flutes", 0.15),
            flute_z0=drw(z0, "DRAW", "lower end", 0.4),
            flute_z1=drw(z1, "DRAW", "upper end", 0.4),
        ),
        profile=dict(
            kind="revolve", rz=rz, solids=S, base="top plate; the skirt hangs above it", c="photo", src="B12+B07+B09+B16", tol=0.3
        ),
        material="plastic with a soft-touch skin",
        colour="#1a1a1b",
        finish="matt soft-touch black, top slightly domed, white pointer let in and a little proud",
        motion=dict(kind="rotate", axis="z", range_deg=photo(300, "TOP", "end marks 150 degrees to each side", 3)),
        mount="push fit on the pot shaft",
        refs=refs,
        build=[
            "Revolve the outline.",
            "Cut five round-ended flutes 60 degrees apart.",
            "Sixth place: the white pointer, from near the centre over the rim and down the side to the skirt.",
        ],
        unknown=["shaft bore"],
        **kw,
    )


knob(
    "knob_tall",
    "Tall knob: AUX, LEVEL, mic EQ, TEMPO, MIX, BOOTH, monitor",
    KT,
    5.2,
    6.4,
    17.3,
    18.3,
    5,
    4.2,
    [
        ("B12", "BOOTH close up: outline, nut, pointer"),
        ("B09", "mic EQ close up"),
        ("B15", "AUX and TEMPO close up"),
        ("DRAW", "side view: the same knob 0.3 lower"),
        ("SVC", "aux knob AJ5386"),
    ],
    maker_part="AJ5386",
    detail=["Flared skirt 12.6, grip 10.8 narrowing to 10.", "The pointer runs over the top and down to the skirt."],
)
knob(
    "knob_wide",
    "Wide knob: channel EQ, LFO DEPTH, RES, FREQ",
    KW,
    5.85,
    8.2,
    14.4,
    15.3,
    5,
    6.0,
    [
        ("B07", "EQ knobs close up"),
        ("B16", "FREQ close up"),
        ("B12", "RES close up"),
        ("DRAW", "side view: the same knob 0.5 higher"),
    ],
    detail=["Wide collar 15.9 with a sloping shoulder, grip 12.1 narrowing to 11.2."],
)
CV = [dict(rz=[[0, -3.0], [4.9, -3.0], [4.85, 2.7], [4.4, 3.2], [3.95, 3.2], [3.85, 3.35], [0, 3.35]])]
for k in range(12):
    x, y = turn([0, 5.35], 30 * k)
    CV.append(dict(box=[1.2, 1.5, 8], at=[x, y, -3.5], turn=30 * k, cut=True))
P.part(
    "curve_knob",
    "Small ribbed knob of XFADE CURVE",
    "knob",
    dict(dia=photo(9.8, "B01+B17", ON, 0.4), h=photo(3.35, "B01", ON + "; foot hidden below the plate", 0.6)),
    look=dict(type="knob", style="small ribbed", body_color="#19191a", cap_color="#202021"),
    dims=dict(
        opening_dia=photo(11.6, "B01+B17", "hole round it", 0.4), top_disc_dia=photo(7.8, "B17", "raised disc of the top", 0.4)
    ),
    profile=dict(kind="solids", solids=CV, base="top plate; the knob starts below it", c="photo", src="B01+B17", tol=0.5),
    material="plastic",
    colour="#19191a",
    finish="satin, fine grain on the top disc; no pointer",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "ordinary pot; no scale is printed", 40)),
    refs=[
        ("B17", "close up"),
        ("B01", "height and hole"),
        ("TOP", "from above"),
        ("DRAW", "side view of the Limited Edition: 5.1 high there"),
    ],
    detail=["Twelve shallow grooves, no pointer, sits in a hole that is wider than the knob."],
    build=["Turn the body, cut twelve grooves.", "Add the raised disc."],
    unknown=["depth below the plate"],
)

# ---- 7. keys, caps, toggles, LEDs -----------------------------------------------------------------------------------------------
KR = [[6.35, -1.5], [7.6, -1.5], [7.6, 0], [8.5, 0], [8.5, 1.2], [8.2, 1.9], [7.6, 2.4], [6.9, 2.6], [6.35, 2.6], [6.35, -1.5]]
KD = [[6.3, -1.0], [6.3, 2.7], [6.0, 3.5], [5.3, 4.3], [4.3, 5.0], [3.1, 5.4], [1.6, 5.55], [0, 5.6]]


def key(id, name, light, where, refs, **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=photo(17.0, "B16+B07", "clear ring", 0.3), h=photo(5.6, "B09+B07", ON, 0.3)),
        look=dict(type="button", style="dome in a clear light ring", light=light, off_color="#b9bcbd"),
        dims=dict(
            opening_dia=est(15.5, "circle under the ring on the panel drawing", 0.4),
            dome_dia=photo(12.7, "B09+B07", ON, 0.2),
            ring_h=photo(2.6, "B09", ON, 0.3),
            ring_edge_r=photo(1.3, "B07", "rounded outer edge", 0.4),
        ),
        profile=dict(
            kind="solids",
            solids=[dict(rz=KR, colour="#c9cccd", alpha=0.55, glow=0.25), dict(rz=KD, colour="#161617")],
            base="top plate",
            c="photo",
            src="B09+B07+B16",
            tol=0.3,
        ),
        material="clear plastic ring, black dome with fine grain",
        colour="#161617 dome, #c9cccd ring",
        finish="ring clear and glossy, dome satin",
        light=dict(colour=light, where=where),
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "key on a tact switch", 0.5)),
        refs=refs,
        detail=[
            "Two small lamps under the ring, front and rear: the ring glows brightest at those two places.",
            "Unlit the ring looks like clear glass.",
        ],
        build=["Turn the ring, clear plastic.", "Turn the dome, fine grain.", "Light the ring from two points."],
        unknown=["how the ring is held"],
        **kw,
    )


key(
    "key_red",
    "Round key, red ring: channel CUE",
    "#ff2a1e",
    "ring glows red",
    [("B07", "close up, off"), ("TOP", "two of four lit"), ("B08", "from above")],
)
key(
    "key_amber",
    "Round key, amber ring: START/STOP, TAP, HPF, BPF, LPF",
    "#ff9a1e",
    "ring glows amber (TAP flashes red on the maker's photo)",
    [("B16", "BPF lit, others off"), ("B15", "START/STOP close up"), ("TOP", "LPF lit")],
    same_as="key_red",
)
key(
    "key_blue",
    "Round key, blue ring: FILTER 1 and 2 on",
    "#3f8cff",
    "ring glows blue",
    [("B17", "close up, off"), ("TOP", "both lit"), ("SILT", "both lit on a used unit")],
    same_as="key_red",
)


def cap(id, name, dia, h, opening, holes, refs):
    r = float(dia) / 2
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        look=dict(type="button", style="plain round push cap", cap_color="#1c1c1d"),
        dims=dict(opening_dia=opening, pressed_h=photo(2.0, "B16", "VCF LINK pressed in", 0.4)),
        profile=dict(
            kind="revolve",
            rz=[[r, -3.0], [r - 0.08, float(h) - 0.35], [r - 0.35, float(h)], [0, float(h)]],
            base="top plate, not pressed",
            c="photo",
            src="B12+B09",
            tol=0.2,
        ),
        material="plastic",
        colour="#1c1c1d",
        finish="satin, fine grain",
        motion=dict(kind="latch", axis="z", travel_mm=photo(2.0, "B16+B12", "out 4.0, in about 2.0", 0.5)),
        refs=refs,
        detail=["Latching push switch: the caps sit loose in their holes and lean up to 0.5 mm to a side."],
        build=["Turn the cap with a 0.35 mm rounded edge."],
        unknown=["stem below the plate"],
    )


cap(
    "cap_small",
    "Small push cap: PRE, MONO, POST EQ, SPLIT CUE, AUX 1, AUX 2",
    photo(4.9, "B12", ON, 0.2),
    photo(4.1, "B12", ON, 0.3),
    photo(6.4, "B05", "hole in the grey plate", 0.3),
    "s",
    [("B12", "MONO and POST EQ close up"), ("B14", "four in a row"), ("B05", "PRE from above"), ("DRAW", "side view: 3.5 there")],
)
cap(
    "cap_large",
    "Large push cap: PHONO/LINE, MIC/RTN, CUE, LFO ON, X2 TEMPO, VCF, MUTE",
    photo(7.0, "B12+B09", ON, 0.2),
    photo(4.0, "B12+B09", ON, 0.3),
    photo(8.2, "B16", "hole in the grey plate", 0.4),
    "m",
    [("B12", "MUTE close up"), ("B09", "CUE close up"), ("B16", "VCF LINK pressed"), ("B18", "LFO ON and X2")],
)
TG = [
    dict(rz=[[2.1, 2.8], [2.8, 2.8], [2.95, 2.6], [2.95, -3], [2.1, -3], [2.1, 2.8]], colour="#d9d2c4", metal=True),
    dict(cyl=[4.2, 0.4], at=[0, 0, 0.4], colour="#1a1713"),
    dict(
        rz=[[0, 0.6], [1.0, 0.6], [1.05, 2.8], [1.2, 6.5], [1.32, 8.3], [1.2, 8.9], [0.8, 9.25], [0, 9.4]],
        colour="#dcd8d0",
        metal=True,
    ),
]
P.part(
    "toggle",
    "Miniature toggle switch: FILTER, XFADE, DUCK",
    "lever",
    dict(dia=photo(5.9, "B07", ON, 0.2), h=photo(9.4, "B07+B09", ON, 0.4)),
    look=dict(type="switch", style="toggle: nickel bush and lever"),
    dims=dict(
        opening_dia=photo(7.2, "B07", "hole in the plate", 0.3),
        bush_h=photo(2.8, "B07", ON, 0.2),
        bush_bore=photo(4.2, "B07", "inside of the bush", 0.3),
        lever_tip_dia=photo(2.65, "B07", ON, 0.2),
        lever_foot_dia=photo(2.1, "B07", "at the bush", 0.3),
    ),
    profile=dict(kind="solids", solids=TG, base="top plate, lever upright", c="photo", src="B07", tol=0.3),
    material="brass, nickel plated",
    colour="#d9d2c4",
    finish="bright nickel, warm tone",
    motion=dict(
        kind="toggle",
        tilt_deg=est(12, "lever in its end places on the flat photo", 4),
        positions="FILTER: 1 / off / 2; XFADE: X / off / Y (left, middle, right); DUCK: off / on (rear, front)",
    ),
    refs=[
        ("B07", "four close up"),
        ("B09", "two DUCK switches"),
        ("TOP", "levers from above"),
        ("C2", "a used unit"),
        ("DRAW", "side view: only the lever, 7 high there"),
    ],
    detail=["Smooth round bush without a nut, a wide dark bore, a lever with a ball-shaped end."],
    build=["Turn the bush, bore 4.2.", "Turn the lever, thinner at its foot."],
    unknown=["switch body below the plate"],
)
dome = lambda r, h: [[r, -1.5], [r, h - r * 0.8], [r * 0.93, h - r * 0.45], [r * 0.7, h - r * 0.16], [r * 0.35, h - 0.05], [0, h]]


def led(id, name, off, light, refs, dia=3.0, h=2.2, **kw):
    P.part(
        id,
        name,
        "led",
        dict(
            dia=photo(dia, "TOP+B13", "lens", 0.2),
            h=photo(h, "B13+B12", ON if dia > 4 else "a dome that stands out by about two thirds of its width", 0.4),
        ),
        look=dict(type="led", light=light, off_color=off),
        dims=dict(opening_dia=photo(dia + 0.35, "B13", "hole", 0.2)),
        profile=dict(kind="revolve", rz=dome(dia / 2, h), base="top plate", c="photo", src="B13", tol=0.3),
        light=dict(colour=light, where="the whole lens"),
        material="epoxy lens",
        colour=off,
        finish="clear, glossy" if "clear" in name else "tinted, glossy",
        refs=refs,
        detail=["Round lens through its own hole, no bezel."],
        build=["Cylinder with a domed end, clear or tinted."],
        **kw,
    )


led(
    "led_red",
    "3 mm LED, red lens: +10 dB, LFO ON, X2, VCF, mic CUE, MUTE",
    "#b3170f",
    "#ff2418",
    [("B13", "main meter, off"), ("B12", "MUTE"), ("TOP", "lit")],
)
led(
    "led_clear",
    "3 mm LED, clear lens: +6, +3 and 0 dB, lit light blue",
    "#dfe1e2",
    "#6f8cff",
    [("B13", "main meter, off"), ("TOP", "lit blue"), ("B10", "channel meters")],
)
led(
    "led_green",
    "3 mm LED, green lens: -3 to -20 dB and the four crossfader lamps",
    "#1f9a3c",
    "#c8e63c",
    [("B13", "main meter, off"), ("TOP", "lit, yellow-green on this photo"), ("B04", "crossfader lamps")],
)
led(
    "led_white",
    "3 mm LED, clear lens, lit yellow: PHONO/LINE, MIC/RTN, ON/PK",
    "#dfe1e2",
    "#ffe21e",
    [("TOP", "lit yellow"), ("B09", "ON/PK, off"), ("B15", "PHONO/LINE, off")],
    same_as="led_clear",
)
P.part(
    "led_cue_active",
    "5 mm LED: CUE ACTIVE",
    "led",
    dict(dia=photo(5.8, "B12", "foot flange; lens 5", 0.3), h=photo(3.7, "B12", ON, 0.4)),
    look=dict(type="led", light="#ff4a1e", off_color="#a3140f"),
    dims=dict(lens_dia=drw(5.15, "PANEL", "circle", 0.15), opening_dia=est(5.6, "the flange fills the hole", 0.4)),
    profile=dict(
        kind="revolve",
        rz=[[2.9, -1], [2.9, 0.5], [2.55, 0.9], [2.5, 2.0], [2.2, 2.9], [1.5, 3.5], [0.7, 3.68], [0, 3.7]],
        base="top plate",
        c="photo",
        src="B12",
        tol=0.4,
    ),
    light=dict(colour="#ff4a1e", where="the whole lens"),
    material="red epoxy lens",
    colour="#a3140f",
    finish="clear red, glossy",
    refs=[("B12", "close up, off"), ("TOP", "lit"), ("PANEL", "circle")],
    detail=["Larger than all other lamps; a small flange shows at its foot."],
    build=["Turn the lens with its foot flange."],
)

# ---- 8. faders -----------------------------------------------------------------------------------------------------------------
CN = [
    [-4.85, 0.8],
    [4.85, 0.8],
    [4.8, 1.6],
    [4.3, 6.0],
    [3.75, 11.0],
    [3.5, 13.6],
    [3.0, 14.8],
    [2.3, 15.3],
    [-2.3, 15.3],
    [-3.0, 14.8],
    [-3.5, 13.6],
    [-3.75, 11.0],
    [-4.3, 6.0],
    [-4.8, 1.6],
]
CWD = [
    [-10.0, 0.8],
    [10.0, 0.8],
    [9.95, 2.0],
    [9.75, 12.5],
    [9.55, 14.2],
    [8.9, 15.2],
    [7.8, 15.5],
    [4.0, 15.3],
    [0, 15.2],
    [-4.0, 15.3],
    [-7.8, 15.5],
    [-8.9, 15.2],
    [-9.55, 14.2],
    [-9.75, 12.5],
    [-9.95, 2.0],
]
CAP = dict(
    w=photo(20.0, "B10+DRAW", ON, 0.2),
    d=photo(9.7, "B10+DRAW", ON, 0.3),
    h=photo(15.5, "B10+DRAW", ON, 0.3),
    color="#1a1a1b",
    finish="satin",
    line=True,
    line_color=WHITE,
)
P.part(
    "fader_cap",
    "Fader cap, the same on the four channels and on the crossfader",
    "fader_cap",
    dict(cap=CAP),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=drw(0.8, "DRAW", "front view", 0.3),
        top_d=photo(6.0, "B10", "near the top", 0.4),
        top_w=photo(18.9, "B10+DRAW", "near the top", 0.3),
        line_w=photo(1.0, "B10", "white line", 0.15),
        dish=photo(0.3, "B10+DRAW", "the top sags in the middle", 0.2),
    ),
    profile=dict(kind="two outlines", wide=CWD, narrow=CN, base="top plate", c="photo", src="B10+DRAW", tol=0.3),
    material="plastic with a soft-touch skin",
    colour="#1a1a1b",
    finish="satin black, white line over the top and down both short ends",
    maker_part="AJ5320",
    motion=dict(kind="slide", travel_mm=est(60, "slot 73 less cap and stem; channel faders of this class", 4)),
    detail=[
        "The broad faces lean toward each other and are slightly hollow; the foot flares out to 9.7.",
        "The maker's sign is pressed into the broad face that looks to the player. Leave it blank.",
    ],
    refs=[
        ("B10", "four caps close up"),
        ("DRAW", "front and side view of the same cap"),
        ("B08", "from above"),
        ("FCF", "the spare cap"),
        ("SVC", "fader knob AJ5320"),
    ],
    build=[
        "Loft from the 20 x 9.7 foot to the 18.9 x 6 top.",
        "Dish the top by 0.3 mm, round the corners.",
        "White line 1.0 wide over the top and down both ends.",
    ],
    unknown=["stem under the cap"],
)
SAD = [
    [-12.2, 1.8],
    [12.2, 1.8],
    [13.0, 4.4],
    [12.4, 7.0],
    [11.2, 10.6],
    [10.2, 11.7],
    [9.0, 11.8],
    [7.6, 11.1],
    [5.8, 9.6],
    [4.4, 8.9],
    [0, 8.6],
    [-4.4, 8.9],
    [-5.8, 9.6],
    [-7.6, 11.1],
    [-9.0, 11.8],
    [-10.2, 11.7],
    [-11.2, 10.6],
    [-12.4, 7.0],
    [-13.0, 4.4],
]
RCAP = dict(
    w=photo(11.6, "B09", ON, 0.4),
    d=photo(26.0, "B09+DRAW", ON, 0.5),
    h=photo(11.8, "B09", ON, 0.5),
    color="#1a1a1b",
    finish="satin",
    line=True,
    line_color=WHITE,
)
P.part(
    "saddle_cap",
    "Saddle cap of the two mic / return faders",
    "fader_cap",
    dict(cap=RCAP),
    look=dict(type="channel_fader", style="saddle"),
    dims=dict(
        base_above_panel=photo(1.8, "B09+B01", ON, 0.6),
        dip_h=photo(8.6, "B09", "middle of the saddle", 0.6),
        line_w=photo(0.9, "B09", "white line across the middle and down both sides", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(side=SAD, w=11.4, round=0.4)]
        + [dict(box=[11.5, 0.9, 6.7], at=[0, 0, 2.0], colour=WHITE)]
        + [
            dict(box=[11.3, 0.3, 0.25], at=[0, s * q, 8.85 + 0.35 * (q > 3)], colour="#0c0c0d")
            for s in (-1, 1)
            for q in (2.3, 4.2)
        ],
        base="top plate; y toward the player",
        c="photo",
        src="B09",
        tol=0.5,
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black with fine grain; white line; two fine grooves on each side of it",
    maker_part="AJ6692",
    motion=dict(kind="slide", travel_mm=est(60, "slot 66 long", 4)),
    refs=[("B09", "both close up"), ("B01", "from the front"), ("B20", "from low down"), ("SVC", "slider knob AJ6692")],
    detail=["Long axis along the travel; two high rounded ends with a finger dip between them."],
    build=[
        "Extrude the side outline 11.4 wide.",
        "White line across the dip and down both sides.",
        "Two fine grooves on each side.",
    ],
    unknown=["stem under the cap"],
)
P.part(
    "fader_body",
    "Slide pot under a channel fader slot: the bright strip that shines through",
    "other",
    dict(
        w=est(8.0, "slim slide pot of this class", 2),
        d=est(76, "screws 80 apart less their heads", 4),
        h=est(10, "body of a slim slide pot", 3),
    ),
    look=dict(type="fader"),
    dims=dict(screw_spacing=photo(80.0, "TOP", "237.13 to 317.13", 0.1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[8, 74, 7], at=[0, 0, -12], colour="#c9c2b2", metal=True),
            dict(box=[2.0, 72, 0.6], at=[0.6, 0, -4.6], colour="#e2dccd", metal=True),
        ],
        base="top plate",
        c="est",
        src="B08",
        tol=2,
    ),
    material="steel cover",
    colour="#c9c2b2",
    finish="bright, warm",
    maker_part="AI5326",
    refs=[("B08", "bright strip in the slots"), ("B10", "close up"), ("SVC", "channel fader AI5326")],
    detail=["Under light from the front the slot shines like brass; from straight above it is black."],
    build=["Bright strip 4 to 5 mm below the slot."],
    unknown=["maker, type and size of the hidden body"],
)
P.part(
    "return_body",
    "Slide pot under a return fader slot",
    "other",
    dict(
        w=est(9.0, "slim slide pot of this class", 2),
        d=est(66, "between its screws", 4),
        h=est(10, "body of a slim slide pot", 3),
    ),
    look=dict(type="fader"),
    dims=dict(screw_spacing=photo(71.0, "TOP", "240.11 to 311.11", 0.1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9, 66, 7], at=[0, 0, -11], colour="#2b2829"),
            dict(box=[0.5, 66, 0.4], at=[0, 0, -3.9], colour="#0a0a0a"),
        ],
        base="top plate",
        c="est",
        src="B09",
        tol=2,
    ),
    material="dark dust strip on a slide pot",
    colour="#2b2829",
    finish="matt dark grey with a slit in the middle",
    refs=[("B09", "dark strip with a slit close up"), ("B00", "both slots")],
    detail=["A dark dust strip with a slit closes these two slots; the channel slots have none."],
    build=["Dark strip 4 mm below the plate with a narrow slit."],
    unknown=["maker, type and size"],
)
P.part(
    "xfader_body",
    "Penny+Giles crossfader below its plate",
    "other",
    dict(
        w=est(75, "screws 65 apart plus the ends", 4),
        d=est(12, "seen on the spare part photo", 3),
        h=est(38, "seen on the spare part photo", 6),
    ),
    look=dict(type="fader"),
    dims=dict(screw_spacing=photo(65.0, "TOP", "128.2 to 193.2", 0.15), travel=pub(45, "PG", "listed as a 45 mm fader")),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[75, 12, 34], at=[0, 0, -39], colour="#8f9194", metal=True),
            dict(box=[52, 3.0, 0.4], at=[0, 0, -4.8], colour="#0a0a0b"),
        ],
        base="crossfader plate",
        c="est",
        src="PG",
        tol=4,
    ),
    material="steel cover",
    colour="#8f9194",
    finish="bright steel; its slot is dark",
    motion=dict(kind="slide", axis="x", travel_mm=pub(45, "PG", "listed as a 45 mm fader")),
    refs=[("PG", "the spare fader"), ("TOP", "slot and screws"), ("B08", "slot from above")],
    detail=["Two small copper-coloured stops show in the slot beside the cap on the maker's photo."],
    build=["Dark channel under the slot, steel body below."],
    unknown=["body size: the spare part photo has no scale"],
)

# ---- 9. sockets ----------------------------------------------------------------------------------------------------------------
P.part(
    "jack_top",
    "6.35 mm headphone socket with washer and hexagon nut",
    "socket",
    dict(dia=drw(15.5, "PANEL+DRAW", "black washer", 0.2), h=photo(4.3, "B01+DRAW", ON, 0.4)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        nut_af=photo(11.9, "B01+C3", "across flats", 0.4),
        bore_dia=drw(6.7, "PANEL", "bore", 0.2),
        washer_h=photo(2.4, "B01+DRAW", ON, 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[7.75, 0], [7.75, 1.2], [6.9, 2.4], [0, 2.4]], colour="#1a1a1b"),
            dict(xy=c60(cc(11.9)), h=1.9, at=[0, 0, 2.4], colour="#d6d4cc", metal=True),
            dict(cyl=[6.7, 16], at=[0, 0, -9], cut=True),
            dict(cyl=[6.7, 0.4], at=[0, 0, -9], colour="#050505"),
        ],
        base="top plate",
        c="photo",
        src="B01+DRAW",
        tol=0.4,
    ),
    standard="jack_6_35_nut",
    material="nickel-plated nut on a black plastic washer",
    colour="#d6d4cc nut, #1a1a1b washer",
    finish="bright nickel",
    refs=[("B01", "from the front"), ("B00", "from the left"), ("C3", "a used unit"), ("DRAW", "side view")],
    detail=["Thick black washer with a sloping edge under the nut."],
    build=["Turn the washer.", "Hexagon nut 1.9 high with a chamfered bore."],
)
P.part(
    "jack_35",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=drw(6.2, "PANEL", "ring", 0.15), h=photo(0.6, "B01+DRAW", "low ring", 0.3)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(bore_dia=drw(4.3, "PANEL", "bore with its bevel", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[1.9, -4], [3.1, -4], [3.1, 0.4], [2.9, 0.6], [2.3, 0.6], [1.9, 0.2], [1.9, -4]], colour="#d9d5cb", metal=True
            ),
            dict(cyl=[3.8, 0.3], at=[0, 0, -4], colour="#050505"),
        ],
        base="top plate",
        c="drw",
        src="PANEL",
        tol=0.2,
    ),
    standard="jack_3_5_thread",
    material="nickel-plated bush",
    colour="#d9d5cb",
    finish="bright nickel",
    refs=[("PANEL", "circles"), ("B01", "from the front"), ("C3", "a used unit")],
    detail=["Smooth round ring, no nut outside."],
    build=["Low ring 6.2 wide."],
)
BL = photo(10.0, "B04+B05+C6", "gold barrel; its end hides under the cap, 9.3 to 10 seen", 0.8)
P.part(
    "rca_input",
    "RCA socket of the inputs, long gold barrel",
    "socket",
    dict(dia=R_["line4l"].w, protrude=BL),
    look=dict(type="socket", style="rca_gold"),
    dims=dict(
        barrel_dia=photo(8.6, "REAR+B05", "outer edge of the gold ring", 0.3),
        bore_dia=photo(5.4, "REAR", "inside of the ring", 0.4),
        pair_pitch=photo(14.25, "REAR", "left to right, four pairs", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=ring(4.4, 5.85, -1, 1.0), colour="#232427"),
            dict(
                rz=[[2.7, 9.4], [3.2, 10.0], [3.9, 10.0], [4.3, 9.6], [4.3, 0], [2.7, 0], [2.7, 9.4]],
                colour="#d8b66a",
                metal=True,
            ),
            dict(cyl=[5.4, 0.5], at=[0, 0, 3.0], colour="#141414"),
        ],
        base="rear wall",
        c="photo",
        src="REAR+B05",
        tol=0.5,
    ),
    standard="rca_jack_long_gold",
    material="gold-plated barrel in a dark plastic collar",
    colour="#d8b66a barrel, #232427 collar",
    finish="polished gold, four fine slots in the barrel",
    refs=[("REAR", "sixteen straight on"), ("B05", "barrels from above"), ("C6", "close up at an angle"), ("SILR", "light unit")],
    detail=["The barrel is split by four fine slots with a small round eye at the end of each."],
    build=["Collar 11.8 wide, 1 high.", "Barrel 8.6 x 10 with four slots.", "Dark insulator inside."],
    unknown=["true length under the phono caps"],
)
for id, tone, ins, more in (
    ("rca_record_white", "white", "#ece6d6", {}),
    ("rca_record_red", "red", "#c8323a", dict(same_as="rca_record_white")),
):
    P.part(
        id,
        f"RCA socket of RECORD, {tone} insert",
        "socket",
        dict(dia=R_["rc_recl"].w, protrude=photo(6.5, "C6+REAR", "barrel; 5 to 8 from the two pictures", 1.5)),
        look=dict(type="socket", style="rca_gold"),
        dims=dict(
            barrel_dia=R_["rb_recl"].w,
            insert_dia=photo(5.6, "REAR", "white or red ring", 0.3),
            pin_dia=photo(2.6, "REAR", "dark hole", 0.4),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=ring(4.0, 5.2, -1, 0.8), colour="#1b1b1d"),
                dict(
                    rz=[[2.8, 6.0], [3.2, 6.5], [3.7, 6.5], [3.96, 6.2], [3.96, 0], [2.8, 0], [2.8, 6.0]],
                    colour="#d8b66a",
                    metal=True,
                ),
                dict(rz=ring(1.3, 2.8, 0, 5.7), colour=ins),
                dict(cyl=[2.6, 0.4], at=[0, 0, 0], colour="#0a0a0a"),
            ],
            base="rear wall",
            c="photo",
            src="REAR",
            tol=0.5,
        ),
        standard="rca_jack_pcb",
        material="gold-plated barrel, " + tone + " insert",
        colour=f"#d8b66a barrel, {ins} insert",
        finish="polished gold",
        refs=[("REAR", "both straight on"), ("C6", "close up at an angle"), ("SILR", "light unit")],
        detail=["Left has a white insert, right a red one."],
        build=["Barrel with a coloured insert flush inside."],
        unknown=["barrel length"],
        **more,
    )
P.part(
    "phono_cap",
    "Black shorting cap on the phono inputs",
    "other",
    dict(
        dia=photo(11.6, "B05+REAR", "head", 0.3),
        h=photo(11.0, "B05+B04", "from the end of the barrel to 20.7 behind the wall", 0.6),
    ),
    look=dict(type="cap"),
    dims=dict(neck_dia=photo(8.8, "B05", "neck", 0.3), foot_dia=photo(11.1, "B05", "foot ring", 0.3)),
    profile=dict(
        kind="revolve",
        rz=[
            [4.4, 0],
            [5.4, 0],
            [5.55, 0.5],
            [5.55, 3.0],
            [5.2, 3.6],
            [4.5, 3.9],
            [4.4, 4.4],
            [4.4, 5.8],
            [4.7, 6.5],
            [5.5, 7.3],
            [5.8, 8.3],
            [5.7, 9.5],
            [5.1, 10.4],
            [4.0, 10.9],
            [0, 11.0],
        ],
        base="end of the RCA barrel",
        c="photo",
        src="B05",
        tol=0.4,
    ),
    material="soft black plastic",
    colour="#2c2d2f",
    finish="satin",
    refs=[("B05", "eight from above"), ("REAR", "eight from behind"), ("C6", "close up"), ("M2B", "the same cap on the MK2")],
    detail=["Eight are supplied: one for each unused phono input. Turned like a small bollard: foot ring, neck, rounded head."],
    build=["Turn the outline."],
    unknown=["pin inside"],
)
P.part(
    "jack_rear",
    "6.35 mm socket with hexagon nut",
    "socket",
    dict(
        dia=photo(12.7, "REAR+C6", "nut across corners", 0.4),
        protrude=drw(5.9, "DRAW", "side view; the same on the MK2 from below", 0.4),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        nut_af=photo(11.0, "REAR", "across flats, corrected for its distance", 0.4),
        nut_h=photo(2.2, "M2B", "nut", 0.4),
        bush_dia=photo(8.9, "REAR", "bush", 0.3),
        bore_dia=R_["jk_mix2l"].w,
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=c60(cc(11.0)), h=2.2, colour="#d3cfc4", metal=True),
            dict(cyl=[8.9, 5.9], at=[0, 0, 0], bevel=0.4, colour="#d3cfc4", metal=True),
            dict(cyl=[7.04, 16], at=[0, 0, -9], cut=True),
            dict(cyl=[7.0, 0.4], at=[0, 0, -9], colour="#0a0c0b"),
        ],
        base="rear wall",
        c="photo",
        src="REAR+DRAW",
        tol=0.4,
    ),
    standard="jack_6_35_nut",
    material="nickel-plated bush and nut",
    colour="#d3cfc4",
    finish="bright nickel",
    refs=[
        ("REAR", "twelve straight on"),
        ("C6", "close up at an angle"),
        ("DRAW", "how far they stand out"),
        ("M2B", "from below"),
    ],
    detail=["Thin hexagon nut on a smooth round bush; every nut is turned to another angle."],
    build=["Nut 11 across flats, 2.2 high.", "Bush 8.9 x 5.9, bore 7.0."],
)
XLRP = lambda s: [
    dict(cyl=[2.4, 11], at=[x, y, -12], bevel=0.7, colour="#d9b45a", metal=True) for x, y in ((-4.05, 0), (4.05, 0), (0, 4.05))
]
P.part(
    "xlr_male",
    "XLR male output",
    "socket",
    dict(dia=R_["xm_mix1l"].w, protrude=est(1.5, "collar of an A series socket on a 1.5 mm wall", 0.6)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(bore_dia=photo(15.9, "REAR", "inside of the collar", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[7.95, 1.5], [11.3, 1.5], [11.7, 1.1], [11.7, -13], [7.95, -13], [7.95, 1.5]], colour="#1d1d1f"),
            dict(cyl=[16.4, 1.0], at=[0, 0, -13], colour="#17171a"),
        ]
        + XLRP(1)
        + [dict(cyl=[1.8, 4], at=[5.6, -5.8, -1.5], cut=True)],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    standard="xlr_male_pcb_neutrik_a",
    material="black plastic, gold pins",
    colour="#1d1d1f",
    finish="satin",
    refs=[("REAR", "both straight on"), ("C6", "at an angle"), ("SILR", "light unit")],
    detail=["The connector maker's name on the floor of the cup is left out."],
    build=["Collar ring, floor, three pins."],
    unknown=["how far the collar stands out"],
)
P.part(
    "xlr_female",
    "XLR female microphone input",
    "socket",
    dict(dia=R_["xf_mic1"].w, protrude=est(1.5, "collar of an A series socket on a 1.5 mm wall", 0.6)),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(insert_dia=photo(15.4, "REAR", "insert", 0.4), bore_dia=photo(20.0, "REAR", "inside of the collar", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[9.9, 1.5], [11.2, 1.5], [11.58, 1.1], [11.58, -13], [9.9, -13], [9.9, 1.5]], colour="#1b1b1d"),
            dict(cyl=[19.8, 0.6], at=[0, 0, -12], colour="#0b0b0c"),
            dict(cyl=[15.4, 12.0], at=[0, 0, -11.5], bevel=0.3, colour="#1e1e20"),
        ]
        + [dict(cyl=[2.7, 9], at=[x, y, -7], cut=True) for x, y in ((-4.05, 0), (4.05, 0), (0, 4.05))]
        + [dict(box=[6.5, 2.6, 9], at=[0, -9.6, -7.6], r=0.4, colour="#242426")],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    standard="xlr_female_pcb_neutrik_a",
    material="black plastic",
    colour="#1b1b1d",
    finish="satin",
    refs=[("REAR", "both straight on"), ("C6", "close up at an angle"), ("SILR", "light unit")],
    detail=["Release tab at the top, three contact holes, the connector maker's name is left out."],
    build=["Collar ring, insert, three holes, release tab."],
    unknown=["how far the collar stands out"],
)
P.part(
    "midi_din",
    "5-pin DIN socket, MIDI OUT",
    "socket",
    dict(dia=R_["din"].w, protrude=est(0.8, "metal ring just proud of the wall", 0.5)),
    look=dict(type="socket", style="din5"),
    dims=dict(
        insert_dia=photo(13.6, "REAR", "black insert", 0.3),
        pin_circle_dia=photo(7.5, "REAR", "five holes on a half circle, turned a quarter to the right", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=ring(7.0, 7.97, -9, 0.8), colour="#c9c6be", metal=True),
            dict(cyl=[14.0, 8.0], at=[0, 0, -8.6], colour="#161618"),
        ]
        + [
            dict(
                cyl=[1.6, 6],
                at=[round(3.75 * math.cos(math.radians(a)), 3), round(3.75 * math.sin(math.radians(a)), 3), -4],
                cut=True,
            )
            for a in (-90, -45, 0, 45, 90)
        ]
        + [dict(box=[1.6, 2.0, 6], at=[-6.0, 0, -4], cut=True)],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.3,
    ),
    standard="din_5_180",
    material="nickel-plated ring, black insert",
    colour="#161618 insert, #c9c6be ring",
    finish="satin insert, bright ring",
    refs=[("REAR", "straight on"), ("SILR", "light unit"), ("C5", "a used unit")],
    detail=["The socket is turned: its key notch points to the left as you look at the rear."],
    build=["Ring, insert, five holes on a half circle, key notch."],
    unknown=["how far the ring stands out"],
)
IW, IH = R_["iec"].w, R_["iec"].h
P.part(
    "iec_inlet",
    "Mains inlet IEC C14",
    "socket",
    dict(w=IW, hgt=IH, protrude=est(1.8, "rounded flange in front of the wall", 0.6)),
    look=dict(type="socket", style="iec_c14"),
    dims=dict(cup_w=photo(23.6, "REAR", "inner cup", 0.5), cup_h=photo(16.4, "REAR", "inner cup", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0.6, 0], [0, 0.4], [0, 1.0], [0.9, 1.8]], w=32.0, d=23.5, r=4.2),
            dict(
                xy=[[-11.8, -8.2], [11.8, -8.2], [11.8, 3.4], [7.2, 8.2], [-7.2, 8.2], [-11.8, 3.4]],
                h=20,
                at=[0, 0, -14],
                cut=True,
            ),
            dict(
                xy=[[-11.8, -8.2], [11.8, -8.2], [11.8, 3.4], [7.2, 8.2], [-7.2, 8.2], [-11.8, 3.4]],
                h=0.5,
                at=[0, 0, -14.4],
                colour="#1b1b1d",
            ),
        ]
        + [
            dict(box=[2.0, 4.0, 11], at=[x, y, -14], colour="#d8d6cf", metal=True)
            for x, y in ((-7.0, -1.6), (7.0, -1.8), (0, 2.0))
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    standard="iec_60320_c14",
    material="black plastic, metal blades",
    colour="#28282a",
    finish="satin",
    refs=[("REAR", "straight on"), ("SILR", "light unit"), ("C5", "a used unit")],
    detail=["Screwed left and right with two black pan head screws."],
    build=["Rounded flange, cup with two cut corners, three blades."],
    unknown=["how far the flange stands out"],
)
P.part(
    "fuse_holder",
    "Fuse holder with screw cap",
    "socket",
    dict(dia=R_["fuse"].w, protrude=est(2.5, "flat round cap", 0.8)),
    look=dict(type="socket", style="fuse_holder"),
    dims=dict(
        cap_dia=R_["fuse_in"].w,
        slot_w=photo(7.4, "REAR", "wide shallow slot", 0.5),
        slot_h=photo(2.6, "REAR", "wide shallow slot", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[14.17, 1.5], bevel=0.4),
            dict(cyl=[10.6, 2.5], bevel=0.3),
            dict(rz=ring(4.7, 5.0, 2.2, 3), cut=True),
            dict(box=[7.4, 2.6, 2], at=[0, 0, 1.6], cut=True),
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    standard="fuse_holder_5x20",
    material="black plastic",
    colour="#202022",
    finish="satin, moulded words on the cap",
    refs=[("REAR", "straight on"), ("SILR", "light unit"), ("C5", "a used unit")],
    detail=["Two dark bayonet gaps, at the upper left and the lower right of the cap."],
    build=["Flange, cap, slot."],
    unknown=["how far it stands out"],
)
P.part(
    "power_button",
    "Round power push button",
    "button",
    dict(
        dia=photo(10.2, "REAR", "cap; hole 10.97", 0.3),
        protrude=est(3.5, "stands out like the caps on the top; not seen from the side on an original", 1.5),
    ),
    look=dict(type="button", style="round push"),
    dims=dict(hole_dia=R_["power"].w),
    profile=dict(
        kind="revolve", rz=[[5.1, -4], [5.05, 3.0], [4.6, 3.5], [0, 3.5]], base="rear wall", c="photo", src="REAR", tol=0.6
    ),
    material="black plastic",
    colour="#1c1c1e",
    finish="satin",
    motion=dict(kind="latch", axis="-y", travel_mm=est(2, "latching push switch", 1)),
    refs=[("REAR", "straight on"), ("SILR", "light unit"), ("C5", "a used unit")],
    detail=["Out is off, in is on; both signs are printed beside it."],
    build=["Turn the cap with a rounded edge."],
    unknown=["how far it stands out"],
)
EP = [
    [5.5, 0],
    [5.5, 1.6],
    [4.7, 1.9],
    [4.7, 4.8],
    [4.95, 5.0],
    [4.95, 6.6],
    [4.7, 6.8],
    [4.7, 9.6],
    [5.9, 9.8],
    [6.0, 10.2],
    [6.0, 13.0],
    [5.7, 13.4],
    [2.3, 13.5],
    [2.2, 17.2],
    [1.8, 17.6],
    [0, 17.6],
]
P.part(
    "earth_post",
    "Earth post with knurled nut",
    "terminal",
    dict(dia=photo(12.0, "B05+REAR", "knurled nut", 0.3), protrude=photo(17.6, "B04+B05+DRAW", "tip of the stud", 0.4)),
    look=dict(type="terminal", style="ground_post"),
    dims=dict(
        stud_dia=photo(4.4, "B05", "threaded stud", 0.3),
        body_dia=photo(9.4, "B05", "body", 0.3),
        flange_dia=photo(11.0, "B05", "flange on the wall", 0.4),
        nut_y0=photo(9.8, "B04+B05", "nut starts", 0.5),
        nut_y1=photo(13.5, "B04+B05", "nut ends", 0.5),
    ),
    profile=dict(kind="revolve", rz=EP, base="rear wall", c="photo", src="B05+B04", tol=0.4),
    standard="ground_terminal_knurled",
    material="brass, nickel plated",
    colour="#d5d2ca",
    finish="bright, straight knurl on the nut",
    refs=[
        ("B05", "from above"),
        ("REAR", "straight on"),
        ("C6", "close up at an angle"),
        ("DRAW", "side view: stud ends at 17.7"),
    ],
    detail=["Two fine grooves run round the body."],
    build=["Turn the outline.", "Knurl the nut.", "Thread on the last 4 mm."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(w=R_["label"].w, hgt=R_["label"].h, protrude=est(0.1, "paper or foil label", 0.05)),
    look=dict(type="label"),
    material="white label",
    colour="#f2f2f0",
    finish="matt, grey figures",
    refs=[("REAR", "serial X92/X 644312; leave it blank in the model"), ("SILR", "light unit, other number")],
    detail=["Leave the number out."],
    build=["Thin white rectangle."],
)

# ---- 10. places: case ------------------------------------------------------------------------------------------------------------
P.place("case_pan", "body", 160.0, 179.0, FOOT)
P.place("top_cover", "cover", 160.0, 179.0, H - PLATE)
P.place(
    "xfader_plate",
    "xfader_plate",
    photo(160.0, "TOP", "middle", 0.1),
    photo(340.53, "TOP", "middle", 0.1),
    float(H) - 2.3,
    parent="cover",
)
for n, (sd, x, ax) in enumerate((("left", 1.5, (1, 0, 0)), ("right", 318.5, (-1, 0, 0)))):
    for i, y in enumerate((61.0, 179.5, 297.8)):
        P.place(
            "ear_nut",
            f"ear_nut_{sd}_{i + 1}",
            x,
            photo(y, "B00+M2R", "hole centre", 0.4),
            photo(70.0, "B00", "hole centre", 0.4),
            axis=ax,
            parent="body",
        )
for i, x in enumerate((50.0, 270.6)):
    for j, y in enumerate((49.4, 308.5)):
        P.place(
            "foot",
            f"foot_{'lr'[i]}{'rf'[j]}",
            photo(x, "M2B", "foot centre on the MK2; an original shows the same corners", 0.7),
            photo(y, "M2B", "foot centre", 0.7),
            0,
            parent="body",
        )
PL = lambda v: drw(v, "PANEL", "circle on the panel drawing, the same on the flat photo of the original", 0.15)
for i, (x, y) in enumerate(((60, 6), (260, 6), (6, 60), (314, 60), (6, 298), (314, 298.1), (60, 352), (260, 352))):
    P.place("plate_screw", f"plate_screw_{i + 1}", PL(x), PL(y), float(H) - 1.9, face="top", parent="cover")
for n in range(4):
    for s, y in (("rear", 237.13), ("front", 317.13)):
        P.place(
            "plate_screw",
            f"fader_{n + 1}_screw_{s}",
            PL(round(116.95 + 35 * n, 2)),
            PL(y),
            float(H) - 1.9,
            face="top",
            parent="cover",
        )
for n, x in ((1, 23.05), (2, 46.06)):
    for s, y in (("rear", 240.11), ("front", 311.11)):
        P.place("small_screw", f"return_{n}_screw_{s}", PL(x), PL(y), float(H) - 1.6, face="top", parent="cover")
for i, x in enumerate(PSX):
    P.place("small_screw", f"xfader_screw_{i + 1}", PL(x), PL(340.8), float(H) - 1.9, face="top", parent="cover")
for k in (
    "rs1",
    "rs2",
    "rs3",
    "rs4",
    "s_rec",
    "s_iecl",
    "s_iecr",
    "s_m1la",
    "s_m1lb",
    "s_m1ra",
    "s_m1rb",
    "s_mic1a",
    "s_mic1b",
    "s_mic2a",
    "s_mic2b",
):
    P.place(
        "socket_screw",
        "rear_screw_" + k.replace("s_", ""),
        photo(round(U(k), 2), "REAR", "head centre", 0.25),
        0,
        photo(round(V(k), 2), "REAR", "head centre", 0.25),
        face="rear",
        parent="body",
    )


# ---- 11. places: top controls ------------------------------------------------------------------------------------------------------
def nut(id, x, y):
    P.place("pot_nut", id.replace(".", "_") + "_nut", x, y, H, face="top", parent="cover")


C = lambda x, y: (
    drw(x, "PANEL", "circle on the panel drawing, checked on the printed scale of the original (within 0.15)", 0.15),
    drw(y, "PANEL", "circle on the panel drawing, checked on the printed scale of the original (within 0.15)", 0.15),
)
SC = lambda kind: dict(kind=kind, from_deg=-150, to_deg=150)
rel = lambda p: (T[p].x, T[p].y)


def kn(part, id, x, y, g, name, lab, kind="ticks"):
    P.put(part, id, C(x, y), g, name, **({"label": lab} if lab else {}), scale=SC(kind))
    nut(id, *C(x, y))


for n in (1, 2, 3, 4):
    d, g = 35.0 * (n - 1), f"channel_{n}"
    f = lambda v: round(v + d, 2)
    kn("knob_tall", f"ch{n}.aux1", f(112), 24.1, g, f"Channel {n} aux 1 level", "AUX 1")
    kn("knob_tall", f"ch{n}.aux2", f(112), 50.1, g, f"Channel {n} aux 2 level", "AUX 2")
    kn("knob_tall", f"ch{n}.level", f(112), 87.2, g, f"Channel {n} input level", "LEVEL")
    for w, y, lab in (("hi", 106.1, "HI"), ("mid1", 129.15, "MID 1"), ("mid2", 152.15, "MID 2"), ("lo", 175.15, "LO")):
        kn("knob_wide", f"ch{n}.{w}", f(108.42), y, g, f"Channel {n} EQ {lab}", lab, "ring in eight pieces")
    P.put("cap_small", f"ch{n}.pre1", C(f(108.5), 37.0), g, f"Channel {n} aux 1 pre fader", label="PRE")
    P.put("cap_small", f"ch{n}.pre2", C(f(108.5), 63.0), g, f"Channel {n} aux 2 pre fader", label="PRE")
    P.put("cap_large", f"ch{n}.source", C(f(108.5), 73.0), g, f"Channel {n} phono or line", label="PHONO")
    P.put("led_white", f"ch{n}.source_led", C(f(102.5), 73.0), g, f"Channel {n} source lamp")
    P.put("toggle", f"ch{n}.filter", C(f(108.35), 192.3), g, f"Channel {n} to filter 1, off, filter 2", label="FILTER")
    P.put("toggle", f"ch{n}.xfade", C(f(108.35), 206.35), g, f"Channel {n} to crossfader X, off, Y", label="XFADE")
    P.put("key_red", f"ch{n}.cue", C(f(107.0), 222.15), g, f"Channel {n} cue", label="CUE")
    for i in range(9):
        P.put(
            "led_red" if i == 0 else "led_clear" if i < 4 else "led_green",
            f"ch{n}.meter_{i + 1}",
            (photo(f(102.45), "TOP", "lamp column", 0.15), photo(243.05 + 5 * i, "TOP", "lamps 5.0 apart", 0.15)),
            g,
            f"Channel {n} meter " + ("+10", "+6", "+3", "0", "-3", "-6", "-10", "-15", "-20")[i],
        )
    FY = {1: 306.9, 2: 304.6, 3: 304.2, 4: 304.8}[n]  # white line found with the solved camera of B00
    P.put(
        "fader_cap",
        f"ch{n}.fader",
        (PL(f(116.97)), photo(FY, "B00", "pictured place, white line found with the solved camera", 0.4)),
        g,
        f"Channel fader {n}",
        slot=dict(x=f(116.97), y0=240.6, y1=313.7, w=3.4),
        scale=dict(x0=f(110.5), x1=f(114.7), y0=247.3, y1=302.4, bars=[247.3, 256.3, 265.4, 302.5]),
    )
    P.place("fader_body", f"ch{n}_fader_body", PL(f(116.97)), PL(277.13), H, parent="cover")
for n in (1, 2):
    d, g = 23.0 * (n - 1), f"mic_{n}"
    f = lambda v: round(v + d, 2)
    kn("knob_tall", f"mic{n}.aux1", f(25.0), 24.1, g, f"Mic / return {n} aux 1 level", "AUX 1")
    kn("knob_tall", f"mic{n}.aux2", f(25.0), 50.1, g, f"Mic / return {n} aux 2 level", "AUX 2")
    kn("knob_tall", f"mic{n}.level", f(24.98), 87.15, g, f"Mic / return {n} input level", "LEVEL", "ring in eight pieces")
    for w, y, lab in (("hi", 106.1, "HI"), ("mid1", 125.1, "MID 1"), ("mid2", 144.1, "MID 2"), ("lo", 163.1, "LO")):
        kn("knob_tall", f"mic{n}.{w}", f(25.0), y, g, f"Mic / return {n} EQ {lab}", lab)
    P.put("cap_small", f"mic{n}.pre1", C(f(21.5), 37.0), g, f"Mic / return {n} aux 1 pre fader", label="PRE")
    P.put("cap_small", f"mic{n}.pre2", C(f(21.5), 63.0), g, f"Mic / return {n} aux 2 pre fader", label="PRE")
    P.put("cap_large", f"mic{n}.source", C(f(21.5), 73.0), g, f"Mic or return {n}", label="MIC")
    P.put("led_white", f"mic{n}.source_led", C(f(15.5), 73.0), g, f"Mic / return {n} source lamp")
    P.put("led_red", f"mic{n}.cue_led", C(f(15.5), 180.0), g, f"Mic / return {n} cue lamp")
    P.put("cap_large", f"mic{n}.cue", C(f(21.5), 180.0), g, f"Mic / return {n} cue", label="CUE")
    P.put("toggle", f"mic{n}.duck", C(f(18.4), 204.2), g, f"Mic {n} ducking off / on", label="DUCK")
    P.put("led_white", f"mic{n}.on_led", C(f(15.5), 222.0), g, f"Mic / return {n} signal and peak lamp", label="ON")
    P.put(
        "saddle_cap",
        f"mic{n}.fader",
        (PL(f(23.05)), photo({1: 299.7, 2: 305.2}[n], "B00", "pictured place, white line found with the solved camera", 0.4)),
        g,
        f"Mic / return fader {n}",
        slot=dict(x=f(23.05), y0=242.5, y1=308.6, w=4.1),
        scale=dict(x0=f(16.3), x1=f(20.6), y0=248.8, y1=303.9, bars=[247.3, 256.3, 265.4, 302.5]),
    )
    P.place("return_body", f"mic{n}_fader_body", PL(f(23.05)), PL(275.6), H, parent="cover")
for n, d in ((1, 0.0), (2, 174.0)):
    g, f = f"filter_{n}", lambda v: round(v + d, 2)
    kn("knob_wide", f"filter{n}.depth", f(78.0), 87.1, g, f"Filter {n} LFO depth", "DEPTH")
    P.put("led_red", f"filter{n}.lfo_led", C(f(68.5), 107.0), g, f"Filter {n} LFO lamp")
    P.put("cap_large", f"filter{n}.lfo_on", C(f(74.5), 107.0), g, f"Filter {n} LFO on")
    P.put("led_red", f"filter{n}.x2_led", C(f(68.5), 126.0), g, f"Filter {n} double tempo lamp")
    P.put("cap_large", f"filter{n}.x2", C(f(74.5), 126.0), g, f"Filter {n} LFO tempo times two", label="TEMPO")
    P.put("key_amber", f"filter{n}.tap", C(f(72.95), 142.1), g, f"Filter {n} tap tempo", label="TAP")
    kn("knob_wide", f"filter{n}.res", f(78.0), 175.05, g, f"Filter {n} resonance", "RES")
    P.put("led_red", f"filter{n}.vcf_led", C(f(68.5), 231.0), g, f"Filter {n} crossfader lamp")
    P.put("cap_large", f"filter{n}.vcf_xfader", C(f(74.5), 231.0), g, f"Filter {n} frequency from the crossfader", label="XFADER")
    for w, y in (("hpf", 248.1), ("bpf", 268.1), ("lpf", 288.1)):
        P.put("key_amber", f"filter{n}.{w}", C(f(73.0), y), g, f"Filter {n} {w.upper()}", label=w.upper())
    kn("knob_wide", f"filter{n}.freq", f(78.0), 310.1, g, f"Filter {n} frequency", None, "growing dots")
    P.put("key_blue", f"filter{n}.on", C(f(73.05), 336.1), g, f"Filter {n} on", label=f"FILTER {n}")
P.put("led_red", "filter2.link_led", C(242.5, 221.0), "filter_2", "Filter link lamp")
P.put("cap_large", "filter2.link", C(248.5, 221.0), "filter_2", "Link filter 2 to filter 1", label="LINK 2-1")
P.put("curve_knob", "xfader.curve", C(92.3, 336.65), "crossfader", "Crossfader curve", label="XFADE CURVE")
kn("knob_tall", "midi.tempo", 252.0, 24.1, "midi", "Tempo adjust / MIDI data", "TEMPO ADJ")
P.put("key_amber", "midi.start", C(247.0, 50.1), "midi", "MIDI start / stop", label="START/STOP")
for i in range(9):
    for s, x in (("l", 279.4), ("r", 292.0)):
        P.put(
            "led_red" if i == 0 else "led_clear" if i < 4 else "led_green",
            f"master.meter_{s}{i + 1}",
            (photo(x, "TOP", "lamp column", 0.15), photo(26.05 + 5 * i, "TOP", "lamps 5.0 apart", 0.15)),
            "master",
            ("Left " if s == "l" else "Right ") + "main meter " + ("+10", "+6", "+3", "0", "-3", "-6", "-10", "-15", "-20")[i],
        )
kn("knob_tall", "master.mix1", 289.05, 102.1, "master", "Mix 1 level", "MIX1", "ring in eight pieces")
kn("knob_tall", "master.mix2", 289.05, 127.15, "master", "Mix 2 level", "MIX2", "ring in eight pieces")
P.put("cap_small", "booth.mono", C(285.5, 147.0), "booth", "Booth mono", label="MONO")
kn("knob_tall", "booth.level", 289.05, 163.2, "booth", "Booth level", "BOOTH")
P.put("led_red", "booth.mute_led", C(279.5, 181.0), "booth", "Booth mute lamp")
P.put("cap_large", "booth.mute", C(285.5, 181.0), "booth", "Booth mute", label="MUTE")
P.put("led_cue_active", "monitor.cue_active", C(279.5, 193.0), "monitor", "Cue active lamp", label="CUE ACTIVE")
for w, y, lab in (
    ("post_eq", 203.05, "POST EQ"),
    ("split_cue", 213.0, "SPLIT CUE"),
    ("aux1", 225.0, "AUX 1"),
    ("aux2", 235.0, "AUX 2"),
):
    P.put("cap_small", "monitor." + w, C(285.5, y), "monitor", "Monitor " + lab.lower(), label=lab)
kn("knob_tall", "monitor.mix", 289.05, 253.4, "monitor", "Monitor: cue to added mix", "ADD MIX")
kn("knob_tall", "monitor.level", 288.95, 276.3, "monitor", "Headphone level", "LEVEL", "ring in eight pieces")
P.put("jack_top", "monitor.jack635", C(287.0, 306.05), "monitor", "Headphones 6.35 mm")
P.put("jack_35", "monitor.jack35", C(281.6, 326.0), "monitor", "Headphones 3.5 mm")
for i in range(4):
    P.put(
        "led_green",
        f"xfader.lamp_{i + 1}",
        (photo(152.45 + 4.97 * i, "TOP", "lamp", 0.15), photo(327.05, "TOP", "lamp", 0.15)),
        "crossfader",
        f"MIDI lamp {i + 1}",
        label=str(i + 1),
    )
P.put(
    "fader_cap",
    "xfader.fader",
    (
        photo(138.2, "B00", "pictured place, white line found with the solved camera", 0.4),
        photo(341.0, "TOP+B00", "cap over the slot", 0.6),
    ),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    cap=dict(
        w=CAP["d"],
        d=CAP["w"],
        h=photo(15.2, "B01+DRAW", "top above the plate", 0.4),
        color="#1a1a1b",
        finish="satin",
        line=True,
        line_color=WHITE,
    ),
    slot=dict(y=340.8, x0=133.83, x1=186.05, w=2.6),
)
P.place("xfader_body", "xfader_body", PL(160.7), PL(340.8), float(H) - 0.3, parent="cover")

# ---- 12. places: rear ----------------------------------------------------------------------------------------------------------------
at = lambda k: (
    photo(round(U(k), 2), "REAR", "centre, camera solved", 0.25),
    photo(round(V(k), 2), "REAR", "centre, camera solved", 0.25),
)
for n in "1234":
    for s, nm in (("l", "left"), ("r", "right")):
        k = f"line{n}{s}"
        P.put("rca_input", f"rear.ch{n}_line_{s}", at(k), "rear", f"Channel {n} line in, {nm}", face="rear", label="LINE")
        q = (at(k)[0], photo(round(V(k) + 13.95, 2), "REAR+SILR", "phono socket under its cap: same x, one row pitch above", 0.4))
        P.put("rca_input", f"rear.ch{n}_phono_{s}", q, "rear", f"Channel {n} phono in, {nm}", face="rear", label="PHONO")
        P.place("phono_cap", f"phono_cap_{n}{s}", q[0], -9.7, q[1], face="rear", parent="body")
for k, nm, lab in (
    ("boothl", "Booth out, left", "BOOTH"),
    ("boothr", "Booth out, right", "BOOTH"),
    ("mix2l", "Mix 2 out, left", "MIX2"),
    ("mix2r", "Mix 2 out, right", "MIX2"),
    ("aux2l", "Aux 2 out, left", "AUX 2"),
    ("aux2r", "Aux 2 out, right", "AUX 2"),
    ("aux1l", "Aux 1 out, left", "AUX 1"),
    ("aux1r", "Aux 1 out, right", "AUX 1"),
    ("ret2l", "Return 2 in, left / mono", "RETURN 2"),
    ("ret2r", "Return 2 in, right", "RETURN 2"),
    ("ret1l", "Return 1 in, left / mono", "RETURN 1"),
    ("ret1r", "Return 1 in, right", "RETURN 1"),
):
    P.put("jack_rear", "rear." + k, at("jk_" + k), "rear", nm, face="rear", label=lab)
P.put("xlr_male", "rear.mix1_l", at("xm_mix1l"), "rear", "Mix 1 out, left", face="rear", label="LEFT")
P.put("xlr_male", "rear.mix1_r", at("xm_mix1r"), "rear", "Mix 1 out, right", face="rear", label="RIGHT")
P.put("xlr_female", "rear.mic1", at("xf_mic1"), "rear", "Microphone 1", face="rear", label="MIC")
P.put("xlr_female", "rear.mic2", at("xf_mic2"), "rear", "Microphone 2", face="rear", label="MIC")
P.put("rca_record_white", "rear.record_l", at("rc_recl"), "rear", "Record out, left", face="rear", label="RECORD")
P.put("rca_record_red", "rear.record_r", at("rc_recr"), "rear", "Record out, right", face="rear", label="RECORD")
P.put("midi_din", "rear.midi_out", at("din"), "rear", "MIDI out", face="rear", label="MIDI OUT")
P.put("iec_inlet", "rear.mains", at("iec"), "rear", "Mains inlet", face="rear", label="AC MAINS IN ~")
P.put("fuse_holder", "rear.fuse", at("fuse"), "rear", "Mains fuse", face="rear", label="FUSE")
P.put("power_button", "rear.power", at("power"), "rear", "Power on / off", face="rear", label="ON")
P.put(
    "earth_post",
    "rear.earth",
    (
        photo(round(320 - 231.9, 2), "REAR+B05", "foot of the post, corrected for its length", 0.4),
        photo(74.6, "REAR", "foot of the post, corrected for its length", 0.4),
    ),
    "rear",
    "Earth post",
    face="rear",
)
P.place(
    "serial_label",
    "serial_label",
    photo(round(U("label"), 2), "REAR", "middle", 0.25),
    0,
    photo(round(V("label"), 2), "REAR", "middle", 0.25),
    face="rear",
    parent="body",
)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prints.py")).read())

# ---- 14. proof and words ----------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="maker photo of the dark original; printed words of the build against the photo")
for k in ("b00", "b01", "b04", "b10", "b16", "b09", "b07", "b12"):
    if os.path.exists(f"{RAW}/work/kcam_{k}.json"):
        P.camera_file(k.upper(), f"work/kcam_{k}.json")
P.gaps = [
    'EDITION: this packet is the original Xone:92 in its later dark finish (grey-green plate, black printed fields, black dot fields, white print, Penny+Giles crossfader). The photographed unit carries serial X92/X 644312 and "MADE IN CHINA".',
    "LIGHT VERSION (early original): same case, holes and pieces; plate light silver-grey with dark and red print, no black fields and no dot fields, tick scales instead of white rings, red model sign, maker name at the rear right of the top; the rear text on the left is shorter and names the UK as country of origin (serials 071373 and 074906).",
    "LIMITED EDITION: same case and hole pattern, light plate with a new layout of the print, a second small curve knob CH CURVE at about x 227.5, y 333.2, two clean feed switches on the rear, a different crossfader (innoFADER), LIMITED EDITION on the front, other saddle caps and slightly lower tall knobs in its drawing.",
    "MK2 (packet allen-heath-xone-92-mk2): dark plate again, clean feed switches and a rearranged rear, the approval text moved to a label under the unit, no PROFESSIONAL DJ MIXER line, crossfader maker's logo gone, shorter RCA barrels (5.9 against 10 mm).",
    "The drawing of the Limited Edition prints 256, 260 and 310 mm between feet and screws, but its own lines and the photo from below measure other distances (feet 220.6 x 259.1 mm): the photo was used.",
    "Bottom: the only straight picture shows an MK2; a small photo of a light original shows the same feet and vent field. Whether the original has a label there was not found (none seen on that photo).",
    "Right end of the original: no straight photo found; taken as the mirror image of its left end, which the MK2 photo and the drawing confirm.",
    "Inside: no picture found (looked at the maker, Bonedo, Reverb, eBay, Cuesale, Ikebe, Marktplaats); fader bodies, wall thickness and the parts below the plate are estimates.",
    "The service manual AP5296 lists every piece, but the site turned our reader away: only its link and the part numbers noted earlier are kept.",
    "Year 2003 comes from the task, not from a maker page. How far the XLR, mains, fuse, MIDI and power pieces stand out is estimated.",
    "Black and white are two printing passes: on the photographed Bonedo unit the black fields lie 0.6 mm further right and 0.6 mm further to the front than on the maker's photo, while the white print agrees within 0.1 mm. The packet follows the maker's photo.",
    "White print is drawn with a plain narrow typeface; the real letters are a humanist sans with the same height and width. The two circles at the rear right hold small pictures (mountains with 2000 m, a palm) that are not drawn.",
    "Seven pictures of one Marktplaats listing were gone on 31 December; they are not used.",
]
P.brief = dict(
    summary="Dark grey-green steel club mixer, 320 x 358 mm, four channels and two mic strips, white-ringed EQ knobs on a field of black dots, two filter columns with glowing round keys.",
    start_from="allen-heath-xone-92-mk2 (same case and hole pattern), allen-heath-xone-24 (same knob and fader cap family).",
    new_shapes=[
        "Dome key in a clear light ring (17 mm).",
        "Tall and wide fluted knob with a flared skirt over a hexagon nut.",
        "Saddle cap 26 mm long.",
        "Long gold RCA barrels with bollard-shaped shorting caps.",
        "Fields of printed dots that grow toward the middle of each column.",
    ],
)
P.play = [
    "PHONO/LINE: picks the input of the channel.",
    "HI, MID 1, MID 2, LO: four-band EQ, HI and LO can kill.",
    "FILTER switch: sends the channel to filter 1, none or filter 2.",
    "XFADE switch: puts the channel on side X, none or side Y.",
    "CUE: sends the channel to the headphones, CUE ACTIVE lights.",
    "HPF, BPF, LPF: filter type; FREQ: frequency; RES: from MILD to WILD.",
    "TAP: beats in the LFO tempo; X2 doubles it; DEPTH sets how far it moves the filter.",
    "VCF TO XFADER: the crossfader moves the filter frequency.",
    "LINK 2-1: filter 2 follows filter 1.",
    "START/STOP and TEMPO ADJ: MIDI clock out.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
