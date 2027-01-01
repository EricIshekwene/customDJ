"""Numark TT250USB packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Motor, platter, spindle, arm parts and headshell are those of the Reloop RP-2000 MK2 (measured before, same builder: same case size, platter and arm).
New here: every place on the top, case, feet, strobe lamp, keys, tempo field, arm base heights, rear sockets, hinges, dust cover and words.
"""

import copy, json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from derive import Derived
from quick import borrow, paint, see

ID = "numark-tt250usb"
P = Derived(
    "reloop-rp-2000-mk2",
    ID,
    raw=os.environ.get("RAW", f"/home/user/raw/{ID}"),
    kit=KIT,
    sister="Reloop RP-2000 MK2",
    planes=False,
)
f2 = lambda v: round(float(v), 2)
# ==== 1. SOURCES
M = "manual/a6044417-ec83-45ce-a49f-363b22c262f4.pdf"
P.source("T4", M, page=4, title="TT250USB user guide p.4: true-to-scale top view (vector, half-mm grid)", tag="drw", tol=0.2)
P.source("T23", M, page=23, title="TT250USB user guide p.23: specifications")
P.source(
    "T_TOP", "photo/numark_TT250USB_ortho_1200x750_web.png", title="Maker picture, straight from above", tag="photo", tol=0.5
)
P.source(
    "T_REAR",
    "photo/numark_TT250USB_rear_1200x750_web.png",
    title="Maker picture, straight rear view, sides cut off",
    tag="photo",
    tol=0.5,
)
P.source(
    "T_DJ",
    "photo/djworx_TT250USB_angle_nocover_10x8_media.jpg",
    title="Maker picture, from the front right, no cover, 2048 px",
    tag="photo",
    tol=0.7,
)
for k, f, t in (
    ("T_DJC", "djworx_TT250USB_angle_10x8_media", "cover closed"),
    ("T_DJU", "djworx_TT250USB_angle_cover_up_10x8_media", "cover open"),
    ("T_NA", "numark_TT250USB_angle_1200x750_web", "cover closed, 1200 px"),
    ("T_NU", "numark_TT250USB_angle_coverup_1200x750_web", "cover open, 1200 px"),
    ("T_NN", "numark_TT250USB_angle_nocover_1200x750_web", "no cover, 1200 px"),
):
    P.source(k, f"photo/{f}.jpg", title="Maker picture from the front right: " + t)
for k, f, t in (
    ("B01", "bonedo_01_numark_TT250USB_070-2048x1205", "everything in the box, platter off"),
    ("B02", "bonedo_02_numark_TT250USB_071", "with closed cover"),
    ("B03", "bonedo_03_numark_TT250USB_075-2048x1205", "strobe lamp, START/STOP and speed keys"),
    ("B04", "bonedo_04_numark_TT250USB_076-2048x1365", "front right corner with headshell and tempo field"),
    ("B05", "bonedo_05_numark_TT250USB_077-2048x1205", "target light and model name"),
    ("B10T", "bonedo_10_numark_TT250USB_089-2048x1205", "with open cover"),
    ("B11T", "bonedo_11_numark_TT250USB_090-2048x1205", "from the front left, high"),
    ("B13", "bonedo_13_numark_TT250USB_092-2048x1205", "nearly straight from above"),
    ("G06", "googleapis_06_numark_TT250USB_084-2048x1205", "arm base, close"),
    ("G14", "googleapis_14_numark_TT250USB_096-2048x1205", "foot and case corner, close"),
    ("G15", "googleapis_15_numark_TT250USB_097-2048x1205", "headshell and arm socket, close"),
    ("G88", "googleapis_88_numark_TT250USB_088-2048x1204", "whole rear, cover closed"),
):
    P.source(k, f"photo/{f}.jpg", title="Test photo of a real TT250USB: " + t, tag="photo", tol=0.8)
for k, f, t in (
    ("T_DT", "djtechtools_tt250USB-numark-turntable.jpg", "news picture 2015"),
    ("T_TIP", "digitaldjtips_Numark-TT250-USB.jpg", "news picture 2015"),
    ("T_RK", "rekkerd_Numark-TT250USB.jpg", "news picture"),
):
    P.source(k, "photo/" + f, title="TT250USB, " + t)
t = lambda v, how="read on the drawing", tol=0.2: drw(f2(v), "T4", how, tol)
CAMS = "B01+B11T+B13+T_DJ"
ph = lambda v, how="solved cameras of four photos", tol=0.8, src=CAMS: photo(f2(v), src, how, tol)
H = ph(83.0, "four solved photos: bottom of the feet 83.05 below the top face, misfit 1 mm or less at 14 places", 0.8)
HZ = 83.0
UP = HZ - 81.93
MX, MY, CX, CY, PX, PY = 225.0, 176.0, 178.5, 174.9, 376.5, 95.0
# ==== 2. WHAT IT IS
W, D = pub(450, "T23"), pub(352, "T23")
P.identity = dict(
    brand="Numark",
    model="TT250USB",
    maker="inMusic Brands (Numark)",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2015, "T_DT", "shown August 2015"),
    status="discontinued",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product',
)
FEET = [(29.1, 29.1), (420.9, 29.1), (29.1, 322.9), (420.9, 322.9)]
GREYT = "#2b2c2f"
P.body(
    W,
    D,
    H,
    ph(28.1, "lower edge of the case, 54.9 below the top face", 0.8),
    corner_r=est(1.5, "nearly sharp corners in the photos", 1),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(152, "T23", "with the closed dust cover"), weight_kg=pub(7.5, "T23")),
    measured=dict(
        body_bottom_above_desk_mm=ph(28.1),
        overall_height_without_cover_mm=ph(135.3, "screw on the arm bracket, 52.3 above the top face"),
    ),
    feet=dict(
        count=4,
        dia_mm=52.0,
        diameter_mm=52.0,
        centres_mm=[dict(x=a, y=b) for a, b in FEET],
        shape="ring with a ribbed lower half under a round sleeve",
    ),
    engine=dict(
        body_color=GREYT,
        face_color=GREYT,
        top_color=GREYT,
        legend_color="#dededf",
        legend_dim_color="#8e8e8e",
        top_roughness=0.5,
        top_metalness=0.3,
    ),
)
P.top = type(P.top)(HZ, 352.0) if abs(P.top.H - HZ) > 0.01 else P.top
P.materials = [
    dict(part="top plate", material="steel sheet (est)", finish="dark grey metallic paint, satin", color=GREYT, src="B13"),
    dict(part="case", material="ABS (est)", finish="dark grey, very fine grain", color="#27282b", src="B03"),
    dict(part="platter", material="die-cast aluminium", finish="turned rim, strobe dots on black", color="#b9b9bb", src="B01"),
]
P.specs = dict(
    drive="direct drive",
    speeds="33 1/3 and 45 rpm",
    tempo_range_pct="+-10",
    platter_mm=332,
    platter_weight_g=740,
    tonearm="static balance, S-shaped",
    effective_length_mm=230,
    overhang_mm=15.2,
    offset_angle_deg=22,
    power="115/230 V, 15 W, cable attached",
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="REMOTE START/STOP, 3.5 mm", count=1),
    dict(panel="rear", what="fixed mains cable", count=1),
    dict(panel="rear", what="fixed audio cable, 2 RCA plugs, ground wire", count=1),
    dict(panel="below the platter", what="voltage selector", count=1),
]
P.checks.clear()
P.check("depth of the top drawing at the published width of 450", 351.9, 352, "T4", 0.3)
P.check("platter in the top drawing", 332.0, 332, "T4", 0.2)
P.check("height with the cover: top face 83.0 and cover 69.0", 152.0, 152, "G88+B02", 1.5)
P.check("headshell screws read in two photos: distance", 12.8, 12.7, "B11T+B13", 0.3)
P.check("pivot of the arm in the photo from above against the drawing, from the left edge", 376.3, 376.5, "B13+T4", 0.8)
P.check("front edge of the headshell from the pivot, two photos", 239.3, 240.8, "B11T+B13", 2)
P.old_gaps = []
# ==== 3. WHAT GOES AWAY
P.drop(
    "deck.power",
    "deck.power.cap",
    "deck.strobe_light",
    "deck.start_frame",
    "deck.start_stop",
    "deck.key_frame",
    "deck.speed_33",
    "deck.speed_45",
    "deck.light_pod",
    "deck.stylus_light",
    "deck.stylus_light_switch",
    "pitch.slot",
    "pitch.fader",
    "rear.blank_plate",
    "rear.serial_label",
    "rear.ac_in",
    "lower.inlet_box",
    "lower",
    "audio_cable",
    "hinge_l",
    "hinge_r",
    *[f"hinge_{a}.groove_{n}" for a in "lr" for n in (1, 2)],
    *[f"foot_{a}{b}" for a in ("rl", "rr", "fl", "fr") for b in ("", ".neck")],
    "tonearm.anti_skating.housing",
)
P.drop_prints(lambda f: True)
for i in P.items:  # everything else keeps its height over the top face
    if "z" in i and i.get("face") is None:
        i["z"] = f2(float(i["z"]) + UP)
# ==== 4. CASE
GR, BLK = "#27282b", "#141415"
c = P.parts["case"]
c["name"] = "Case"
c["size"] = dict(w=W, d=D, h=ph(49.9, "from 28.1 to 78.0"))
c["dims"] = dict(
    break_below_top=ph(35.4, "fine line along all four walls", 0.8), inset_bottom=ph(4.1, "the lower part leans in", 0.8)
)
c["profile"] = dict(
    kind="solids",
    c="photo",
    src=CAMS,
    tol=0.8,
    base="lower edge of the case",
    solids=[
        dict(inset=[[4.1, 0], [0.25, 19.4]], w=450, d=352, r=2),
        dict(inset=[[0, 19.3], [0, 49.9]], w=450, d=352, r=1.5),
        dict(cut=True, box=[62.5, 1.2, 22.8], at=[-6.1, -176, 21.5]),
        dict(cut=True, box=[12.0, 30, 11.0], at=[12.1, -176, 24.5]),
        dict(cut=True, box=[9.0, 30, 9.0], at=[-27.8, -176, 25.5]),
    ],
)
c.update(
    colour=GR,
    finish="dark grey, very fine grain",
    maker_part_no=None,
    detail=[
        "Upright wall from the top plate down to a fine line 35.4 below the top face, then a flat lower part that leans in by 4 mm."
    ],
    build=["Two stacked boxes."],
    unknown=["wall thickness, ribs, underside"],
)
see(P, "case", ("B03", "front left corner"), ("G88", "rear wall"), ("T_DJ", "front and right wall"))
k = P.parts["top_cover"]
k["size"].update(w=W, d=D, h=ph(5.0, "dark edge between top and wall", 1))
k["dims"].update(corner_r=est(1.5, "corners", 1), edge_bevel=t(2.2, "double line along the edge", 0.5), well_dia=t(335.0))
paint(P, "top_cover", colour=GREYT)
k.update(finish="dark grey metallic paint, satin", maker_part_no=None)
see(P, "top_cover", ("T4", "outline and openings"), ("B13", "colour"))
P.item("cover")["x"], P.item("cover")["y"] = MX, MY
w_ = P.parts["platter_well"]
see(P, "platter_well", ("B01", "recess without the platter"))
paint(P, "platter_well", colour=GREYT)
P.part(
    "lower_chassis",
    "Underside with four foot sleeves",
    "chassis",
    dict(
        w=est(436, "inside the case", 3),
        d=est(338, "inside the case", 3),
        h=ph(9.9, "from the sleeve ends, 19.7 above the desk", 1),
    ),
    dims=dict(sleeve_dia=photo(52.0, "G14", "as wide as the foot", 1)),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=GR,
    finish="dark grey, fine grain",
    profile=dict(
        kind="solids",
        c="photo",
        src="G14+T_DJ",
        tol=1,
        base="lower end of the sleeves",
        solids=[dict(box=[436, 338, 1.5], r=3, at=[0, 0, 8.4])]
        + [dict(rz=[[0, 0], [25.2, 0], [26, 0.8], [26, 8.6], [0, 8.6]], at=[f2(a - MX), f2(MY - b), 0]) for a, b in FEET],
    ),
    refs=[("G14", "sleeve over the foot"), ("T_DJ", "sleeve at the front")],
    build=["Flat plate with four round sleeves."],
    unknown=["no picture of the underside was found"],
)
P.place("lower_chassis", "lower", MX, MY, ph(19.7, "lower end of the sleeves", 1), parent="body")
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=ph(52.0, "four photos"), h=ph(13.0, "top of the bright ring", 1.2)),
    dims=dict(joint_z=ph(6.0, "fine joint above the ribbed part", 1), ribs=est(90, "fine ribs, not counted", 20)),
    look=dict(type="foot"),
    material="rubber below, plastic and bright ring above",
    colour=BLK,
    finish="black, top edge bright",
    profile=dict(
        kind="solids",
        c="photo",
        src="T_DJ+G14+B01",
        tol=1,
        solids=[
            dict(rz=[[0, 0], [23.5, 0], [25.4, 1.2], [25.6, 5.6], [0, 5.6]]),
            dict(rz=[[0, 5.5], [25.2, 5.5], [25.2, 6.1], [26, 6.4], [26, 11.4], [0, 11.4]]),
            dict(rz=[[0, 11.3], [26, 11.3], [25.6, 12.4], [24.2, 13], [0, 13]], colour="#c9c9cb", metal=True),
        ]
        + [
            dict(
                box=[0.5, 0.5, 4.2],
                at=[f2(25.5 * math.cos(a * math.pi / 45)), f2(25.5 * math.sin(a * math.pi / 45)), 1.3],
                turn=a * 4,
            )
            for a in range(90)
        ],
    ),
    refs=[("G14", "whole foot, close"), ("T_DJ", "bright upper edge"), ("B01", "front feet")],
    build=["Ribbed rubber ring, plain ring above, bright bevelled top edge."],
    unknown=["the height can be turned; drawn as in the maker picture"],
)
P.part(
    "foot_neck",
    "Foot, neck",
    "foot",
    dict(dia=ph(42.0, "dark gap between foot and sleeve", 3), h=ph(6.8, tol=1)),
    look=dict(type="foot"),
    material="plastic",
    colour="#0d0d0e",
    finish="black",
    refs=[("G14", "dark neck")],
    build=["Short cylinder."],
)
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot", f"foot_{n}", ph(a), ph(b), 0.0, parent="lower")
    P.place("foot_neck", f"foot_{n}.neck", ph(a), ph(b), 12.95, parent=f"foot_{n}")
# ==== 5. DECK
for i in ("deck.platter", "deck.spindle"):
    P.move(i, t(CX), t(CY))
    P.change(i, z_base=f2(float(P.item(i)["ready"]["z_base"]) + UP))
for i in ("deck.slip_mat", "platter_well"):
    P.item(i)["x"], P.item(i)["y"] = CX, CY
pl = P.item("deck.platter")["ready"]
if "slipmat" in pl:
    pl["slipmat"].update(ring_w=0)
see(
    P,
    "platter",
    ("T4", "circles of 332, 300.4, 297.8 mm"),
    ("B01", "platter from above, with two finger holes and two round openings"),
    ("B13", "on this unit"),
)
see(P, "slip_mat", ("B13", "on this unit"))
see(P, "spindle", ("T_DJ", "on this unit"))
disc = lambda r, z, h, **k: dict(cyl=[2 * r, h], at=[0, 0, z], **k)
CIR = [[f2(19.8 * math.cos(a * math.pi / 24)), f2(19.8 * math.sin(a * math.pi / 24))] for a in range(48)]
P.part(
    "adapter_well",
    "Seat for the 45 adapter",
    "panel",
    dict(
        dia=t(40.1),
        h=est(
            15.0,
            "the rear part is deep, so that the adapter tips up when it is pressed there; the dark step is 4.7 mm wide in the photo from above, which would be up to 17 deep",
            5,
        ),
    ),
    dims=dict(
        opening_dia=t(40.1),
        shelf_depth=est(3.0, "shade in the photo", 2),
        step_y=photo(-6.8, "B13", "upper edge of the dark step", 1),
    ),
    look=dict(type="panel"),
    material="steel sheet",
    colour=GREYT,
    finish="as the top plate",
    profile=dict(
        kind="solids",
        c="photo",
        src="B13+B11T",
        tol=1.5,
        base="15 below the top face",
        solids=[
            disc(20.05, 0, 15.0),
            disc(19.8, 12.0, 6, cut=True),
            dict(cut=True, box=[44, 20, 16], at=[0, -16.8, 0.8], within=dict(xy=CIR, h=20)),
        ],
    ),
    refs=[("T4", "outline"), ("B13", "step"), ("B11T", "step from the front")],
    build=["Round sunk seat, rear third deeper."],
    unknown=["exact depth"],
)
P.place("adapter_well", "deck.adapter_well", t(43.5), t(30.0), HZ - 15.0)
P.part(
    "adapter_45",
    "45 adapter",
    "other",
    dict(dia=photo(39.0, "B13", "on the spindle, against the seat of 40", 1), h=est(9.0, "usual height", 2)),
    dims=dict(hole_dia=t(7.3)),
    look=dict(type="other"),
    material="aluminium",
    colour="#c7c7ca",
    finish="turned",
    profile=dict(
        kind="revolve",
        rz=[[3.65, 0], [19.1, 0], [19.5, 0.4], [19.5, 7.6], [18.6, 8.4], [6, 9], [3.65, 8.4], [3.65, 0]],
        c="photo",
        src="B01+B13",
        tol=1,
    ),
    refs=[("B01", "loose"), ("B13", "on the spindle")],
    build=["Turned disc with a centre hole."],
)
P.place(
    "adapter_45",
    "deck.adapter_45",
    t(43.5),
    t(30.0),
    HZ - 3.0,
    parent="deck.adapter_well",
    shown=False,
    note="supplied; rests in its seat",
)
P.part(
    "power_ring",
    "Ring of the POWER switch",
    "bezel",
    dict(dia=t(27.0), h=est(4.0, "sunk bush", 1.5)),
    dims=dict(opening_dia=t(25.0), inner_dia=t(23.0)),
    look=dict(type="bezel"),
    material="plastic",
    colour="#101011",
    finish="black, glossy",
    profile=dict(
        kind="solids",
        c="drw",
        src="T4",
        tol=0.4,
        base="4 below the top face",
        solids=[
            dict(rz=[[0, 0], [12.5, 0], [12.5, 4.0], [13.5, 4.0], [13.4, 4.5], [11.5, 4.9], [10.8, 4.4], [8.9, 1.0], [0, 1.0]])
        ],
    ),
    refs=[("T4", "rings 27, 25 and 23"), ("B11T", "sunk bush")],
    build=["Flat ring with a sunk bush."],
)
P.place("power_ring", "deck.power_ring", t(22.0), t(77.0), HZ - 4.0)
P.part(
    "power_button",
    "POWER switch",
    "button",
    dict(dia=t(17.5), h=est(2.2, "a little below the top face", 1)),
    dims=dict(face_dia=t(15.0), mark_w=photo(1.1, "B13", "short light line", 0.4), mark_d=photo(3.2, "B13", tol=0.5)),
    look=dict(type="button", style="round"),
    material="plastic",
    colour="#2b2c2e",
    finish="dark grey, satin",
    profile=dict(
        kind="solids",
        c="drw",
        src="T4+B11T",
        tol=0.6,
        solids=[
            dict(rz=[[0, -0.2], [8.75, -0.2], [8.75, 1.6], [7.5, 2.2], [0, 2.0]]),
            dict(box=[1.1, 3.2, 0.1], at=[0, -1.8, 2.0], colour="#e6e6e6"),
        ],
    ),
    refs=[("T4", "rings 17.5 and 15 with a mark"), ("B11T", "face with a short light mark")],
    build=["Flat round key with a light bar."],
)
P.put(
    "power_button",
    "deck.power",
    (t(22.0), t(77.0)),
    "deck",
    "POWER",
    h_seat=-3.0,
    manual_ref="6 power",
    motion=dict(kind="press", travel_mm=2.0),
)
arcp = lambda r, a0, a1, n=14: [
    [f2(r * math.cos(math.radians(a0 + (a1 - a0) * i / n))), f2(r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]
    for i in range(n + 1)
]
WIN = lambda r0, r1, a0, a1: arcp(r1, a0, a1) + arcp(r0, a1, a0)
P.part(
    "strobe_tower",
    "Strobe lamp housing",
    "lamp",
    dict(dia=t(28.0), h=ph(15.5, "upper rim 15.0 and 16.9 in two photos", 1)),
    dims=dict(
        top_dia=t(26.0),
        window_from_z=photo(0.4, "T_DJ", "lower edge", 0.6),
        window_to_z=photo(14.5, "T_DJ", "upper edge", 0.6),
        window_angle_deg=photo(61.0, "T_DJ", "four corners on the round wall", 4),
    ),
    look=dict(type="lamp", style="strobe"),
    material="plastic",
    colour="#161617",
    finish="black, satin; red window towards the platter",
    light=dict(colour="#ff3040", where="window towards the platter, lit when the motor is on"),
    profile=dict(
        kind="solids",
        c="photo",
        src="T4+T_DJ+B03",
        tol=0.6,
        solids=[
            dict(rz=[[0, 0], [13.9, 0], [13.6, 15.0], [13.1, 15.5], [0, 15.5]]),
            dict(cut=True, xy=WIN(12.6, 15, -33, 28), h=14.1, at=[0, 0, 0.4]),
            dict(xy=WIN(12.3, 13.65, -32.8, 27.8), h=13.9, at=[0, 0, 0.5], colour="#ff3040", glow=1.0),
        ],
    ),
    refs=[("T4", "rings 28, 27.2 and 26"), ("T_DJ", "lit window"), ("B03", "top with its print")],
    build=["Plain round post.", "Window of 61 degrees set into the wall on the right."],
)
P.put(
    "strobe_tower",
    "deck.strobe_light",
    (t(32.5), t(291.9)),
    "deck",
    "Strobe light",
    style="strobe",
    manual_ref="11 strobe light",
    light_color="#ff3040",
)
fr = lambda w, d, h, holes, lip=0: dict(xy=[[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2]], h=h, holes=holes)
rect = lambda x, y, w, d: [
    [f2(x - w / 2), f2(y - d / 2)],
    [f2(x + w / 2), f2(y - d / 2)],
    [f2(x + w / 2), f2(y + d / 2)],
    [f2(x - w / 2), f2(y + d / 2)],
]
P.part(
    "start_frame",
    "Frame of the START/STOP key",
    "bezel",
    dict(w=t(31.4), d=t(25.2), h=est(3.0, "dark gap", 1)),
    dims=dict(opening_w=t(31.4), opening_d=t(25.2)),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0e0e0f",
    finish="black",
    profile=dict(
        kind="solids",
        c="drw",
        src="T4",
        tol=0.3,
        base="3 below the top face",
        solids=[dict(box=[31.2, 25.0, 0.8]), fr(31.3, 25.1, 2.9, [rect(0, 0, 29.3, 23.3)])],
    ),
    refs=[("T4", "outline"), ("B11T", "dark gap")],
    build=["Sunk black frame."],
)
P.place("start_frame", "deck.start_frame", t(29.7), t(327.2), HZ - 3.0)
P.part(
    "start_cap",
    "START/STOP key",
    "button",
    dict(w=t(28.0), d=t(22.0), h=photo(1.6, "B03", "front side of the key shows", 0.8)),
    look=dict(type="button", style="flat"),
    material="plastic",
    colour="#c6c6c9",
    finish="silver, satin",
    profile=dict(
        kind="solids",
        c="drw",
        src="T4+B03",
        tol=0.5,
        solids=[dict(inset=[[0, -2.0], [0, 1.3], [0.3, 1.6]], w=28.0, d=22.0, r=0.4)],
    ),
    refs=[("T4", "outline"), ("B03", "colour and height")],
    build=["Flat key."],
)
P.put(
    "start_cap",
    "deck.start_stop",
    (t(29.5), t(327.4)),
    "deck",
    "START/STOP",
    cap_text="START/STOP",
    manual_ref="12 start/stop",
    motion=dict(kind="press", travel_mm=1.0),
)
P.part(
    "key_frame",
    "Frame of the speed keys",
    "bezel",
    dict(w=t(42.0), d=t(15.0), h=est(2.6, "dark gap", 1)),
    dims=dict(opening_w=t(42.0), opening_d=t(15.0), strip_w=t(39.1), strip_d=t(4.3)),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0e0e0f",
    finish="black",
    profile=dict(
        kind="solids",
        c="drw",
        src="T4",
        tol=0.3,
        base="2.6 below the top face",
        solids=[
            dict(box=[41.8, 14.8, 0.8]),
            fr(41.9, 14.9, 2.5, [rect(0, 0, 40.1, 13.0)]),
            dict(box=[39.1, 4.3, 2.4], at=[-0.1, 3.8, 0.1], r=0.2, colour="#151516"),
        ],
    ),
    refs=[("T4", "outline and lamp strip"), ("B03", "strip with SPEED")],
    build=["Sunk frame, lamp strip behind the keys."],
)
P.place("key_frame", "deck.key_frame", t(71.6), t(332.3), HZ - 2.6)
P.part(
    "speed_key",
    "Speed key",
    "button",
    dict(w=t(18.5), d=t(6.0), h=photo(0.9, "B03", "front side of the key shows", 0.6)),
    look=dict(type="button", style="flat"),
    material="plastic",
    colour="#c6c6c9",
    finish="silver, satin",
    profile=dict(
        kind="solids",
        c="drw",
        src="T4+B03",
        tol=0.5,
        solids=[dict(inset=[[0, -1.7], [0, 0.7], [0.2, 0.9]], w=18.5, d=6.0, r=0.3)],
    ),
    refs=[("T4", "outline"), ("B03", "colour")],
    build=["Flat key."],
)
P.part(
    "speed_lamp",
    "Speed lamp",
    "led",
    dict(dia=t(2.0), h=est(0.1, "flush", 0.1)),
    look=dict(type="led", style="round"),
    light=dict(colour="#ff3038", where="lights for the chosen speed"),
    material="plastic",
    colour="#e9dede",
    finish="clear",
    refs=[("T4", "circle"), ("B03", "switched off"), ("T_DJ", "red at 33")],
    build=["Flush dot."],
)
for n, a in ((33, 61.1), (45, 81.9)):
    P.put(
        "speed_key",
        f"deck.speed_{n}",
        (t(a), t(335.4)),
        "deck",
        f"Speed {n}",
        cap_text=str(n),
        manual_ref="10 speed",
        motion=dict(kind="press", travel_mm=0.8),
    )
    P.put(
        "speed_lamp", f"deck.speed_{n}_lamp", (t(a), t(328.6)), "deck", f"Lamp of speed {n}", h_seat=-0.1, light_color="#ff3038"
    )
MET = dict(metal=True)
P.part(
    "stylus_light",
    "Target light",
    "lamp",
    dict(dia=t(10.5), h=ph(11.5, "rim 10.4, middle 12.0", 1)),
    dims=dict(dome_h=est(0.8, "slightly domed top", 0.4)),
    look=dict(type="lamp", style="target_light"),
    material="metal",
    colour="#c9c9cc",
    finish="bright chrome, white top",
    light=dict(colour="#f4f7ff", where="shines towards the stylus from the side of the post"),
    profile=dict(
        kind="solids",
        c="photo",
        src="T4+T_DJ",
        tol=0.8,
        solids=[dict(rz=[[0, -1], [5.25, -1], [5.25, 10.7], [4.6, 11.3], [0, 11.5]], metal=True)],
    ),
    refs=[("T4", "circle"), ("T_DJ", "height"), ("B05", "on a real unit")],
    build=["Round bright post."],
)
P.put(
    "stylus_light",
    "deck.stylus_light",
    (t(272.0), t(333.9)),
    "deck",
    "Target light",
    raised=True,
    h_up=11.5,
    manual_ref="13 target light",
)
P.part(
    "light_switch",
    "Button of the target light",
    "button",
    dict(dia=t(6.0), h=ph(3.9, tol=0.7)),
    look=dict(type="button", style="round"),
    material="metal",
    colour="#c9c9cc",
    finish="bright chrome",
    profile=dict(
        kind="solids",
        c="photo",
        src="T4+T_DJ",
        tol=0.6,
        solids=[dict(rz=[[0, -1], [3.0, -1], [3.0, 3.4], [2.5, 3.8], [0, 3.9]], metal=True)],
    ),
    refs=[("T4", "circle"), ("T_DJ", "height"), ("B05", "on a real unit")],
    build=["Small round post."],
)
P.put(
    "light_switch",
    "deck.stylus_light_switch",
    (t(283.5), t(333.9)),
    "deck",
    "Target light button",
    manual_ref="13 target light",
    motion=dict(kind="press", travel_mm=1.5),
)
P.part(
    "shell_stand",
    "Hole for a spare headshell",
    "bezel",
    dict(dia=t(13.0), h=est(8.0, "bush", 3)),
    dims=dict(opening_dia=t(13.0), hole_dia=t(8.0)),
    look=dict(type="bezel"),
    material="plastic",
    colour="#101011",
    finish="black",
    profile=dict(
        kind="revolve",
        rz=[[4.0, 0.8], [6.5, 0.8], [6.5, 8.0], [6.1, 8.3], [4.6, 8.3], [4.0, 7.6], [4.0, 0.8]],
        c="drw",
        src="T4+T_TOP",
        tol=0.4,
        base="8 below the top face",
    ),
    refs=[("T4", "rings 13 and 8"), ("T_TOP", "black bush")],
    build=["Flush bush with a hole of 8 mm."],
)
P.place("shell_stand", "deck.shell_stand", t(429.0), t(21.0), HZ - 8.0)
# ==== 6. TEMPO FIELD, 4.8 mm below the top face
DEEP = -4.8
FX, FY = 400.1, 233.0
P.part(
    "tempo_field",
    "Sunk tempo field",
    "panel",
    dict(
        w=t(34.0), d=t(135.5), h=photo(6.3, "T_DJ", "floor 4.7 to 5.0 below the top face at both rear corners, sheet below", 0.8)
    ),
    dims=dict(
        opening_w=t(34.0),
        opening_d=t(135.5),
        floor_below_top=photo(4.8, "T_DJ", "both rear corners", 0.5),
        slot_w=t(3.0),
        slot_len=t(103.4),
    ),
    look=dict(type="panel"),
    material="plastic",
    colour="#232426",
    finish="dark grey, glossier than the top",
    profile=dict(
        kind="solids",
        c="drw",
        src="T4+T_DJ",
        tol=0.4,
        base="6.3 below the top face",
        solids=[
            dict(box=[33.9, 135.4, 6.3]),
            dict(cut=True, box=[33.0, 134.0, 8], at=[0, 0, 1.5]),
            dict(cut=True, box=[3.0, 103.4, 5], at=[8.0, 0.5, -1]),
            dict(box=[6, 108, 0.4], at=[8.0, 0.5, 0], colour="#050505"),
        ],
    ),
    refs=[("T4", "outline and slot"), ("T_DJ", "sunk field"), ("B04", "on a real unit")],
    build=["Shallow tray with the slot of the slider."],
)
P.place("tempo_field", "pitch.field", t(FX), t(FY), HZ - 6.3)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t(16.0),
            d=t(12.5),
            h=photo(12.5, "T_DJ", "top edges 7.3 to 8.1 above the top face", 0.8),
            color="#19191a",
            finish="black",
            line=True,
            line_color="#e6e6e6",
        )
    ),
    dims=dict(line_d=photo(1.0, "T_TOP", "light line across the middle", 0.3)),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#19191a",
    finish="black, glossy",
    profile=dict(
        kind="solids",
        c="photo",
        src="T4+T_DJ",
        tol=0.8,
        solids=[
            dict(
                pts=[
                    [-6.25, 0.8],
                    [-6.1, 3.5],
                    [-5.0, 8.0],
                    [-4.4, 11.9],
                    [-3.9, 12.5],
                    [3.9, 12.5],
                    [4.4, 11.9],
                    [5.0, 8.0],
                    [6.1, 3.5],
                    [6.25, 0.8],
                ],
                d=16,
                turn=90,
            ),
            dict(box=[15.9, 1.0, 0.1], at=[0, 0, 12.45], colour="#e6e6e6"),
            dict(box=[2.0, 5, 4.0], at=[0, 0, -3.0], colour="#0b0b0b"),
        ],
    ),
    refs=[("T4", "outline"), ("T_DJ", "shape"), ("T_TOP", "light line")],
    build=["Cap with hollow front and rear, light line on top."],
)
P.put(
    "tempo_cap",
    "pitch.fader",
    (t(408.2), t(FY)),
    "pitch",
    "Pitch fader",
    h_seat=DEEP,
    slot=dict(x=408.1, y0=180.8, y1=284.2, w=3.0),
    travel_mm=99.9,
    range="+-10 %",
    orientation="vertical",
    manual_ref="15 pitch",
)
P.move("pitch.zero_light", t(389.6), t(FY))
P.change("pitch.zero_light", h_seat=DEEP, light_color="#7fe04a")
P.item("pitch.zero_light").setdefault("kw", {})["h_seat"] = DEEP
zl = P.item("pitch.zero_light")
zl.pop("ready")
zl.update(kw=dict(h_seat=DEEP, light_color="#7fe04a", manual_ref="14 zero light"), name="Zero light")
paint(P, "zero_light", light="#7fe04a", where="lights at zero")
see(P, "zero_light", ("T4", "outline 5.5 x 2.5"), ("T_DJ", "lit green"))
P.part(
    "bend_key",
    "PITCH BEND key",
    "button",
    dict(dia=t(7.0), h=photo(1.8, "T_DJ", "low dome", 0.6)),
    look=dict(type="button", style="round"),
    material="rubber (est)",
    colour="#121213",
    finish="black, domed",
    profile=dict(
        kind="revolve", rz=[[0, 0], [3.5, 0], [3.4, 0.6], [2.6, 1.4], [1.3, 1.75], [0, 1.8]], c="drw", src="T4+T_DJ", tol=0.5
    ),
    refs=[("T4", "circle"), ("T_DJ", "dome"), ("G15", "on a real unit")],
    build=["Low dome."],
)
for n, b in (("minus", 263.0), ("plus", 283.0)):
    P.put(
        "bend_key",
        f"pitch.bend_{n}",
        (t(389.6), t(b)),
        "pitch",
        f'Pitch bend {"-" if n == "minus" else "+"}',
        h_seat=DEEP,
        manual_ref="16 pitch bend",
        motion=dict(kind="press", travel_mm=0.6),
    )
# ==== 7. ARM
DZ = -1.2  # the arm base is 1.2 lower over the top face than on the sister unit
rel = lambda i: (float(P.item(i)["x"]) - 377.92, float(P.item(i)["y"]) - 95.0)
for i in P.items:
    if i["id"].startswith("tonearm.") and i.get("face") is None:
        a, b = float(i["x"]) - 377.92, float(i["y"]) - 95.0
        i["x"], i["y"] = f2(PX + a), f2(PY + b)
        if i["id"] != "tonearm.scale_plate":
            i["z"] = f2(float(i["z"]) + DZ)
B = P.parts["arm_bracket"]["profile"]["solids"][0]
B["pts"] = [[a, f2(b - (1.8 if b > 37 else 1.2 if b > 30 else 0))] for a, b in B["pts"]]
P.parts["arm_bracket"]["size"]["h"] = ph(39.7, "screw on top 52.3 above the top face in two photos", 0.8)
P.item("tonearm.pivot_screw_top")["z"] = f2(HZ + 51.9)
see(P, "arm_bracket", ("G06", "on this unit"), ("T4", "outline"))
UB = (
    -0.033 / math.hypot(0.033, 1),
    1 / math.hypot(0.033, 1),
)  # arm body: 1.9 degrees, read in the photo from above with the arm on its rest
for i, s in (
    ("tonearm.body", -21.06),
    ("tonearm.rear_shaft", -25.3),
    ("tonearm.counterweight", -30.9),
    ("tonearm.pressure_ring", -22.6),
):
    q = P.item(i)
    q["x"], q["y"] = f2(PX + UB[0] * s), f2(PY + UB[1] * s)
    q["axis"] = [round(UB[0] * (1 if i == "tonearm.body" else -1), 5), round(UB[1] * (1 if i == "tonearm.body" else -1), 5), 0.0]
SH = 24.6
US = (-math.sin(math.radians(SH)), math.cos(math.radians(SH)))
E = (389.95, 270.75)


def fillet(p, q, r, R, n=10):
    u = [(p[k] - q[k]) / math.dist(p, q) for k in (0, 1)]
    v = [(r[k] - q[k]) / math.dist(r, q) for k in (0, 1)]
    h = math.acos(sum(a * b for a, b in zip(u, v))) / 2
    L = R / math.tan(h)
    m = [(u[k] + v[k]) / math.hypot(u[0] + v[0], u[1] + v[1]) for k in (0, 1)]
    c = [q[k] + m[k] * R / math.sin(h) for k in (0, 1)]
    a, b = [math.atan2(q[1] + w[1] * L - c[1], q[0] + w[0] * L - c[0]) for w in (u, v)]
    d = (b - a + math.pi) % (2 * math.pi) - math.pi
    return [[c[0] + R * math.cos(a + d * i / n), c[1] + R * math.sin(a + d * i / n)] for i in range(n + 1)]


S0 = (UB[0] * 28.9, UB[1] * 28.9)
S1 = (-1.5, 46.9)
E0 = (E[0] - PX, E[1] - PY)
S2y = (E0[0] + 0.4578 * E0[1] + 1.5 + 0.4 * 46.9) / (0.4 + 0.4578)
S2 = (-1.5 + 0.4 * (S2y - 46.9), S2y)
TUBE = [list(S0)] + fillet(S0, S1, S2, 40) + fillet(S1, S2, E0, 49) + [list(E0)]
run = [0]
for a, b in zip(TUBE, TUBE[1:]):
    run.append(run[-1] + math.dist(a, b))
tb = P.parts["arm_tube"]
tb["profile"].update(
    path=[[round(a, 3), round(b, 3), round(-0.55 - 2.75 * s / run[-1], 3)] for (a, b), s in zip(TUBE, run)],
    c="photo",
    src="B13",
    tol=1,
)
see(P, "arm_tube", ("B13", "middle line read at 16 places"), ("T4", "shape"))
for i, s in (
    ("tonearm.locking_nut.nut", -2.09),
    ("tonearm.headshell.shell", 0),
    ("tonearm.cartridge", 0),
    ("tonearm.lead_wires", 0),
):
    q = P.item(i)
    q["x"], q["y"] = f2(E[0] + US[0] * s), f2(E[1] + US[1] * s)
    if s:
        q["axis"] = [round(US[0], 5), round(US[1], 5), 0.0]
    else:
        q["rot"] = SH
for i, a, b in (("tonearm.shell_screw_l", 361.5, 317.6), ("tonearm.shell_screw_r", 373.1, 322.9)):
    q = P.item(i)
    q["x"], q["y"] = ph(a, "two photos, .1 mm apart", 0.5, "B11T+B13"), ph(b, "two photos, .1 mm apart", 0.5, "B11T+B13")
hs = P.parts["headshell"]
hs["profile"]["solids"][0].pop("holes", None)
hs["dims"] = {k: v for k, v in hs["dims"].items() if not k.startswith("hole_")}
hs["detail"] = [
    "A flat plate with two side walls behind.",
    "Two slots with a stepped seat for the screw heads; no round holes.",
    "The maker word on top is a blank zone.",
]
see(P, "headshell", ("T4", "outline"), ("B04", "from above"), ("G15", "loose"))
see(P, "cartridge", ("B04", "black and red cartridge with a white guard"))
see(P, "locking_nut", ("G15", "open end"))
see(P, "counterweight", ("G06", "on this unit"), ("B13", "from above"))
see(P, "arm_body", ("G06", "on this unit"))
see(P, "height_ring", ("G06", "on this unit"), ("T4", "circle of 87"))
see(P, "scale_plate", ("T4", "circle of 117"))
CW = P.parts["counterweight"]
CW["size"].update(h=photo(37.0, "B13", "from the ring to the end of the thin part", 1.5))
CW["dims"].update(drum_len=photo(19.6, "B13", tol=1), stub_dia=photo(15.0, "B13", "half the width of the drum", 1))
CW["profile"] = dict(
    kind="solids",
    c="photo",
    src="B13+G06",
    tol=1,
    solids=[
        dict(
            rz=[
                [0, 0],
                [14.85, 0],
                [14.85, 15.4],
                [12.4, 19.6],
                [7.5, 19.6],
                [7.5, 36.4],
                [7.0, 37.0],
                [5.2, 37.0],
                [5.0, 34.0],
                [0, 34.0],
            ],
            metal=True,
        )
    ],
)
CW["detail"] = ["Chrome drum with a bevelled rear edge and a thinner end."]
R_ = P.parts["height_ring"]
R_["profile"] = dict(
    kind="solids",
    c="photo",
    src="T4+G06+T_DJ",
    tol=0.8,
    solids=[
        dict(rz=[[0, 0], [43.5, 0], [43.5, 9.0], [42.4, 10.0], [0, 10.0]]),
        dict(
            xy=[
                [-12.0, 36.0],
                [-9.6, 46.0],
                [-8.9, 51.0],
                [-7.4, 54.2],
                [-4.6, 56.5],
                [0, 57.3],
                [4.6, 56.5],
                [7.4, 54.2],
                [8.9, 51.0],
                [9.6, 46.0],
                [12.0, 36.0],
            ],
            h=9.4,
            round=0.4,
        ),
    ],
)
R_["size"]["dia"] = t(87.0)
R_["dims"] = dict(nose_reach=t(57.3, "round nose under the arm rest"), chamfer_in_dia=t(84.8, tol=0.6))
R_.update(
    colour=GREYT,
    finish="dark grey, smooth",
    detail=[
        "Smooth round base with a nose under the arm rest and a bulge under the ANTI-SKATING dial; the whole base turns to change the arm height."
    ],
    build=["Round base with a bevel.", "Nose toward the player."],
    maker_part_no=None,
)
S_ = P.parts["scale_plate"]
S_["size"]["dia"] = t(117.0)
for v in S_["profile"]["solids"]:
    if "rz" in v:
        v["rz"] = [[f2(a + 1.0) if a > 45 else a, b] for a, b in v["rz"]]
for i in ("tonearm.rest_housing", "tonearm.arm_rest.rest", "tonearm.arm_clamp.strap", "tonearm.arm_lifter.block"):
    P.item(i)["y"] = f2(float(P.item(i)["y"]) + 2.2)
P.item("tonearm.lifter_lever.lever")["x"] = f2(399.5)
P.part(
    "antiskate_housing",
    "Seat of the ANTI-SKATING dial",
    "other",
    dict(dia=t(26.0), h=ph(11.0, "up to the lower edge of the dial", 1)),
    look=dict(type="other"),
    material="plastic",
    colour=GREYT,
    finish="as the arm base",
    profile=dict(kind="revolve", rz=[[0, 0], [13.0, 0], [13.0, 10.4], [12.4, 11.0], [0, 11.0]], c="drw", src="T4+G06", tol=0.8),
    refs=[("T4", "round bulge of the base"), ("G06", "bulge with the dial")],
    build=["Round post that grows out of the arm base."],
)
P.place("antiskate_housing", "tonearm.anti_skating.housing", t(416.6), t(94.5), HZ + 0.6, parent="tonearm.base")
P.parts.pop("antiskate_dial")
P.part(
    "antiskate_dial",
    "ANTI-SKATING dial",
    "dial",
    dict(dia=t(23.0), h=ph(3.2, "face 14.4 to 15.1 above the top face", 0.8)),
    dims=dict(top_dia=t(20.0), bevel_dia=t(22.0)),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#1b1b1c",
    finish="black, fine ribs, light print",
    profile=dict(
        kind="solids",
        c="drw",
        src="T4+T_DJ+G06",
        tol=0.6,
        solids=[dict(rz=[[0, 0], [11.3, 0], [11.3, 2.6], [10.0, 3.2], [3.2, 3.2], [2.6, 2.4], [0, 2.4]])]
        + [
            dict(
                box=[0.6, 0.5, 2.4],
                at=[f2(11.35 * math.cos(a * math.pi / 36)), f2(11.35 * math.sin(a * math.pi / 36)), 0.1],
                turn=a * 5,
            )
            for a in range(72)
        ],
    ),
    refs=[("T4", "rings 23, 22 and 20"), ("G06", "ribs and print")],
    build=["Flat ribbed dial with a sunk middle."],
)
q = P.item("tonearm.anti_skating.dial")
q.update(x=t(416.6), y=t(94.5), z=f2(HZ + 11.6))
AT = 14.8
P.part(
    "lock_lever",
    "Lever of the height lock",
    "lever",
    dict(w=t(3.6), d=t(13.0), h=est(4.0, "low lever on the arm base", 1.5)),
    look=dict(type="switch", style="toggle"),
    material="plastic",
    colour="#141415",
    finish="black",
    profile=dict(
        kind="solids",
        c="drw",
        src="T4",
        tol=0.5,
        solids=[
            dict(xy=[[-1.1, 6.5], [1.1, 6.5], [1.8, -4.7], [1.2, -6.1], [0, -6.5], [-1.2, -6.1], [-1.8, -4.7]], h=4.0, round=0.5)
        ],
    ),
    refs=[("T4", "outline beside LOCK"), ("G06", "on a real unit")],
    build=["Flat tapered lever."],
)
P.place("lock_lever", "tonearm.lock_lever", t(391.5), t(77.0), HZ + 12.3, rot=-32, parent="tonearm.base")
P.part(
    "height_lever",
    "Lever of the height ring",
    "lever",
    dict(w=t(3.6), d=t(12.0), h=est(4.0, "low lever at the foot of the ring", 1.5)),
    look=dict(type="switch", style="toggle"),
    material="plastic",
    colour="#141415",
    finish="black",
    profile=dict(
        kind="solids",
        c="drw",
        src="T4+T_TOP",
        tol=0.5,
        solids=[dict(xy=[[-1.8, -6], [1.8, -6], [1.8, 4.2], [1.2, 5.6], [0, 6], [-1.2, 5.6], [-1.8, 4.2]], h=4.0, round=0.5)],
    ),
    refs=[("T4", "outline at 4.5 of the height scale"), ("T_TOP", "at 0.5 of the height scale")],
    build=["Flat bar that points at the scale."],
)
P.place("height_lever", "tonearm.height_lever", t(355.5), t(49.5), HZ + 1.3, rot=-25, parent="tonearm.scale_plate")
for c_, kw in (
    ("tonearm.arm", dict(x=PX, y=PY, dia=117.0, h=52.3)),
    ("tonearm.balance_weight", dict(x=f2(PX + UB[0] * -40.7), y=f2(PY - 40.7), h=50.2)),
    ("tonearm.stylus_pressure", dict(x=f2(PX + UB[0] * -26.9), y=f2(PY - 26.9), h=50.6)),
    ("tonearm.headshell", dict(x=f2(E[0] + US[0] * 40), y=f2(E[1] + US[1] * 40), h=37.7, rotation_deg=-SH)),
    ("tonearm.locking_nut", dict(x=f2(E[0] + US[0] * 6), y=f2(E[1] + US[1] * 6), h=42.4)),
    ("tonearm.height_ring", dict(x=PX, y=PY, h=10.8)),
    ("tonearm.anti_skating", dict(x=416.6, y=94.5, dia=23.0, h=AT, base_z=11.6, legend="ANTI-SKATING, 0 to 3")),
    ("tonearm.lifter_lever", dict(x=399.5, y=120.1, h=38.8, tip=dict(x=416.4, y=138.9))),
    ("tonearm.arm_lifter", dict(x=353.4, y=118.2, h=27.5)),
    ("tonearm.arm_rest", dict(x=375.9, y=147.1, h=46.4)),
    ("tonearm.arm_clamper", dict(x=374.1, y=142.6, h=42.3)),
):
    P.change(c_, **kw)
ta = next(g["control"] for g in P.groups if g["control"]["id"] == "tonearm.arm").get("tonearm")
ST = (f2(E[0] + US[0] * 62.8), f2(E[1] + US[1] * 62.8))
ta.update(
    pivot=dict(x=PX, y=PY),
    effective_length_mm=230,
    overhang_mm=15.2,
    offset_angle_deg=22,
    pivot_to_spindle_mm=dict(measured=f2(math.hypot(PX - CX, PY - CY)), published_derived=214.8),
    rest_stylus=dict(x=ST[0], y=ST[1]),
    pivot_to_stylus_line_deg=f2(math.degrees(math.atan2(ST[0] - PX, ST[1] - PY))),
    headshell_axis_deg=-SH,
    arm_axis_h_mm=35.07,
    top_h_mm=52.3,
    tube_path_rest_xy=dict(points=[[PX, PY]] + [[f2(PX + a), f2(PY + b)] for a, b in TUBE]),
    arm_rest=dict(x=375.9, y=147.1, h_mm=46.4),
    arm_lift=dict(x=353.4, y=118.2, dia_mm=5.3, h_mm=27.5),
    height_ring=dict(dia_mm=87.0, h_mm=10.8, scale="0 to 6 on the top plate", range_mm=6),
    base_well=dict(dia_mm=117.0, depth_mm=0, rings_dia_mm=[117.0, 87.0, 80.6, 35.7]),
)
ta["turret"].update(h_mm=21.4)
ta["gimbal_yoke"].update(bottom_h_mm=12.37, top_h_mm=52.1)
ta["rear_stub"].update(dir_xy=[round(-UB[0], 3), round(-UB[1], 3)])
ta["counterweight"].update(centre_behind_pivot_mm=40.7)
ta["headshell"].update(root_xy=[E[0], E[1]])
# ==== 8. REAR
P.part(
    "rear_plate",
    "Plate of the USB and REMOTE sockets",
    "panel",
    dict(
        w=photo(62.3, "T_REAR", "5.04 px per mm; the other photo gives 61.9", 0.8),
        hgt=photo(22.6, "T_REAR", "down to the line in the wall", 0.8),
        recess=est(0.2, "level with the wall", 0.3),
    ),
    look=dict(type="panel"),
    material="plastic",
    colour="#0f0f10",
    finish="black, satin",
    profile=dict(
        kind="solids",
        c="photo",
        src="T_REAR+B13",
        tol=0.8,
        base="rear wall",
        solids=[
            dict(
                xy=rect(0, 0, 62.3, 22.6),
                h=0.5,
                at=[0, 0, -0.52],
                holes=[
                    rect(-18.2, 2.9, 11.1, 10.0),
                    [
                        [f2(21.7 + 3.9 * math.cos(a * math.pi / 15)), f2(2.9 + 3.9 * math.sin(a * math.pi / 15))]
                        for a in range(30)
                    ],
                ],
            )
        ],
    ),
    refs=[("T_REAR", "outline and words"), ("G88", "place on the wall")],
    build=["Thin plate with two openings."],
)
P.place(
    "rear_plate",
    "rear.plate",
    photo(218.9, "T_REAR+B13", tol=1),
    0.0,
    photo(HZ - 22.0, "T_REAR", tol=0.8),
    axis=(0, -1, 0),
    parent="body",
)
borrow(P, "pioneer-ddj-t1", "DDJ-T1", ["usb_b", "jack_35"], "DT1")
for k in ("usb_b", "jack_35"):
    see(P, k, ("T_REAR", "on this unit"))
REAR = lambda x, z: (photo(x, "T_REAR", tol=0.8), photo(z, "T_REAR", tol=0.8))
for s in P.parts["usb_b"]["profile"]["solids"] + P.parts["jack_35"]["profile"]["solids"]:
    if s.get("at") and abs(s["at"][2] + 2.18) < 0.01:
        s["at"] = [s["at"][0], s["at"][1], 0]
P.put("usb_b", "rear.usb", REAR(237.1, HZ - 24.9), "rear", "USB", face="rear", face_y=-0.2, manual_ref="USB")
P.put(
    "jack_35", "rear.remote", REAR(197.2, HZ - 24.9), "rear", "REMOTE START/STOP", face="rear", face_y=-0.2, manual_ref="remote"
)
HOLD = [
    [-18.5, 0],
    [-18.3, 3.0],
    [-17.2, 7.0],
    [-15.0, 11.5],
    [-12.5, 14.5],
    [-9.5, 16.2],
    [-6.0, 16.6],
    [6.0, 16.6],
    [9.5, 16.2],
    [12.5, 14.5],
    [15.0, 11.5],
    [17.2, 7.0],
    [18.3, 3.0],
    [18.5, 0],
]
P.part(
    "hinge_holder",
    "Hinge holder",
    "hinge",
    dict(
        w=photo(37.0, "B13", "36.3 and 34.7 at the wall; 37 in the drawing and the rear photo", 1),
        d=photo(16.6, "B13", "stands out from the wall", 1),
        h=photo(32.5, "G88", "from just below the top face to the line in the wall", 2),
    ),
    dims=dict(
        slot_w=photo(30.0, "B13", "T-shaped slot", 1), slot_d=photo(6.0, "B13", tol=1), slot_mid_w=photo(16.5, "B13", tol=1)
    ),
    look=dict(type="hinge"),
    material="ABS (est)",
    colour=GR,
    finish="smoother than the wall",
    profile=dict(
        kind="solids",
        c="photo",
        src="B13+G88",
        tol=1,
        solids=[
            dict(xy=[[f2(a), f2(-b)] for a, b in HOLD], h=32.5, round=0.5),
            dict(cut=True, box=[30.0, 5.6, 24], at=[0, -4.2, 10]),
            dict(cut=True, box=[16.5, 8, 24], at=[0, -9.5, 10]),
        ],
    ),
    refs=[("B13", "from above, without hinge"), ("G88", "from behind, with hinge"), ("T4", "width and depth")],
    build=["Rounded block on the rear wall.", "T-shaped pocket, open at the top."],
    unknown=["depth of the pocket"],
)
for n, a in (("l", 86.0), ("r", 364.0)):
    P.place(
        "hinge_holder",
        f"hinge_{n}",
        photo(a, "B13+G88", "86.0 and 363; the other photo gives 84 and 365", 1.2),
        0.0,
        photo(HZ - 34.8, "G88", tol=1.5),
        parent="body",
    )
P.part(
    "cable_bush",
    "Outlet of a fixed cable",
    "other",
    dict(
        w=photo(12.0, "T_REAR", tol=1),
        hgt=photo(13.5, "T_REAR", "rounded top, open below at the line in the wall", 1.5),
        protrude=est(1.5, "low rim", 1),
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#101011",
    finish="black",
    profile=dict(
        kind="solids",
        c="photo",
        src="T_REAR+G88",
        tol=1,
        base="rear wall",
        solids=[
            dict(
                xy=[[-6, 6.7], [-6, -4.2], [-5.2, -6.0], [-3.6, -6.8], [3.6, -6.8], [5.2, -6.0], [6, -4.2], [6, 6.7]],
                h=1.7,
                at=[0, 0, -0.2],
                round=0.3,
            )
        ],
    ),
    refs=[("T_REAR", "outline"), ("G88", "both outlets")],
    build=["Low block with rounded upper corners."],
)


def cable(id, name, dia, side, src):
    P.part(
        id,
        name,
        "cable",
        dict(dia=photo(dia, src, tol=0.8), length=est(1200.0, "usual length; the maker does not give it", 400)),
        look=dict(type="cable"),
        material="PVC",
        colour="#121213",
        finish="black",
        profile=dict(
            kind="path",
            dia=dia,
            path=[
                [0, 0, 0],
                [0, 12, -0.5],
                [side * 4, 22, -8],
                [side * 14, 32, -26],
                [side * 30, 38, -45],
                [side * 60, 42, -51.5],
                [side * 90, 42, -51.5],
            ],
            c="est",
            tol=5,
            base="outlet; only the first 130 mm are drawn",
        ),
        refs=[("G88", "leaves the rear wall"), ("B11T", "whole cable")],
        build=["Cable from the outlet down to the desk."],
    )


cable("mains_cable", "Fixed mains cable", 6.5, -1, "T_REAR")
cable("audio_cable", "Fixed audio cable with two RCA plugs and ground wire", 5.0, 1, "G88")
for id, part, a in (("rear.mains", "mains_cable", 127.0), ("rear.audio", "audio_cable", 330.0)):
    P.place(
        "cable_bush",
        id + "_bush",
        photo(a, "T_REAR+B13", tol=2),
        0.0,
        photo(HZ - 27.5, "T_REAR", tol=1.5),
        axis=(0, -1, 0),
        parent="body",
    )
    P.place(part, id + "_cable", a, -1.5, HZ - 28.5, rot=180, parent=id + "_bush")
P.part(
    "type_label",
    "Type label",
    "label",
    dict(w=photo(60.0, "G88", "3.43 px per mm", 2), hgt=photo(28.5, "G88", tol=2), protrude=est(0.1, "foil", 0.1)),
    look=dict(type="label"),
    material="printed foil",
    colour="#e9e9ea",
    finish="white, black small print",
    profile=dict(kind="solids", c="photo", src="G88", tol=2, base="rear wall", solids=[dict(xy=rect(0, 0, 60, 28.5), h=0.12)]),
    refs=[("G88", "outline")],
    build=["White foil; its print was made unreadable by the site."],
)
P.place(
    "type_label",
    "rear.type_label",
    photo(32.0, "G88", tol=2),
    0.0,
    photo(HZ - 18.5, "G88", tol=2),
    axis=(0, -1, 0),
    parent="body",
)
# ==== 9. DUST COVER (supplied, off in the normal view)
P.part(
    "dust_cover",
    "Dust cover",
    "other",
    dict(
        w=photo(441.0, "G88", "rim on the top plate", 3),
        d=est(343.0, "as far inside the front edge as at the sides", 4),
        h=pub(69.0, "T23", "152 with the cover, less the top face at 83.0"),
    ),
    dims=dict(wall=est(3.0, "usual sheet", 0.7)),
    look=dict(type="other", alpha=0.25),
    material="clear acrylic, light smoke",
    colour="#aeb4b6",
    finish="clear, faint grey",
    profile=dict(
        kind="solids",
        c="photo",
        src="G88+B02",
        tol=3,
        base="its rim, closed",
        solids=[
            dict(inset=[[0, 0], [4.0, 67.5], [5.5, 69.0]], w=441, d=343, r=3, alpha=0.25),
            dict(inset=[[3, -1], [7, 66]], w=441, d=343, r=2, cut=True),
        ],
    ),
    refs=[("B02", "closed"), ("G88", "from behind"), ("B01", "upside down")],
    build=["Hollow box, walls lean in a little."],
)
P.place("dust_cover", "dust_cover", MX, MY, HZ + 0.05, shown=False, note="closed")
P.part(
    "cover_hinge",
    "Hinge of the dust cover",
    "hinge",
    dict(
        w=photo(46.5, "G88", "dark leaf", 1.5),
        d=est(16.0, "leaf and plug", 3),
        h=photo(52.0, "G88+B01", "leaf 28 above the joint, plug below", 5),
    ),
    look=dict(type="hinge"),
    material="ABS",
    colour="#141415",
    finish="black",
    profile=dict(
        kind="solids",
        c="photo",
        src="G88+B01",
        tol=3,
        base="lower end of the plug",
        solids=[
            dict(box=[16.0, 7.0, 23], at=[0, -2.6, 0], r=0.6),
            dict(box=[29.4, 5.0, 23], at=[0, 2.6, 0], r=0.6),
            dict(cyl=[7.0, 24], at=[-12, 0, 24.5], axis=[1, 0, 0]),
            dict(pts=[[-21.5, 27.5], [21.5, 27.5], [23.2, 50.5], [21.5, 52], [-21.5, 52], [-23.2, 50.5]], d=4.0, at=[0, 1.0, 0]),
            dict(box=[20, 7, 24], at=[0, -3.0, 27], r=0.8),
        ],
    ),
    refs=[("B01", "two loose hinges"), ("G88", "in place")],
    build=["Plug, joint, wide leaf that takes the cover."],
)
for n, a in (("l", 86.0), ("r", 364.0)):
    P.place("cover_hinge", f"dust_cover.hinge_{n}", a, -6.8, HZ - 24.5, parent="dust_cover", shown=False)
# ==== 10. WORDS
LG = "#dededf"
say = lambda s, x0, y0, x1, y1, **k: P.print(
    "printed_text", [x0, y0, x1, y1], "T4", text=s, size_mm=k.pop("size", f2(y1 - y0)), color=k.pop("color", LG), **k
)


def line(pts, w=0.35, level=None, color=LG, **k):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_line",
        [f2(min(xs) - w / 2), f2(min(ys) - w / 2), f2(max(xs) + w / 2), f2(max(ys) + w / 2)],
        "T4",
        points=[[f2(a), f2(b)] for a, b in pts],
        line_mm=w,
        color=color,
        **({"level": level} if level is not None else {}),
        **k,
    )


def dot(x, y, d, **k):
    P.print(
        "printed_dots",
        [f2(x - d / 2), f2(y - d / 2), f2(x + d / 2), f2(y + d / 2)],
        "T4",
        points=[[x, y]],
        dot_mm=d,
        color=LG,
        **k,
    )


def turned(s, r, a0, a1, h, c, **k):
    P.print(
        "printed_arc_text",
        [f2(c[0] - r - h), f2(c[1] - r - h), f2(c[0] + r + h), f2(c[1] + r + h)],
        "T4",
        text=s,
        centre=list(c),
        r_mm=r,
        from_deg=a0,
        to_deg=a1,
        size_mm=h,
        color=LG,
        note="letters stand on a circle; degrees from the rear edge, clockwise seen from above",
        **k,
    )


say("POWER", 17.2, 58.3, 26.8, 60.8)
say("TARGET LIGHT", 266.5, 342.0, 287.6, 344.4)
say("TT250USB", 300.2, 329.6, 323.9, 336.2, note="the letters TT are bold")
say("DIRECT DRIVE TURNTABLE", 300.2, 337.9, 323.9, 339.6)
P.brand([383.0, 330.5, 437.2, 340.8], "T4", "maker logo")
P.brand([150.5, 146.9, 206.5, 202.9], "B13", "maker sign round the middle of the slip mat", level=14.57)
P.brand([95.0, 160.0, 149.5, 190.0], "B13", "maker word on the slip mat; it turns with the mat", level=14.57)
LT = dict(level=15.5)
for y, hz in ((288.4, "50Hz"), (296.0, "60Hz")):
    say("33", 25.4, y - 2.7, 28.2, y - 0.8, **LT)
    say("45", 25.4, y + 0.8, 28.2, y + 2.7, **LT)
    say(hz, 35.2, y - 1.0, 40.8, y + 1.0, **LT)
    line([[29.4, y - 1.75], [31.6, y - 1.75], [31.6, y + 1.75], [29.4, y + 1.75]], 0.3, 15.5)
    line([[31.6, y], [34.4, y]], 0.3, 15.5)
say("START/STOP", 21.6, 326.1, 37.6, 328.7, level=1.6, color="#3a3a3c")
say("33", 59.4, 334.3, 62.8, 336.6, level=0.9, color="#3a3a3c")
say("45", 80.2, 334.3, 83.6, 336.6, level=0.9, color="#3a3a3c")
say("SPEED", 67.4, 327.3, 75.6, 329.8, level=-0.1)
L = dict(level=DEEP)
for n in range(21):
    y = 182.8 + 99.9 / 20 * n
    big = n in (0, 10, 20)
    w = 10.9 if big else 8.6
    line([[406.4 - w, y], [406.4, y]], 1.0 if big else 0.5, DEEP)
say("- 10", 396.0, 178.5, 401.6, 181.0, **L)
say("+ 10", 396.0, 284.9, 402.0, 287.4, **L)
say("BEND", 387.0, 272.0, 392.3, 273.9, **L)
say("-", 388.7, 267.8, 390.5, 268.4, size=1.6, **L)
say("+", 388.7, 276.7, 390.5, 278.5, **L)
line(
    [
        [389.6 + 4.6 * math.cos(math.radians(a)), b + 4.6 * math.sin(math.radians(a))]
        for b, s in ((262.8, 180), (283.4, 0))
        for a in range(s, s + 181, 15)
    ]
    + [[385.0, 262.8]],
    0.5,
    DEEP,
)
C0 = (PX, PY)
line([[PX + 66.4 * math.sin(math.radians(a)), PY - 66.4 * math.cos(math.radians(a))] for a in range(-44, 50, 3)], 0.4)
for n in range(7):
    a = 19.6 - 10 * n
    turned(str(n), 61.3, a - 1.4, a + 1.4, 2.9, C0)
    q = lambda r, b: [PX + r * math.sin(math.radians(b)), PY - r * math.cos(math.radians(b))]
    line([q(64.6, a - 4.2), q(61.4, a - 3.9)], 0.8)
turned("HEIGHT ADJUST", 61.2, 23.6, 49.0, 2.6, C0)
say("LOCK", 399.6, 80.3, 410.6, 83.3, level=12.4)
line([[394.0 + 10.2 * math.sin(math.radians(a)), 79.6 - 10.2 * math.cos(math.radians(a))] for a in range(-4, 84, 8)], 0.35, 12.4)
AK = (416.6, 94.5)
turned("ANTI-SKATING", 6.9, -52, 52, 1.9, AK, level=AT)
for k in range(13):
    a = -90 - 15 * k
    line(
        [
            [AK[0] + r * math.sin(math.radians(a)), AK[1] - r * math.cos(math.radians(a))]
            for r in (9.8, 8.2 if k % 4 == 0 else 8.8)
        ],
        0.3,
        AT,
    )
for k in range(4):
    a = 270 - 60 * k
    turned(str(k), 5.4, a - 8, a + 8, 1.8, AK, level=AT)
line(
    [
        [413.3, 16.5],
        [413.3, 20.8],
        [411.8, 20.8],
        [411.8, 25.6],
        [414.9, 25.6],
        [414.9, 24.6],
        [418.0, 24.6],
        [418.0, 23.4],
        [414.9, 23.4],
        [414.9, 20.8],
        [413.9, 20.8],
        [413.9, 16.5],
        [413.3, 16.5],
    ],
    0.3,
    note="small sign of a headshell",
)
RL = lambda s, x0, z0, x1, z1: P.print(
    "printed_text", [x0, z0, x1, z1], "T_REAR", face="rear", text=s, size_mm=f2(z1 - z0), color=LG
)
RL("USB", 234.2, 68.3, 240.0, 70.5)
RL("REMOTE", 191.6, 68.7, 202.8, 70.7)
RL("START/STOP", 189.3, 65.3, 205.1, 67.3)
# ==== 11. PICTURES AND CAMERAS
for k, s_ in (("B11", "B11T"), ("B13", "B13"), ("B01", "B01"), ("DJ", "T_DJ")):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(s_, f"work/cam-{k}.json")
P.gaps = [
    "Front: a straight picture was looked for, none found; the front wall is seen in the angled photos.",
    "Left and right end: straight pictures were looked for, none found; the walls are plain in the angled photos.",
    "Bottom: pictures of the underside were looked for, none found; drawn as a flat plate with four sleeves.",
    "Inside: pictures were looked for, none found.",
    "Heights come from four photos that were solved on the words and keys of the top; they agree within about 1 mm.",
    "The arm is drawn on its rest as in the test photo from above; the manual draws it a few mm longer.",
    "The depth of the sunk seats (45 adapter, POWER, START/STOP, hinge pocket) was estimated.",
    "Parts below the platter and the finer arm parts are those of the Reloop RP-2000 MK2; only their outline was compared here.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
