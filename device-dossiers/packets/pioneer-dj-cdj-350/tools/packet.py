"""Pioneer DJ CDJ-350 packet.  Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Plan: the line drawing in the maker's manual (page 14). Heights: the maker's straight rear and end photos, corrected for how near their camera stood.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from quick import borrow, paint, see, Photo

ID = "pioneer-dj-cdj-350"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
f2 = lambda v: round(float(v), 2)

# ==== 1. SOURCES
M = "manual/ca203c04-2cc0-427a-8807-45be05c0d4cb.pdf"
P.source(
    "M14", M, page=14, title="CDJ-350 operating instructions p.14: line drawing of the player from above", tag="drw", tol=0.2
)
P.source("M26", M, page=26, title="CDJ-350 operating instructions p.26: specifications")
P.source("SM", "service/CDJ350.pdf", title="CDJ-350 service manual: exploded views and parts list", kind="manual")
for k, n, t in (
    ("TOP", 1, "straight from above, 14.6 px per mm"),
    ("ANGLE", 2, "from the front right above, a USB stick in its socket"),
    ("REAR", 3, "straight from the rear, 4162 px"),
    ("RIGHT", 4, "straight from the right end, 4971 px"),
    ("LEFT", 5, "straight from the left end, 5013 px"),
):
    P.source(k, f"photo/pioneerdj_cdj-350_{n}.png", title="Maker photo of the black CDJ-350, " + t, tag="photo", tol=0.4)
Y = "photo/yimg_i-img"
for k, f, t in (
    ("R_TOP", "1200x800-17984817139563io9tg435950.jpg", "black unit from above"),
    ("R_REAR", "1200x800-17984817139714worxvv35950.jpg", "black unit, straight rear"),
    ("R_FRONT", "1200x800-179848171400042lrebv35950.jpg", "black unit, straight front with the disc slot"),
    ("R_ALL", "1200x800-179848171387979o3tic35950.jpg", "black unit with a mixer"),
    ("W_FRONT", "1200x900-17914318873052vn8h3r5987.jpg", "two white units from the front"),
    ("W_REAR", "1200x900-17914318872460oadhbw5987.jpg", "two white units from the rear"),
    ("W_TOP", "1200x900-17914318873261o11n2f5987.jpg", "two white units from above"),
    ("W_BOTTOM", "900x1200-17914318872259sshiel5987.jpg", "undersides of two white units"),
):
    P.source(k, Y + f, title="Used unit, sale photo: " + t, tag="photo", tol=0.8)
T = P.drawing("work/top.json", "M14")
borrow(
    P,
    "pioneer-dj-cdj-850",
    "CDJ-850",
    ["rca_red", "rca_white", "jack_control", "usb_b", "ac_inlet", "screw_rear", "screw_cup", "screw_socket"],
    "N85",
)

# ==== 2. WHAT IT IS
W, D, H = (
    pub(220, "M26"),
    pub(288.5, "M26"),
    photo(86.5, "REAR", "rear, front and end photos together, each corrected for the distance of its camera", 0.7),
)
P.identity = dict(
    brand="Pioneer DJ",
    model="CDJ-350",
    maker="Pioneer Corporation",
    category="player",
    decks=1,
    mixer_channels=0,
    year_released=pub(2010, "M26", "shown in spring 2010"),
    status="discontinued",
    naming='Show as "in the style of a compact DJ media player"; never as the maker\'s product.',
    colours=["black", "white"],
)
P.body(
    W,
    D,
    H,
    photo(2.4, "RIGHT", "raised corners with rubber", 0.6),
    corner_r=drw(5.5, "M14", "corners", 0.5),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(107, "M26"), weight_kg=pub(2.3, "M26")),
    feet=dict(count=4, dia_mm=None, centres_mm=None),
    engine=dict(
        body_color="#1c1b1e",
        face_color="#1a191c",
        top_color="#1d1c1f",
        legend_color="#efefef",
        top_roughness=0.4,
        top_metalness=0.25,
    ),
)
P.materials = [
    dict(part="upper cover", material="plastic (est)", finish="black metallic paint, fine sparkle", color="#1d1c1f", src="TOP"),
    dict(part="lower case", material="ABS (est)", finish="fine matt texture", color="#1b1b1d", src="RIGHT"),
    dict(part="jog ring", material="plastic, chrome-like silver", finish="satin silver", color="#b9bbbf", src="ANGLE"),
]
P.specs = dict(power="mains 16 W", weight_kg=2.3, media="CD, CD-R, USB storage, computer", outputs="RCA 2 V")
P.io = [
    dict(panel="rear", what="AC inlet, two-pin", count=1),
    dict(panel="rear", what="AUDIO OUT RCA", count=2),
    dict(panel="rear", what="CONTROL 3.5 mm", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="top", what="USB type A under a lid", count=1),
    dict(panel="front", what="disc slot", count=1),
]
JH = photo(20.5, "REAR", "three photos, each corrected for the distance of its camera", 0.8)
P.check("overall height: top face and jog", float(H) + float(JH), 107, "M26", 0.5)
P.check("depth of the drawing when its width is 220", 288.0, 288.5, "M26", 0.3)
P.check("jog silver ring on the photo against the drawing", 139.4, 139.0, "M14", 0.5)
WHT, GRY = "#efefef", "#b4b5b9"
GREEN, AMB, RED, BLU = "#9bff3c", "#ffb43c", "#ff5a3c", "#3c9bff"
ph, es = (lambda v, src="TOP", how="read on the photo", tol=0.4: photo(v, src, how, tol)), est

# ==== 3. CASE
SK = ph(47.3, "RIGHT", "height of the upper cover at its ends", 0.5)
ZS = f2(H - SK)
P.part(
    "upper_cover",
    "Upper cover",
    "chassis",
    dict(w=W, d=D, h=SK),
    look=dict(type="chassis"),
    dims=dict(wall=es(2.5, "usual wall", 0.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 46.5], [0.25, 47.0], [0.8, 47.26]], w=220, d=288.5, r=5.5),
            dict(box=[191.5, 16, 31.5], at=[0, -144.25, -1], r=3.0, cut=True),
            dict(
                box=[2.1, f2(T["F195"].y1 - T["F194"].y0), 60],
                at=[f2(T["F194"].x - 110), f2((T["F195"].y1 + T["F194"].y0) / 2 - 144.25), -5],
                r=0.4,
                cut=True,
            ),
        ],
        base=f"z {ZS}",
        c="photo",
        src="RIGHT",
        tol=0.5,
    ),
    material="plastic (est)",
    colour="#1d1c1f",
    finish="black metallic paint",
    refs=[("M14", "plan"), ("REAR", "window for the rear panel"), ("RIGHT", "height"), ("ANGLE", "rounded edge")],
    detail=["A white version exists.", "Rear: a window 191.5 mm wide with round upper corners shows the grey rear panel."],
    build=["Box with rounded upright edges and a small rounding at the top edge.", "Window in the rear wall."],
)
P.part(
    "lower_case",
    "Lower case",
    "chassis",
    dict(
        w=ph(199.5, "REAR", "corrected for distance", 1.5),
        d=ph(274.5, "RIGHT", "corrected for distance", 1.5),
        h=ph(67.0, "REAR", "z 2.4 to the top of the rear panel", 0.8),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[11.5, 0], [8.0, 0.8], [5.0, 3.2], [3.4, 7.0], [0.6, 21], [0, 23], [0, 37.2]], w=199.5, d=274.5, r=9),
            dict(box=[191, 20, 32.0], at=[0, -128.7, 35.0], r=3.0),
        ],
        base="z 2.4",
        c="photo",
        src="REAR",
        tol=1.0,
    ),
    material="ABS (est)",
    colour="#1b1b1d",
    finish="fine matt texture",
    refs=[("REAR", "rear outline"), ("RIGHT", "end outline"), ("W_BOTTOM", "underside"), ("R_FRONT", "front outline")],
    detail=[
        "The lower edge is rounded and leans in.",
        "The rear panel with all sockets is its rear wall; it stands about 3 mm inside the cover.",
    ],
    build=["Rounded box that gets smaller toward the bottom."],
)
P.part(
    "front_apron",
    "Front apron",
    "panel",
    dict(
        w=ph(178, "R_FRONT", "upper edge", 2),
        hgt=ph(20.5, "R_FRONT", "below the cover edge", 1.5),
        d=es(5, "thickness seen from the end", 2),
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[dict(pts=[[-74.5, 0], [74.5, 0], [89.0, 20.5], [-89.0, 20.5]], d=5.0)],
        base="z 18.7",
        c="photo",
        src="R_FRONT",
        tol=1.5,
    ),
    material="plastic",
    colour="#1d1c1f",
    finish="black metallic paint",
    refs=[("R_FRONT", "outline"), ("RIGHT", "from the end"), ("ANGLE", "from the side")],
    detail=["Part of the upper cover: its front wall goes on below the disc slot as a trapezium."],
    build=["Trapezium plate."],
)
P.part(
    "foot",
    "Raised corner",
    "foot",
    dict(w=ph(33, "REAR", "width", 1), d=ph(32, "RIGHT", "depth", 1), h=ph(1.9, "RIGHT", "height", 0.5)),
    look=dict(type="foot"),
    material="ABS (est)",
    colour="#1b1b1d",
    finish="matt",
    refs=[("W_BOTTOM", "plan"), ("REAR", "height")],
    build=["Flat block."],
)
P.part(
    "foot_pad",
    "Rubber pad",
    "foot",
    dict(
        w=es(10.5, "square pad on the underside photo", 1),
        d=es(10.5, "square pad on the underside photo", 1),
        h=es(0.5, "thin pad", 0.3),
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    refs=[("W_BOTTOM", "one on each corner")],
    build=["Thin square."],
)
P.part(
    "foot_side",
    "Raised field at the side of the underside",
    "foot",
    dict(w=es(15.5, "underside photo", 2), d=ph(26, "RIGHT", "length", 1), h=es(1.6, "a little lower than the corners", 0.5)),
    look=dict(type="foot"),
    material="ABS (est)",
    colour="#1b1b1d",
    finish="matt",
    refs=[("W_BOTTOM", "plan"), ("RIGHT", "from the end")],
    build=["Flat block."],
)
P.part(
    "eject_pin",
    "Eject pin in its clip",
    "other",
    dict(w=es(80, "underside photo", 4), d=es(16, "loop", 2), h=es(1.8, "wire", 0.4)),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[dict(path=[[40, 0, 0], [-16, 0, 0], [-31, 8, 0], [-38, 6, 0], [-40, 0, 0], [-37, -6, 0], [-26, -8, 0]], dia=1.8)],
        base="middle of the wire",
        c="est",
        src="W_BOTTOM",
        tol=3,
    ),
    material="steel wire",
    colour="#b9babc",
    finish="bright",
    refs=[("W_BOTTOM", "in its clip")],
    build=["Wire bent to a loop at one end."],
)


# ==== 4. PIECES
def sq(id, name, colour, ring, **k):
    P.part(
        id,
        name,
        "button",
        dict(w=T["F202"].w, d=T["F202"].h, h=ph(0.6, "ANGLE", "solved from its marks in two photos", 0.3), corner_r=T["F202"].r),
        dims=dict(opening_w=T["F201"].w, opening_d=T["F201"].h, opening_corner_r=T["F201"].r),
        look=dict(type="button", style="square", hole=dict(w=22.0, d=22.0)),
        material="plastic, painted",
        colour=colour,
        finish="satin black like the top, white print",
        motion=dict(kind="press", axis="z", travel_mm=es(0.5, "tact switch", 0.3)),
        refs=[("M14", "plan"), ("TOP", "finish"), ("ANGLE", "height")],
        build=["Rounded box with a softly rounded top edge, in an opening 0.5 mm larger all round."] + ring,
        **k,
    )


sq("key_square", "Square key with a lamp", "#1c1b1e", [], light=dict(colour=GREEN, where="round window near its rear edge only"))
sq("key_playlist", "PLAYLIST key", "#1c1b1e", [])
sq(
    "key_bpm",
    "BPM LOCK key",
    "#1c1b1e",
    ["White band 1 mm wide round its edge."],
    light=dict(colour="#ffffff", where="white band round the key only"),
    detail=["The white band lights."],
)
P.part(
    "guard_square",
    "Raised frame of the power and DISC key",
    "bezel",
    dict(w=T["F12"].w, d=T["F12"].h, h=ph(2.1, "REAR", "seen from the rear", 0.5)),
    dims=dict(opening_w=T["F12"].w, opening_d=T["F12"].h),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.2], [1.0, 2.1]], w=22, d=22, r=4),
            dict(inset=[[3.0, 0.2], [2.0, 2.2]], w=22, d=22, r=4, cut=True),
        ],
        base="top face",
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    material="plastic",
    colour="#232226",
    finish="gloss black",
    refs=[("M14", "plan"), ("TOP", "light on its slopes"), ("ANGLE", "height")],
    build=["Square frame with slopes outside and inside."],
)
P.part(
    "key_guarded",
    "Power and DISC key",
    "button",
    dict(w=T["F15"].w, d=T["F15"].h, h=ph(0.4, "ANGLE", "solved from its marks, lower than its frame", 0.3), corner_r=T["F15"].r),
    look=dict(type="button", style="square"),
    material="plastic",
    colour="#1a191c",
    finish="satin black, white print",
    light=dict(colour=GREEN, where="round window near its rear edge only"),
    motion=dict(kind="press", axis="z", travel_mm=es(0.5, "tact switch", 0.3)),
    refs=[("M14", "plan"), ("TOP", "finish")],
    build=["Rounded box inside the frame."],
)


def rnd(id, name, a, b, h, colour="#57555a", light=None, where=None, **k):
    P.part(
        id,
        name,
        "button",
        dict(dia=a, h=h),
        dims=dict(opening_dia=b),
        look=dict(type="button", style="round metal", hole_dia=f2(b), **({"light": light} if light else {})),
        material="plastic with a spun metal look",
        colour=colour,
        finish="spun dark silver, fans of light",
        light=dict(colour=light, where=where) if light else None,
        motion=dict(kind="press", axis="z", travel_mm=es(0.4, "tact switch", 0.2)),
        refs=[("M14", "plan"), ("TOP", "finish"), ("LEFT", "height"), ("ANGLE", "rounded edge")],
        build=["Short cylinder with a bevelled edge."],
        **k,
    )


rnd(
    "key_round",
    "Round key: TRACK SEARCH, SEARCH, BEAT LOOP",
    T["F1087"].w,
    T["F1088"].w,
    ph(1.5, "LEFT", "seen from the end", 0.4),
)
rnd(
    "key_loop",
    "LOOP IN and OUT key",
    T["F1080"].w,
    T["F1078"].w,
    ph(1.5, "LEFT", "seen from the end", 0.4),
    light=AMB,
    where="round window in the middle only",
)
sm = [f for f in T.F.values() if f["kind"] == "circle" and 5 < f["w"] < 9.5]


def ring(x, y):
    L = sorted({f2(f["w"]) for f in sm if math.hypot(f["x"] - x, f["y"] - y) < 0.6})
    return L


rnd(
    "key_small",
    "Small round key",
    drw(7.2, "M14", "circle", 0.3),
    drw(8.2, "M14", "circle", 0.3),
    ph(1.3, "LEFT", "seen from the end", 0.4),
    light=AMB,
    where="small window in the middle only",
)
rnd(
    "key_display",
    "Small key on the display panel",
    drw(7.2, "M14", "circle", 0.3),
    drw(8.2, "M14", "circle", 0.3),
    ph(1.6, "ANGLE", "seen at an angle", 0.5),
)
P.part(
    "key_transport",
    "CUE and PLAY/PAUSE key",
    "button",
    dict(dia=T["F205"].w, h=ph(1.6, "LEFT", "seen from the end", 0.4)),
    dims=dict(opening_dia=T["F207"].w),
    look=dict(type="button", style="round metal transport", hole_dia=26.6, light="#ffffff"),
    material="plastic with a spun metal look",
    colour="#4c4a4f",
    finish="spun dark silver, fans of light",
    light=dict(colour=AMB, where="round window near its rear edge only"),
    motion=dict(kind="press", axis="z", travel_mm=es(0.5, "tact switch", 0.3)),
    refs=[("M14", "plan"), ("TOP", "finish"), ("ANGLE", "height")],
    build=["Short cylinder with a bevelled edge.", "A white ring 1.5 mm wide lies round its opening."],
)
P.part(
    "ring_transport",
    "White ring round CUE and PLAY/PAUSE",
    "ring",
    dict(dia=T["F206"].w, h=es(0.3, "flat ring", 0.2)),
    dims=dict(opening_dia=T["F206"].w),
    look=dict(type="ring"),
    profile=dict(
        kind="revolve",
        rz=[[13.3, 0], [14.8, 0], [14.8, 0.3], [13.3, 0.3], [13.3, 0]],
        base="top face",
        c="drw",
        src="M14",
        tol=0.2,
    ),
    material="clear plastic, white",
    colour="#e8e8ea",
    finish="satin",
    light=dict(colour="#ffffff", where="whole ring (it shines in the maker's photo)"),
    refs=[("M14", "plan"), ("TOP", "width")],
    build=["Flat ring."],
)
P.part(
    "lamp",
    "Lamp window",
    "led",
    dict(dia=ph(2.1, "TOP", "lit window", 0.3), h=es(0.1, "flush", 0.05)),
    look=dict(type="led", style="round", light=GREEN),
    material="clear plastic",
    colour=GREEN,
    finish="gloss",
    light=dict(colour=GREEN, where="whole window"),
    refs=[("TOP", "lit"), ("M14", "small circle")],
    build=["Small disc."],
)
import copy

for n_, c_, d_ in (("amber", AMB, 2.1), ("red", RED, 2.1), ("blue", BLU, 2.1), ("loop", AMB, 4.4)):
    P.parts["lamp_" + n_] = {
        **copy.deepcopy(P.parts["lamp"]),
        "id": "lamp_" + n_,
        "name": f"Lamp window, {n_}" if n_ != "loop" else "Lamp window of LOOP IN and OUT",
    }
    paint(P, "lamp_" + n_, colour=c_, light=c_, dia=ph(d_, "TOP", "lit window", 0.4))
# jog: 24 flat facets from the wide foot to the plate
FAC = []
for i in range(24):
    a = math.radians(i * 15 + 7.5)
    R = 34.0
    dep = 1.2
    L = math.hypot(8.6, 17.6)
    sl = (-8.6 / L, 17.6 / L)
    nx, nz_ = 17.6 / L, 8.6 / L
    r0, z0 = 66.4 - 6 * sl[0] + nx * (R - dep), 1.2 - 6 * sl[1] + nz_ * (R - dep)
    FAC.append(
        dict(
            cyl=[2 * R, L + 12],
            at=[f2(r0 * math.sin(a)), f2(-r0 * math.cos(a)), f2(z0)],
            axis=[round(sl[0] * math.sin(a), 5), round(-sl[0] * math.cos(a), 5), round(sl[1], 5)],
            cut=True,
        )
    )
P.part(
    "jog_ring",
    "Jog ring",
    "jog",
    dict(
        dia=T["F1173"].w,
        h=ph(19.2, "REAR", "foot to the upper edge, corrected for distance", 0.8),
        top_dia=ph(114.5, "REAR", "upper edge", 1),
    ),
    look=dict(type="jog_wheel", style="faceted metal", rim_color="#b9bbbf", top_color="#1b1a1d", scallops=24),
    dims=dict(facets=24),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[50, 0], [66.0, 0], [66.0, 1.4], [57.6, 18.7], [57.0, 19.2], [50, 19.2], [50, 0]])] + FAC,
        base="top face",
        c="photo",
        src="REAR",
        tol=0.8,
    ),
    material="plastic, metal look",
    colour="#b9bbbf",
    finish="satin silver",
    motion=dict(kind="rotate", axis="z", range_deg=360),
    refs=[("M14", "24 facets in plan"), ("REAR", "outline"), ("ANGLE", "facets"), ("LEFT", "outline")],
    detail=["24 slightly hollow facets; their lower edges are curved like a scallop."],
    build=["Revolve the outline, then take 24 shallow hollows out of the slope."],
)
P.part(
    "jog_plate",
    "Jog top plate",
    "jog",
    dict(dia=T["F1175"].w, h=ph(1.3, "REAR", "black edge above the ring", 0.4)),
    look=dict(type="jog"),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [56.8, 0], [56.8, 0.6], [56.3, 1.1], [55.3, 1.3], [55.3, 1.1], [0, 1.1]],
        base="upper edge of the ring",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="plastic (est)",
    colour="#17161a",
    finish="satin black, fine circular grooves about 0.45 mm apart",
    refs=[("M14", "circles"), ("TOP", "grooves"), ("ANGLE", "edge")],
    detail=["Grooves like a record from the middle to 1.5 mm from the edge."],
    build=["Flat disc; fine rings as a bump map."],
)
P.part(
    "jog_bezel",
    "Bright ring round the jog",
    "bezel",
    dict(dia=T["F1171"].w, h=es(0.9, "low ring", 0.5)),
    dims=dict(opening_dia=T["F1171"].w),
    look=dict(type="bezel"),
    profile=dict(
        kind="revolve",
        rz=[[66.3, -1.5], [69.5, -1.5], [69.5, 0.5], [69.0, 0.9], [67.6, 0.7], [67.0, -0.3], [66.3, -0.4], [66.3, -1.5]],
        base="top face",
        c="est",
        src="TOP",
        tol=0.6,
    ),
    material="plastic, chrome look",
    colour="#c9cacd",
    finish="bright silver outside, black inside",
    refs=[("M14", "circles 139 and 134"), ("TOP", "bright band"), ("ANGLE", "bright edge")],
    build=["Revolve the section."],
)
P.part(
    "screen_sheet",
    "Display panel",
    "panel",
    dict(w=T["F1230"].w, d=T["F1230"].h, h=es(0.8, "thin gloss cover", 0.4)),
    dims=dict(opening_w=T["F1229"].w, opening_d=T["F1229"].h, opening_corner_r=T["F1229"].r),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 0.5], [0.3, 0.8]], w=142, d=48.5, r=4.0)],
        base="0.6 mm under the top face",
        c="drw",
        src="M14",
        tol=0.3,
    ),
    material="clear plastic, black behind",
    colour="#08080a",
    finish="gloss black",
    refs=[("M14", "plan"), ("TOP", "gloss"), ("ANGLE", "reflections")],
    build=["Thin rounded plate with four round holes."],
)
P.part(
    "screen",
    "Display",
    "display",
    dict(w=T["F1286"].w, d=T["F1286"].h, h=es(0.05, "behind the cover", 0.03)),
    look=dict(type="display", style="segment"),
    material="fluorescent display behind the cover",
    colour="#050608",
    finish="gloss",
    light=dict(colour="#d8f4ff", where="white figures, red tempo bar"),
    refs=[("M14", "segments"), ("TOP", "lit")],
    build=["Flat field; figures are print."],
)
P.part(
    "knob_select",
    "SELECT PUSH dial",
    "encoder",
    dict(
        dia=ph(13.6, "TOP", "widest", 0.5),
        h=ph(13.0, "REAR", "corrected for distance", 0.8),
        top_dia=ph(11.4, "TOP", "flat top", 0.4),
    ),
    dims=dict(opening_dia=T["F1243"].w),
    look=dict(type="encoder", style="encoder fluted", cap_color="#3a383d", body_color="#1a191c", ribs=12),
    profile=dict(
        kind="revolve",
        rz=[[6.0, 0], [6.8, 0], [6.8, 1.0], [6.5, 1.8], [6.1, 11.8], [5.7, 12.8], [5.3, 13.0], [0, 13.0]],
        base="display panel",
        c="photo",
        src="REAR",
        tol=0.6,
    ),
    material="plastic",
    colour="#1a191c",
    finish="gloss black side, spun dark top",
    motion=dict(kind="rotate and press", axis="z"),
    refs=[("M14", "plan"), ("REAR", "outline"), ("ANGLE", "side")],
    build=["Revolve, then flute the side with shallow flats."],
)
P.part(
    "usb_lid",
    "Lid over the USB socket",
    "other",
    dict(w=T["F219"].w, d=T["F219"].h, h=ph(1.6, "LEFT", "seen from the end", 0.6)),
    dims=dict(opening_w=T["F209"].w, opening_d=ph(17.6, "TOP", "sunk field with the lip in front", 0.5)),
    look=dict(type="other", style="lid"),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 1.2], [0.4, 1.6]], w=19, d=13.4, r=1.2), dict(cyl=[11, 6], at=[0, 8.2, 0.5], cut=True)],
        base="top face",
        c="photo",
        src="TOP",
        tol=0.6,
    ),
    material="plastic",
    colour="#4a484d",
    finish="satin dark grey",
    motion=dict(kind="lift", note="swings up at its rear edge"),
    refs=[("M14", "plan"), ("TOP", "finger hollow"), ("ANGLE", "open, with a stick")],
    build=["Flat lid with a round finger hollow at its front edge."],
)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(18.5, "TOP", "foot", 0.5),
            d=T["F196"].h,
            h=ph(15.0, "RIGHT", "corrected for distance", 0.8),
            color="#26252a",
            finish="satin black",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    look=dict(type="pitch_fader"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[
                    [-9.2, 0],
                    [9.2, 0],
                    [8.9, 2.0],
                    [8.0, 4.2],
                    [7.8, 14.0],
                    [7.2, 15.0],
                    [-7.2, 15.0],
                    [-7.8, 14.0],
                    [-8.0, 4.2],
                    [-8.9, 2.0],
                ],
                d=24,
                within=dict(
                    side=[
                        [-11, 0],
                        [11, 0],
                        [10.7, 1.8],
                        [7.6, 3.6],
                        [6.0, 7.0],
                        [5.0, 13.9],
                        [4.4, 15.0],
                        [-4.4, 15.0],
                        [-5.0, 13.9],
                        [-6.0, 7.0],
                        [-7.6, 3.6],
                        [-10.7, 1.8],
                    ],
                    w=24,
                ),
            )
        ],
        base="top face",
        c="photo",
        src="RIGHT",
        tol=0.6,
    ),
    material="plastic",
    colour="#26252a",
    finish="satin black, white line",
    motion=dict(kind="slide", axis="y", travel_mm=drw(100, "M14", "scale", 1)),
    refs=[("M14", "plan"), ("RIGHT", "from the end"), ("R_FRONT", "from the front"), ("TOP", "white line")],
    build=["The body that the front and the end outline share: hollow slopes at front and rear."],
)
P.part(
    "disc_slot",
    "Disc slot",
    "other",
    dict(
        w=ph(129.5, "R_FRONT", "ends", 1),
        hgt=ph(10.2, "R_FRONT", "highest in the middle", 0.6),
        protrude=es(0.1, "drawn as a dark field", 0.05),
    ),
    look=dict(type="socket", style="slot"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-64.7, -3.0], [-62.5, -3.0]]
                + [[f2(-62 + i * 6.2), f2(-3.2 - 1.9 * math.sin(math.pi * i / 20))] for i in range(21)]
                + [[62.5, -3.0], [64.7, -3.0], [64.7, 3.0], [62.5, 3.0]]
                + [[f2(62 - i * 6.2), f2(3.2 + 1.9 * math.sin(math.pi * i / 20))] for i in range(21)]
                + [[-62.5, 3.0], [-64.7, 3.0]],
                h=0.1,
            )
        ],
        base="front wall",
        c="photo",
        src="R_FRONT",
        tol=0.6,
    ),
    material="opening with a dust brush",
    colour="#050505",
    finish="matt black",
    refs=[("R_FRONT", "lens shape"), ("W_FRONT", "two units")],
    build=["Lens-shaped opening, higher in the middle."],
)
P.part(
    "eject_hole",
    "Hole for the eject pin",
    "other",
    dict(dia=ph(2.4, "R_FRONT", "hole", 0.4), protrude=es(0.1, "drawn as a dark field", 0.05)),
    look=dict(type="socket", style="hole"),
    material="hole",
    colour="#020202",
    finish="matt",
    refs=[("R_FRONT", "left above the slot")],
    build=["Small hole."],
)
P.part(
    "lock_slot",
    "Lock slot",
    "socket",
    dict(w=ph(3.2, "REAR", "slot", 0.2), hgt=ph(7.1, "REAR", "slot", 0.2), recess=es(4, "usual", 1)),
    look=dict(type="socket", style="lock"),
    material="opening",
    colour="#030303",
    finish="matt",
    refs=[("REAR", "slot")],
    build=["Upright slot."],
)
for k in ("rca_red", "rca_white", "jack_control", "usb_b", "ac_inlet", "screw_rear", "screw_cup", "screw_socket"):
    see(P, k, ("REAR", "on this unit"), ("R_REAR", "real unit"))

# ==== 5. PLACES
Hf = float(H)
pl = P.place
pl("lower_case", "lower", 110, ph(145.5, "RIGHT", "middle", 1.5), 2.4, parent="body")
pl("upper_cover", "body", 110, 144.25, ZS)
pl("front_apron", "apron", 110, ph(285.6, "LEFT", "a little inside the front", 1), 18.7, parent="body")
for i, (x, y) in enumerate(((47.5, 44.5), (172.5, 44.5), (47.5, 244), (172.5, 244))):
    pl(
        "foot",
        f"foot_{i + 1}",
        ph(x, "REAR", "corrected for distance", 1.5),
        ph(y, "RIGHT", "corrected for distance", 1.5),
        0.5,
        parent="lower",
    )
    pl(
        "foot_pad",
        f"pad_{i + 1}",
        es(x + (-7 if x < 100 else 7), "outer corner of the field", 2),
        es(y + (-7 if y < 100 else 7), "outer corner of the field", 2),
        0,
        parent=f"foot_{i + 1}",
    )
for s, x in (("left", 38.5), ("right", 181.5)):
    pl("foot_side", f"foot_{s}", es(x, "underside photo", 3), ph(144, "RIGHT", "middle", 2), 0.8, parent="lower")
pl("eject_pin", "eject_pin", es(48, "underside photo", 5), es(159, "underside photo", 6), 1.6, rot=270, parent="lower")


def put(part, i, at, g, name, **k):
    P.put(part, i, at, g, name, **k)


def lamp(i, c, g, name, light, on, h):
    put("lamp", i, c, g, name, light=light, h_seat=h)


cen = lambda i: (T[i].x, T[i].y)
for i, f, t, lab, ic in (
    ("usb_stop", "F1023", "USB stop", "USB STOP", None),
    ("src_computer", "F1027", "Source: computer", None, "laptop"),
    ("src_usb", "F202", "Source: USB", None, "usb"),
    ("src_disc", "F1797", "Source: disc", None, "disc"),
):
    put(
        "key_square",
        f"player.{i}",
        T[f],
        "source",
        t,
        cap_text=lab,
        cap_icon=ic,
        group_label=None if "stop" in i else "SOURCE SELECT",
    )
put("key_playlist", "player.playlist", T["F1036"], "source", "Playlist", cap_text="PLAYLIST")
put("key_bpm", "player.bpm_lock", T["F1038"], "source", "BPM lock", cap_text="BPM LOCK", light="#ffffff")
for i, f, g_, t, ic in (
    ("power", "F15", "F12", "Power, standby", "power"),
    ("eject", "F1053", "F1039", "Eject the disc", "eject"),
):
    pl("guard_square", f"guard_{i}", *cen(g_), Hf, parent="body")
    put("key_guarded", f"player.{i}", T[f], "source", t, cap_icon=ic, cap_text="DISC" if i == "eject" else None, h_seat=0.2)
for i, f, t, ic, gl in (
    ("track_back", "F1087", "Track back", "track_back", "TRACK SEARCH"),
    ("track_next", "F1093", "Track forward", "track_next", "TRACK SEARCH"),
    ("search_back", "F1099", "Search back", "rewind", "SEARCH"),
    ("search_fwd", "F1104", "Search forward", "fast_forward", "SEARCH"),
    ("beat_minus", "F1071", "Beat loop, shorter", None, "BEAT LOOP"),
    ("beat_plus", "F1073", "Beat loop, longer", None, "BEAT LOOP"),
):
    put(
        "key_round",
        f"player.{i}",
        T[f],
        "loop" if "beat" in i else "search",
        t,
        cap_icon=ic,
        group_label=gl,
        sublabel="LOOP DIVIDE" if "beat" in i else None,
    )
put("key_loop", "player.loop_in", T["F1080"], "loop", "Loop in, cue", label="IN/CUE", sublabel="HOT LOOP", light=AMB)
put("key_loop", "player.loop_out", T["F1077"], "loop", "Loop out", label="OUT", sublabel="OUT ADJUST", light=AMB)


def near(x, y):
    L = [f for f in sm if math.hypot(f["x"] - x, f["y"] - y) < 1.5]
    f = max(L, key=lambda q: q["w"])
    return T[f["id"]]


put("key_small", "player.reloop", near(110, 113.5), "loop", "Reloop, exit", label="RELOOP/EXIT", group_label="LOOP", light=AMB)
for i, y, t, c in (
    ("vinyl_mode", 105.3, "VINYL MODE", BLU),
    ("tempo_range", 121.3, "TEMPO RANGE", None),
    ("master_tempo", 136.2, "MASTER TEMPO", RED),
):
    put("key_small", f"player.{i}", near(202, y), "tempo", t.capitalize(), label=t, light=c)
for i, x, y, t, s in (
    ("time_mode", 49.8, 28, "TIME MODE", "AUTO CUE"),
    ("display", 49.9, 54, "DISPLAY", "UTILITY"),
    ("back", 170.3, 27.7, "BACK", None),
):
    put("key_display", f"player.{i}", near(x, y), "display", t.capitalize(), label=t, sublabel=s, h_seat=0.2)
put("knob_select", "player.select", T["F1243"], "display", "Select dial, push to choose", label="SELECT PUSH", h_seat=0.2)
put("key_transport", "player.cue", T["F205"], "transport", "Cue", cap_text="CUE", light=AMB)
put(
    "key_transport",
    "player.play",
    T["F1113"],
    "transport",
    "Play / pause",
    cap_icon="play_pause",
    label="PLAY/PAUSE",
    light=GREEN,
)
for i, f in (("cue", "F206"), ("play", "F1114")):
    pl("ring_transport", f"ring_{i}", *cen(f), Hf, parent="body")
pl("jog_bezel", "jog_bezel", *cen("F1171"), Hf - 1.5 + 1.5, parent="body")
put(
    "jog_ring",
    "player.jog",
    T["F1173"],
    "transport",
    "Jog wheel",
    hub_color="#1b1a1d",
    top_dia=ph(114.5, "REAR", "upper edge", 1),
)
pl("jog_plate", "jog_plate", *cen("F1173"), Hf + 19.2, parent="player.jog")
pl("screen_sheet", "screen_sheet", *cen("F1230"), Hf - 0.6, parent="body")
put("screen", "player.screen", T["F1286"], "display", "Display", h_seat=0.21)
put("usb_lid", "player.usb_lid", T["F219"], "source", "USB socket under a lid", label=None)
sl, s2 = T["F194"], T["F195"]
put(
    "tempo_cap",
    "player.tempo",
    T["F196"],
    "tempo",
    "Tempo slider",
    label="TEMPO",
    slot=dict(x=sl.x, y0=f2(sl.y0), y1=f2(s2.y1), w=2.1),
    scale=dict(x0=193.3, x1=211.3, y0=160.6, y1=261.0, ticks=51, major_every=5),
)
for i, (x, y), g, c, h in (
    ("usb_stop", (21.9, 47.4), "source", RED, 0.6),
    ("computer", (21.9, 75.2), "source", GREEN, 0.6),
    ("usb", (95.1, 75.2), "source", GREEN, 0.6),
    ("disc", (124.8, 75.2), "source", GREEN, 0.6),
    ("power", (197.9, 21.9), "source", GREEN, 0.6),
    ("eject", (197.9, 49.3), "source", GREEN, 0.6),
    ("cue", (20.6, 210.5), "transport", AMB, 1.6),
    ("play", (20.6, 252.6), "transport", GREEN, 1.6),
    ("beat", (147.0, 113.5), "loop", AMB, 0.0),
):
    L = [f for f in T.F.values() if f["kind"] == "circle" and 1 < f["w"] < 4 and math.hypot(f["x"] - x, f["y"] - y) < 1.6]
    f = max(L, key=lambda q: q["w"]) if L else None
    put(
        {GREEN: "lamp", AMB: "lamp_amber", RED: "lamp_red", BLU: "lamp_blue"}[c],
        f"player.lamp_{i}",
        (T[f["id"]].x, T[f["id"]].y) if f else (ph(x), ph(y)),
        g,
        f'Lamp: {i.replace("_", " ")}',
        light=c,
        h_seat=h,
    )
for i, q_, part, h in (
    ("loop_in", T["F1080"], "lamp_loop", 1.5),
    ("loop_out", T["F1077"], "lamp_loop", 1.5),
    ("reloop", near(110, 113.5), "lamp_amber", 1.3),
    ("vinyl", near(202, 105.3), "lamp_blue", 1.3),
    ("master_tempo", near(202, 136.2), "lamp_red", 1.3),
):
    put(part, f"player.lamp_{i}", (q_.x, q_.y), "loop" if "loop" in i else "tempo", f'Lamp: {i.replace("_", " ")}', h_seat=h)
# rear, px of the rear photo drawn 1480 wide: 6.727 px per mm
rx = lambda p: ph(f2(220 - p / 6.727), "REAR", "rear panel", 0.4)
rz = lambda p: ph(f2(Hf - (p - 923) / 6.727), "REAR", "rear panel", 0.5)
R = lambda part, i, x, z, name, **k: P.put(part, f"rear.{i}", (rx(x), rz(z)), "rear", name, face="rear", face_y=6.5, **k)
R(
    "ac_inlet",
    "ac_in",
    234,
    1286,
    "Mains inlet",
    label="AC IN",
    w=ph(21.6, "REAR", "black body", 0.4),
    hgt=ph(11.6, "REAR", "black body", 0.4),
)
R("rca_red", "audio_r", 1196, 1107, "Audio out, right", label="AUDIO OUT")
R("rca_white", "audio_l", 1294, 1107, "Audio out, left", label="AUDIO OUT")
R("jack_control", "control", 1290, 1201, "Control", label="CONTROL")
R("usb_b", "usb", 1296, 1291, "USB type B", label="USB")
R("lock_slot", "lock", 990, 1104, "Lock slot")
for n, (x, z) in enumerate(((253, 1054), (1073, 1054))):
    P.place("screw_cup", f"rear_cup_{n + 1}", rx(x), 6.5, rz(z), parent="lower", face="rear")
    P.place("screw_rear", f"rear_screw_{n + 1}", rx(x), 6.5, rz(z), parent="lower", face="rear")
for n, (x, z) in enumerate(((1243, 1052), (234, 1226), (1238, 1294))):
    P.place("screw_socket", f"socket_screw_{n + 1}", rx(x), 6.5, rz(z), parent="lower", face="rear")
P.put(
    "disc_slot",
    "front.disc_slot",
    (ph(110.4, "R_FRONT", "middle", 0.8), ph(42.0, "R_FRONT", "middle", 1)),
    "front",
    "Disc slot",
    face="front",
)
P.put(
    "eject_hole",
    "front.eject_hole",
    (ph(81.7, "R_FRONT", "hole", 0.8), ph(48.3, "R_FRONT", "hole", 1)),
    "front",
    "Eject hole",
    face="front",
)

# ==== 6. PRINT: words measured on the maker's straight photo
A, B_ = Photo(f"{P.raw}/work/flat.png", "TOP", (0.125, 0, 0)), Photo(f"{P.raw}/work/flat.png", "TOP", (0.125, 0, 130))


def word(q, t, x, y, cap=2.8, c=WHT, gap=1.1, **k):
    r = q.word(t, x, y, cap, gap=gap)
    P.text(t, r, src="TOP", color=c, **k)


def line(pts, w=0.35, c=WHT, src="M14", **k):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_line",
        [f2(min(xs)), f2(min(ys)), f2(max(xs)), f2(max(ys))],
        src,
        points=[[f2(a), f2(b)] for a, b in pts],
        line_mm=w,
        color=c,
        **k,
    )


SH = dict(level=0.25)
SG = dict(SH, gap=0.55)
for t, x, y, cap, k in (
    ("SOURCE SELECT", 468, 626, 2.8, {}),
    ("MP3/AAC", 523, 684, 3.0, {}),
    ("WAV/AIFF", 523, 725, 3.0, {}),
    ("TRACK SEARCH", 177, 834, 2.8, {}),
    ("IN/CUE", 490, 835, 2.3, {}),
    ("OUT", 670, 835, 2.3, {}),
    ("RELOOP/EXIT", 879, 835, 2.3, {}),
    ("LOOP", 973, 907, 2.8, {}),
    ("BEAT LOOP", 1179, 834, 2.3, {}),
    ("VINYL MODE", 1510, 841, 2.3, {}),
    ("SEARCH", 177, 1018, 2.8, {}),
    ("−", 1074, 982, 2.0, {}),
    ("+", 1285, 981, 2.3, {}),
):
    word(A, t, x, y, cap, **k)
for t, x, y, cap in (
    ("TEMPO", 1620, 174, 2.8),
    ("0", 1515, 643, 2.5),
    ("PLAY/PAUSE", 160, 895, 2.8),
    ("REV", 492, 1118, 2.8),
    ("FWD", 1271, 1119, 2.8),
    ("MULTI PLAYER", 1502, 1176, 2.0),
):
    word(B_, t, x, y, cap)
P.brand([174.0, 279.0, 202.0, 285.5], "TOP", "product name: write the neutral name of your model here")
P.brand([84.5, 3.8, 136.5, 12.3], "M14", "maker logo")
P.brand([42.5, 83.8, 54.0, 92.3], "TOP", "compact disc logo")
ON = dict(level=0.6, note="on the key")
for t, x, y, cap, k in (
    ("USB", 171, 414, 2.8, ON),
    ("STOP", 171, 447, 2.8, ON),
    ("DISC", 1586, 467, 2.8, ON),
    ("PLAYLIST", 1331, 650, 2.6, ON),
    ("BPM", 1585, 630, 3.2, ON),
    ("LOCK", 1584, 667, 3.2, ON),
):
    word(A, t, x, y, cap, **k)
word(B_, "CUE", 160, 711, 3.1, level=1.6, note="on the key")


def icon(ids, what, **k):
    fs = [T.F[i] for i in ids]
    P.print(
        "printed_icon",
        [f2(min(f["x0"] for f in fs)), f2(min(f["y0"] for f in fs)), f2(max(f["x1"] for f in fs)), f2(max(f["y1"] for f in fs))],
        "M14",
        icon=what,
        outlines=[[[f2(x), f2(y)] for x, y in f["pts"]] for f in fs],
        color=WHT,
        **k,
    )


def inbox(a, b, c, d, w=14, fill=True):
    return [
        f["id"]
        for f in T.F.values()
        if f.get("pts")
        and f.get("closed")
        and (f.get("fill") or not fill)
        and f["x0"] >= a
        and f["y0"] >= b
        and f["x1"] <= c
        and f["y1"] <= d
        and max(f["w"], f["h"]) < w
        and not (f["kind"] == "circle" and 1.2 < f["w"])
    ]


for (a, b, c, d), w, k in (
    ((16, 77.5, 28, 89), "laptop and a short bar: hold the key", ON),
    ((88, 77.5, 102, 89), "USB fork and a short bar", ON),
    ((118, 77.5, 132, 89), "disc and a short bar", ON),
    ((190, 23.5, 206, 33), "power sign and a short bar", ON),
    ((192, 51, 205, 56.5), "eject sign", ON),
    ((16, 32.5, 28, 43), "USB fork and a short line", {}),
    ((9.5, 110, 18, 117), "track back", dict(level=1.5)),
    ((27, 110, 35.5, 117), "track forward", dict(level=1.5)),
    ((9.5, 133, 18, 140.5), "search back", dict(level=1.5)),
    ((27, 133, 35.5, 140.5), "search forward", dict(level=1.5)),
    ((12, 256, 30, 267), "play arrow, stroke, two bars", dict(level=1.6)),
    ((162, 17.5, 169.5, 23), "bent arrow", SH),
    ((16, 57.5, 28, 62), "short bar: hold the key", ON),
):
    L = inbox(a, b, c, d) or inbox(a, b, c, d, fill=False)
    if L:
        icon(L, w, **k)
    else:
        print("no icon", w)
for x0, x1, y in (
    (33.3, 84.3, 81.5),
    (106.3, 113.7, 81.5),
    (68, 77.5, 113.5),
    (90.4, 106, 113.5),
    (142.5, 145.8, 113.5),
    (148.2, 152, 113.5),
):
    line([(x0, y), (x1, y)], 0.4)
for (x0, x1, y), k in (((39.9, 43.2, 35.0), SH), ((40.4, 43.6, 60.9), SH)):
    line([(x0, y), (x1, y)], 0.7, **k)
for x, y in ((40.4, 20.8), (42.3, 46.9)):
    P.print("printed_box", [x - 0.5, y - 0.5, x + 0.5, y + 0.5], "TOP", color=WHT, **SH)
for t, r in (("TEMPO RANGE", [176.6, 120.2, 197.5, 122.4]), ("MASTER TEMPO", [175.1, 135.2, 197.5, 137.4])):
    P.text(t, r, src="TOP", color=WHT)
for t, r in (
    ("TIME MODE", [41.75, 19.75, 57.8, 22.0]),
    ("AUTO CUE", [43.8, 33.85, 58.1, 36.1]),
    ("DISPLAY", [43.6, 45.85, 55.15, 48.0]),
    ("UTILITY", [44.25, 59.9, 54.75, 62.1]),
    ("BACK", [168.9, 19.25, 176.45, 21.5]),
    ("SELECT PUSH", [160.0, 41.9, 179.6, 44.2]),
):
    P.text(t, r, src="TOP", color=WHT, **SH)
for cx, cy, w, t in ((491.5, 983, 137, "HOT LOOP"), (671, 983, 164, "OUT ADJUST"), (1179, 982, 162, "LOOP DIVIDE")):
    r = A.field(cx, cy, w * 0.125, 3.2)
    P.print("printed_box", r, "TOP", color="#dcdcdf", corner_r=0.5)
    wd = r[2] - r[0] - 2
    P.text(t, [f2(r[0] + 1), f2(r[1] + 0.5), f2(r[2] - 1), f2(r[3] - 0.5)], src="TOP", color="#1a191c")
P.print(
    "printed_frame",
    [f2(v) for v in T["F1038"].rect],
    "M14",
    line_mm=1.1,
    corner_r=4.0,
    color="#f4f4f6",
    level=0.6,
    note="white band round BPM LOCK, lights",
)
# tempo scale and the small dots
for i in range(51):
    y = 160.6 + 100.4 * i / 50
    a, b = (193.3, 211.3) if i % 5 == 0 else (194.4, 210.2)
    [line([(u, y), (v, y)], 0.4 if i % 5 == 0 else 0.25) for u, v in ((a, 200.7), (203.2, b))]
P.print(
    "printed_dots",
    [188.4, 163.5, 189.4, 258.5],
    "M14",
    points=[[188.9, f2(164.2 + 2.0 * i)] for i in range(47) if not 22 < i < 26],
    dot_mm=0.45,
    color=WHT,
)
line([(187.6, 160.6), (190.1, 160.6)], 0.4)
line([(187.6, 261.0), (190.2, 261.0)], 0.35)
line([(188.9, 259.7), (188.9, 262.3)], 0.35)
for i in ("F1226", "F1227"):
    icon([i], "thin curved arrow round the jog")
for x0, x1, y in ((60.4, 63.3, 266.0), (157.1, 160.2, 266.0)):
    line([(x0, y), (x1, y)], 0.4, src="TOP")
line([(158.6, 264.5), (158.6, 267.5)], 0.4, src="TOP")
# display picture
LC = dict(level=0.27, note="lit picture, drawn as an example")
for t, x, y, w, h, c in (
    ("01", 635, 260, 72, 50, "#dff6ff"),
    ("04:58 88", 832, 262, 236, 46, "#dff6ff"),
    ("REMAIN", 721, 237, 72, 10, "#dff6ff"),
    ("TEMPO %", 1072, 237, 98, 10, "#dff6ff"),
    ("0.00", 1082, 262, 76, 38, "#dff6ff"),
    ("126.0", 1072, 306, 88, 34, "#dff6ff"),
    ("BPM", 1141, 322, 34, 14, "#dff6ff"),
    ("±16", 1146, 262, 28, 12, "#ff3a2c"),
    ("INFO", 643, 372, 46, 14, "#dff6ff"),
):
    P.text(t, [f2((x - w / 2) / 8), f2((y - h / 2) / 8), f2((x + w / 2) / 8), f2((y + h / 2) / 8)], src="TOP", color=c, **LC)
P.print(
    "printed_frame", [f2(597 / 8), f2(356 / 8), f2(691 / 8), f2(388 / 8)], "TOP", line_mm=0.3, corner_r=0.4, color="#dff6ff", **LC
)
P.print(
    "printed_frame",
    [f2(1018 / 8), f2(286 / 8), f2(1121 / 8), f2(328 / 8)],
    "TOP",
    line_mm=0.3,
    corner_r=0.1,
    color="#dff6ff",
    **LC,
)
P.print("printed_box", [f2(714 / 8), f2(318 / 8), f2(988 / 8), f2(329 / 8)], "TOP", color="#b5261c", **LC)


# rear
def rr(x0, y0, x1, y1):
    return [f2(rx(x1)), f2(rz(y1)), f2(rx(x0)), f2(rz(y0))]


RT = lambda t, b, c=GRY: P.text(t, rr(*b), src="REAR", face="rear", color=c)
RF = lambda *b, **k: P.print("printed_frame", rr(*b), "REAR", face="rear", line_mm=0.4, corner_r=1.2, color=GRY, **k)
RB = lambda *b: P.print("printed_box", rr(*b), "REAR", face="rear", color=GRY, corner_r=1.0)
DK = "#1b1b1d"
RF(148, 1157, 314, 1336)
RB(148, 1157, 314, 1193)
RT("AC IN", (202, 1166, 262, 1184), DK)
RF(883, 1052, 1043, 1159)
RF(1135, 1027, 1351, 1157)
RB(1060, 1090, 1135, 1158)
RT("AUDIO", (1064, 1102, 1133, 1120), DK)
RT("OUT", (1076, 1127, 1120, 1145), DK)
RF(1060, 1160, 1349, 1240)
RB(1060, 1160, 1194, 1240)
RT("CONTROL", (1072, 1191, 1181, 1210), DK)
RF(1060, 1243, 1349, 1340)
RB(1060, 1243, 1194, 1340)
RT("USB", (1071, 1281, 1116, 1300), DK)
RT("R", (1183, 1037, 1194, 1051))
RT("L", (1292, 1037, 1301, 1051))
P.print("printed_icon", rr(1123, 1279, 1183, 1302), "REAR", face="rear", icon="USB fork", color=DK)
P.print("printed_icon", rr(890, 1087, 919, 1126), "REAR", face="rear", icon="lock with a K", color=GRY)
for x0, x1, w in ((203, 218, "right"), (1111, 1126, "left")):
    P.print(
        "printed_icon", rr(x0, 1049, x1, 1061), "REAR", face="rear", icon=f"small arrow to the {w}, toward the screw", color=GRY
    )
RF(508, 1219, 972, 1337, note="rating plate; one upright line at 43 %, one cross line at 40 % of the right field")
RT("MULTI PLAYER", (545, 1260, 669, 1274))
RT("220-240 V ~", (807, 1226, 912, 1243))
RT("50/60 Hz  16 W", (799, 1247, 921, 1262))
P.brand(rr(532, 1235, 684, 1252), "REAR", "maker logo, small", face="rear")
P.brand(rr(524, 1276, 692, 1333), "REAR", "three lines with the product name", face="rear")
P.brand(rr(719, 1274, 960, 1333), "REAR", "maker name and country, three lines", face="rear")
P.brand(rr(302, 1052, 832, 1127), "REAR", "maker logo, large", face="rear")
P.brand(rr(335, 1228, 490, 1332), "REAR", "approval signs", face="rear")
P.brand([f2((492 - 63) / 6.205), f2(Hf - 29.5), f2((1008 - 63) / 6.205), f2(Hf - 17.8)], "R_FRONT", "maker logo", face="front")
P.brand([24.7, f2(Hf - 31), 125, f2(Hf - 16.5)], "LEFT", "maker logo", face="left")
P.brand([26, f2(Hf - 31), 126, f2(Hf - 16.5)], "RIGHT", "maker logo", face="right")

# ==== 7. PROOF AND WORDS
if os.path.exists(f"{P.raw}/work/flatfit.json"):
    P.flat_file("TOP", "work/flatfit.json", "every control of the packet laid on the maker's straight photo")
for k, f in (("ANGLE", "cam-angle"), ("R_TOP", "cam-rtop"), ("W_TOP", "cam-wtop")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "The manual only draws the player from above. Heights come from the straight rear, front, left and right photos; their cameras stood about 0.35 to 0.65 m away, so every height was corrected for that and for the published 107 mm.",
    "The underside was only seen on a sale photo of two white units: corner fields, pads and eject pin are placed from it within a few millimetres.",
    "How deep the disc slot goes and the inside were not seen from outside; the service manual shows the inside as exploded views.",
]
P.brief = dict(
    summary="Compact single CD and USB player, black metallic cover over a narrower black lower case, a silver jog ring with 24 facets and a grooved black plate, square keys with lamps, a gloss display panel, a disc slot in the front.",
    start_from="The CDJ-850 packet for the rear sockets and screws; everything on the top is its own.",
    new_shapes=[
        "Jog ring with 24 slightly hollow facets.",
        "Square key with a thin gap, and a raised square frame for power and DISC.",
        "Tempo cap with hollow slopes.",
        "Lens-shaped disc slot and a trapezium apron below it.",
    ],
)
P.play = [
    "Put in a disc, or a USB stick under the lid, then choose the source with the three square keys.",
    "PLAY/PAUSE and CUE: transport.",
    "Jog: nudge, or scratch when VINYL MODE is on.",
    "IN/CUE, OUT, RELOOP/EXIT: loops; BEAT LOOP minus and plus: loops of set length.",
    "TEMPO slider, TEMPO RANGE, MASTER TEMPO (keeps the key).",
    "BPM LOCK keeps the tempo for the next track.",
    "SELECT PUSH and BACK: browse; PLAYLIST shows the lists.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
