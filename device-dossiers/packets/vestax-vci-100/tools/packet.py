"""Vestax VCI-100 packet.  Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Plan: the line drawing on page 14 of the maker's manual; its frame is exactly the published 360 x 252 mm and its places fall on a half millimetre grid.
Rear: the drawing on page 11, checked on a photo of a real unit.  Heights: three photos solved together (41 marks found by the computer, 30 by eye).
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "vestax-vci-100"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
f2 = lambda v: round(float(v), 2)
# ==== 1. SOURCES
M = "manual/ve-vci-100-manual-pdf.pdf"
P.source("M14", M, page=14, title="VCI-100 owner's manual p.14: whole top as a line drawing, and the size", tag="drw", tol=0.2)
P.source("M11", M, page=11, title="VCI-100 owner's manual p.11: rear as a line drawing", tag="drw", tol=0.5)
P.source("M10", M, page=10, title="VCI-100 owner's manual p.10: top with names of the controls")
P.source("NAMM", url="https://djworx.com/namm-2007-vestax-vci-100-controller/", title="News of January 2007", kind="page")
ph_ = [
    (
        "TOPR",
        "audiofanzine_vestax-vci-100-67905",
        "Maker's picture from straight above, early print (jogseek, DJ MIDI CONTROLLER)",
    ),
    ("BLK", "audiofanzine_vestax-vci-100-black-14897", "Maker's picture of the black one"),
    (
        "B",
        "digitaldjtips_Vestax-VCI-100-The-Controller-That-Started-It-All-copy",
        "Maker's picture at an angle from the front left",
    ),
    ("REARM", "8thstreet_43709-large2", "Maker's rear picture"),
    ("VJ", "synthtopia_vestax-vj", "Real unit from the front left"),
    ("A", "googleapis_total_Ausschnitt_korr-1024x614", "Real unit from the front, above"),
    ("R1", "googleapis_rechts-1024x681", "Real unit, right part of the panel close"),
    ("R2", "googleapis_back-1024x581", "Real unit, rear at an angle"),
    ("REC", "googleapis_vergleich_Ausschnitt_korr-1024x614", "Jog wheel taken off, beside a 12 inch record"),
    ("C", "marktplaats_0ddc33cf-0997-4190-9e6a-7ae922abc69a", "Real used unit, rear"),
    ("T", "marktplaats_bcf67b6e-739e-4191-9a4e-8f7616faac9b", "Real used unit, top"),
    ("T2", "marktplaats_2edd4aa5-5255-4790-a49a-37fddbe7d93c", "Real used unit with cable and bag"),
    ("BOT", "yimg_i-img1200x900-17981819582966fwenrb35", "Real used unit, underside"),
    ("Y1", "yimg_i-img1200x900-17981819581322nbzzv435", "Real used unit, lit, from above"),
    ("Y2", "yimg_i-img1200x900-17981819582703qcufju35", "Real used unit from the rear, above"),
    ("Y3", "yimg_i-img900x1200-17981819581587qc3kab35", "Real used unit, left half"),
    ("Y4", "yimg_i-img900x1200-17981819581797go5qkz35", "Real used unit, tempo fader"),
    ("Y5", "yimg_i-img900x1200-17981819582055bxsuwh35", "Real used unit, right half"),
    ("Y6", "yimg_i-img900x1200-17981819582317jd7wwt35", "Real used unit, channel fader cap"),
    ("Y7", "yimg_i-img1200x900-1635991517sqzvyj932325", "Another used unit, top"),
    ("Y8", "yimg_i-img640x480-16359915177qbxj0932325", "Another used unit, front left part"),
]
for n, t in (
    ("01", "lit in the dark"),
    ("03", "whole, front left"),
    ("05", "front right corner: how cover and base meet"),
    ("07", "jog wheel from the side, lit"),
    ("09", "under the jog wheel: brass hub and lamps"),
    ("11", "lit in the dark, from above"),
    ("13", "rear sockets"),
    ("15", "crossfader cap"),
    ("17", "panel, left"),
    ("19", "tempo fader cap"),
    ("21", "mixer part"),
):
    ph_.append(("W" + n, f"djworx_vestax-vci-100-{n}", "Real unit, " + t))
ph_ += [("W6", "djworx_vci_6_small", "Real unit, knobs close")]
for k, f, t in ph_:
    P.source(k, f"photo/{f}.jpg", title=t, tag="photo", tol=1)
dt = lambda v, how="read on the drawing", tol=0.2: drw(f2(v), "M14", how, tol)
dr = lambda v, how="read on the rear drawing", tol=0.5: drw(f2(v), "M11", how, tol)
ph = lambda v, src="A+B+C", how="three photos solved together", tol=0.7: photo(f2(v), src, how, tol)
es = est
SIL, INK, BLK = "#c9cacc", "#1b1b1d", "#0e0e10"
# ==== 2. WHAT IT IS
FOOT, H, CV = 1.0, 37.0, 36.0  # feet, top of the two panels, top of the cover
CX, CY = 180.0, 126.0
W, D = pub(360, "M14"), pub(252, "M14")
P.identity = dict(
    brand="Vestax",
    model="VCI-100",
    maker="Vestax Corporation",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2007, "NAMM", "shown in January 2007"),
    status="discontinued",
    naming='Show as "in the style of a compact two-deck metal controller"; never as the maker\'s product.',
    colours=["silver", "black"],
)
P.body(
    W,
    D,
    ph(H, "A+B+C", "feet 1, case 35.0 as published, panels 1", 1),
    ph(FOOT, "C", "no foot shows under the case on the rear photo, so they are thin", 0.7),
    corner_r=dt(0.6, "corner seen from above", 0.5),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(35, "M14", "the case alone: the rear drawing gives 35.0 without feet, panels and knobs"),
        weight_kg=pub(2.6, "M14"),
    ),
    feet=dict(count=4, dia_mm=ph(15.5, "BOT"), centres_mm=[[32.5, 30], [327.5, 30], [32.5, 225], [327.5, 225]]),
    engine=dict(body_color=SIL, face_color=SIL, top_color=SIL, legend_color=INK, top_roughness=0.42, top_metalness=0.7),
)
P.materials = [
    dict(
        part="cover and panels", material="aluminium sheet", finish="fine silver paint with a slight sparkle", color=SIL, src="R1"
    ),
    dict(part="base", material="sheet steel", finish="black paint, looks grey in strong light", color="#1f2022", src="C"),
    dict(
        part="jog wheel",
        material="clear acrylic ring, aluminium disc, brass hub",
        finish="polished edge, blue light through it",
        color="#cfe0ea",
        src="W07",
    ),
    dict(part="keys", material="milky plastic", finish="satin, lit from below", color="#d9dddb", src="R1"),
]
P.specs = dict(
    jog="two touch-sensitive wheels, 115 mm",
    faders="two channel faders, two tempo faders, one crossfader",
    power="USB or 9 V DC 500 mA",
    connection="USB MIDI",
    weight_kg=2.6,
)
P.io = [
    dict(panel="rear", what="USB-B", count=1),
    dict(panel="rear", what="DC 9V", count=1),
    dict(panel="rear", what="power switch ADAPTOR / OFF / USB", count=1),
    dict(panel="rear", what="TOUCH SENSOR LEVEL trimmers", count=2),
    dict(panel="rear", what="C.F.CURVE knob", count=1),
    dict(panel="rear", what="GND screw", count=1),
]
P.check("depth of the drawn frame when its width is 360", 251.9, 252, "M14", 0.2)
P.check("height of cover and base on the rear drawing at that scale", 35.0, 35, "M14", 0.5)
P.check("distance between the two rear screws: photo against drawing", 184.8, 183.9, "M11", 1)
P.check("width of the CAUTION frame: photo against drawing", 50.2, 49.4, "M11", 2.5)
P.check("circle of the three jog screws, across: two photos against each other", 27.2, 26.6, "B", 3)
# ==== 3. CASE
Y0, Y1 = 4.5, 247.5  # base, set back under the cover
arc = lambda cx, cz, r, a0, a1, n=8: [
    [f2(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n))), f2(cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]
    for i in range(n + 1)
]
T_ = 27.0  # cover: 27 high
cov = (
    [[-180, 0], [-180, T_ - 10]]
    + arc(-170, T_ - 10, 10, 180, 90)[1:]
    + arc(170, T_ - 10, 10, 90, 0)
    + [[180, 0], [178, 0]]
    + arc(170, T_ - 10, 8, 0, 90)
    + arc(-170, T_ - 10, 8, 90, 180)
    + [[-178, 0]]
)
P.part(
    "cover",
    "Top cover, one bent sheet",
    "chassis",
    dict(w=W, d=D, h=dr(27.0, "side height on the rear drawing", 0.7)),
    dims=dict(sheet=dr(2.0, "sheet on the rear drawing", 0.3), edge_r=dr(10.0, "bend")),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids", solids=[dict(side=cov, w=252.0, turn=90)], base="lower edge of the sides", c="drw", src="M11", tol=0.5
    ),
    material="aluminium sheet, painted",
    colour=SIL,
    finish="fine satin silver with a slight sparkle",
    refs=[("M11", "bend and sides"), ("W05", "front corner"), ("A", "open front edge"), ("B", "whole")],
    build=["One 2 mm sheet bent down at both sides, radius 10; front and rear edge stay open and stand 4.5 mm over the base."],
)
bas = arc(-170, 8, 8, 180, 270) + arc(170, 8, 8, 270, 360) + arc(170, 24.9, 8, 0, 90) + arc(-170, 24.9, 8, 90, 180)
P.part(
    "base",
    "Base box",
    "chassis",
    dict(w=dr(356.0), d=ph(Y1 - Y0, "A+C", "front wall on A, rear wall on C", 2), h=dr(33.0)),
    dims=dict(edge_r=dr(8.0)),
    look=dict(type="chassis"),
    profile=dict(kind="solids", solids=[dict(side=bas, w=f2(Y1 - Y0), turn=90)], base="underside", c="drw", src="M11", tol=0.5),
    material="sheet steel, painted",
    colour="#1f2022",
    finish="satin black",
    refs=[("M11", "outline"), ("C", "rear"), ("BOT", "underside"), ("B", "front")],
    build=["Plain box with rounded long edges; its front and rear wall sit 4.5 mm behind the edge of the cover."],
)


def outline(pts, cx, cy):
    o = []
    for x, y in pts:
        q = [f2(x - cx), f2(y - cy)]
        if not o or math.dist(q, o[-1]) > 0.5:
            o.append(q)
    return o[:-1] if math.dist(o[0], o[-1]) < 0.5 else o


RP = outline(json.load(open(f"{P.raw}/work/plate-rear.json")), 180, 60)
FP = outline(next(f for f in json.load(open(f"{P.raw}/work/top.json"))["features"] if f["id"] == "F2")["pts"], 180, 228)
for id, n, pts, d, c in (
    ("panel_rear", "Rear panel with mixer and deck keys", RP, 108.0, 60),
    ("panel_front", "Front panel with start keys and crossfader", FP, 40.0, 228),
):
    P.part(
        id,
        n,
        "plate",
        dict(w=dt(340.1), d=dt(d), h=dr(1.0, "step over the cover", 0.3)),
        dims=dict(jog_arc_r=dt(60.0, "arc round the jog wheels")),
        look=dict(type="panel"),
        profile=dict(kind="solids", solids=[dict(xy=pts, h=1.0)], base="cover", c="drw", src="M14", tol=0.3),
        material="aluminium sheet, painted",
        colour=SIL,
        finish="same fine silver as the cover",
        refs=[("M14", "outline"), ("TOPR", "edge seen as a thin line"), ("W19", "corner")],
        build=["Flat 1 mm sheet on the cover; the edge follows the jog wheels with an arc of 60 mm radius."],
    )
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=ph(15.5, "BOT", "against the underside"), h=ph(1.0, "C", "no foot shows under the case on the rear photo", 0.7)),
    look=dict(type="foot"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [7.5, 0], [7.75, 0.25], [7.75, 1.05], [0, 1.05]])],
        base="desk",
        c="photo",
        src="BOT",
        tol=1,
    ),
    material="rubber (est)",
    colour="#121213",
    finish="matt",
    refs=[("BOT", "four of them")],
    build=["Round pad."],
)
cross = lambda z, w=3.2, t=0.7: [dict(box=b, at=[0, 0, z], cut=True) for b in ([w, t, 2], [t, w, 2])]
P.part(
    "screw_black",
    "Black panel screw",
    "screw",
    dict(dia=dt(6.0, "circle"), h=ph(0.5, "W19", "nearly level", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [3.0, 0], [2.9, 0.2], [2.0, 0.5], [0, 0.55]])] + cross(0.2),
        base="panel",
        c="drw",
        src="M14",
        tol=0.2,
    ),
    material="steel",
    colour="#141416",
    finish="black",
    refs=[("M14", "ten of them"), ("W19", "close")],
    build=["Flat countersunk cross head."],
)
P.part(
    "screw_silver",
    "Silver fader screw",
    "screw",
    dict(dia=dt(6.0, "circle"), h=ph(0.4, "Y6", "nearly level", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [3.0, 0], [2.9, 0.15], [2.0, 0.4], [0, 0.45]])] + cross(0.1),
        base="cover",
        c="drw",
        src="M14",
        tol=0.2,
    ),
    material="steel, zinc plated",
    colour="#b9bcbf",
    finish="bright",
    refs=[("M14", "circles"), ("Y6", "close"), ("TOPR", "four of them")],
    build=["Flat countersunk cross head."],
)
P.part(
    "screw_side",
    "Side screw",
    "screw",
    dict(dia=ph(6.0, "B", "same as on the panel", 0.8), h=es(0.5, "nearly level", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [3.0, 0], [2.9, 0.2], [2.0, 0.5], [0, 0.55]])] + cross(0.2),
        base="side",
        c="photo",
        src="B",
        tol=0.8,
    ),
    material="steel",
    colour="#141416",
    finish="black",
    refs=[("B", "two on the left end")],
    build=["Flat countersunk cross head."],
)


# ==== 4. PIECES
def key(id, name, w, d, refs):
    P.part(
        id,
        name,
        "button",
        dict(w=dt(w), d=dt(d), h=ph(0.9, "C+A", "keys seen along the panel", 0.5)),
        look=dict(type="button", style="flat", color="#d9dddb", hole_w=w, hole_d=d),
        profile=dict(
            kind="solids",
            solids=[
                dict(box=[w, d, 0.06], colour="#08080a"),
                dict(inset=[[0.2, 0], [0.2, 0.7], [0.4, 0.9]], w=w, d=d, r=0.4, glow=0.12),
            ],
            base="panel",
            c="drw",
            src="M14",
            tol=0.3,
        ),
        material="milky plastic, lamp below",
        colour="#dde1df",
        finish="satin, lets light through",
        light=dict(colour="#ff9a2e"),
        refs=refs,
        build=["Flat milky key in a tight opening. Lit orange, green or yellow from below."],
    )


key("key", "Key", 15.0, 8.0, [("M14", "29 of them"), ("R1", "close"), ("W11", "lit")])
key("key_tall", "LOAD key", 8.0, 15.0, [("M14", "two of them"), ("W17", "close")])
P.part(
    "tact",
    "Small black key",
    "button",
    dict(dia=dt(5.0, "circle"), h=ph(1.5, "W17", "low dome", 0.5)),
    look=dict(type="button", style="round", color=BLK, hole_dia=5.0),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.4, 0], [2.4, 0.9], [1.8, 1.4], [0, 1.5]])],
        base="panel",
        c="drw",
        src="M14",
        tol=0.3,
    ),
    material="plastic",
    colour=BLK,
    finish="satin",
    refs=[("M14", "six"), ("W17", "close"), ("R1", "effect select")],
    build=["Low round button."],
)
P.part(
    "lamp",
    "Red lamp",
    "led",
    dict(dia=dt(3.2, "circle"), h=ph(0.5, "R1", "low dome", 0.3)),
    look=dict(type="led", color="#8e1216"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [1.6, 0], [1.6, 0.06], [0, 0.06]], colour="#150506"),
            dict(rz=[[0, 0], [1.3, 0], [1.1, 0.35], [0, 0.5]], glow=0.25),
        ],
        base="panel",
        c="drw",
        src="M14",
        tol=0.2,
    ),
    material="red lens",
    colour="#a3151a",
    finish="clear",
    light=dict(colour="#ff2020"),
    refs=[("M14", "circles"), ("R1", "close")],
    build=["Small dome in a dark hole."],
)
ribs = [
    dict(
        box=[0.75, 0.7, 7.2],
        at=[f2(4.45 * math.cos(math.radians(a))), f2(4.45 * math.sin(math.radians(a))), 7.9],
        turn=a,
        colour="#c4c6c9",
    )
    for a in range(0, 360, 36)
]
P.part(
    "knob",
    "Knob",
    "knob",
    dict(
        dia=dt(13.4, "circle"),
        h=ph(16.8, "A+B+C", "tops on three photos; drawn 18.3", 0.8),
        top_dia=ph(9.0, "C", "against the rear print", 0.5),
    ),
    dims=dict(hole_dia=dt(14.0, "hole")),
    look=dict(type="knob", style="ribbed", hole_dia=14.0, cap_color="#c4c6c9", body_color="#8a8a84", pointer_color="#26272a"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [7.0, 0], [7.0, 0.06], [0, 0.06]], colour="#050506"),
            dict(rz=[[0, 0], [6.7, 0], [6.7, 3.9], [6.1, 4.5], [0, 4.5]], colour="#8a8a84"),
            dict(
                rz=[[0, 4.3], [6.0, 4.3], [5.8, 5.2], [5.0, 6.8], [4.6, 7.9], [4.35, 15.3], [3.9, 16.3], [2.6, 16.8], [0, 16.8]],
                colour="#c4c6c9",
            ),
        ]
        + ribs
        + [
            dict(box=[1.1, 1.0, 8.0], at=[0, -4.7, 7.9], colour="#c4c6c9"),
            dict(box=[0.35, 2.4, 0.12], at=[0, -2.3, 16.72], colour="#26272a"),
        ],
        base="panel",
        c="drw",
        src="M14",
        tol=0.4,
    ),
    material="plastic: grey rubber-like foot, silver ribbed upper part",
    colour="#c4c6c9",
    finish="satin silver",
    refs=[("M14", "circles"), ("W6", "close"), ("C", "side"), ("R1", "ribs and mark")],
    build=[
        "Grey ring 4.5 mm high, then a flare to the slim ribbed silver grip with ten ribs; the rib with the mark stands out a little."
    ],
)
P.part(
    "pot",
    "Small black knob",
    "knob",
    dict(dia=dt(6.0, "circle"), h=ph(4.0, "A+B+C", "top on three photos", 0.4), top_dia=ph(5.1, "R1", "step", 0.4)),
    look=dict(type="knob", style="smooth", cap_color=BLK, body_color=BLK, pointer_color="#3a3a3d", hole_dia=6.2),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.9, 0], [2.9, 1.8], [2.6, 2.1], [2.55, 3.7], [2.2, 4.0], [0, 4.0]]),
            dict(box=[0.5, 2.2, 0.1], at=[0, -1.2, 3.95], colour="#343437"),
        ],
        base="panel",
        c="drw",
        src="M14",
        tol=0.3,
    ),
    material="plastic",
    colour=BLK,
    finish="satin black",
    refs=[("M14", "five"), ("R1", "close")],
    build=["Short stepped round knob."],
)


def cap(id, name, w, refs):
    s = (
        [
            dict(
                inset=[[0.3, 1.2], [0, 1.6], [0, 3.0], [0.5, 4.3], [0.95, 6.2], [1.15, 9.0], [1.35, 14.1], [1.7, 14.6]],
                w=w,
                d=9.8,
                r=0.5,
            ),
            dict(box=[w + 2, 0.8, 2], at=[0, 0, 14.0], cut=True),
        ]
        + [dict(box=[1.2, 0.8, 14], at=[q * (w / 2 - 1.15), 0, 4.5], cut=True) for q in (-1, 1)]
        + [dict(box=[3.0, 1.0, 2.0], at=[0, 0, 0], colour="#0c0c0d")]
    )
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=dt(w, "outline"),
                d=dt(9.8, "outline"),
                h=ph(14.6, "C+A", "top on the rear photo; drawn 14.8", 0.7),
                color="#c6c8ca",
                finish="satin silver",
                line=True,
                line_color="#77797c",
            )
        ),
        look=dict(type="channel_fader", style="block", cap_color="#c6c8ca"),
        profile=dict(kind="solids", solids=s, base="panel", c="drw", src="M14", tol=0.4),
        material="plastic, silver paint",
        colour="#c6c8ca",
        finish="satin silver",
        refs=refs,
        build=["Wedge with a flared foot and a groove across the top and down both ends."],
    )


cap("cap_tempo", "Tempo fader cap", 16.0, [("M14", "outline"), ("W19", "close"), ("C", "height")])
cap("cap_mix", "Channel fader and crossfader cap", 19.6, [("M14", "outline"), ("W15", "from the end"), ("Y6", "worn one, close")])
for id, n, l, t, hz in (
    ("slot_tempo", "Slot of a tempo fader", 51.7, 2.9, 0),
    ("slot_channel", "Slot of a channel fader", 66.7, 2.9, 0),
    ("slot_cross", "Slot of the crossfader", 55.6, 3.1, 1),
):
    w, d = (l, t) if hz else (t, l)
    P.part(
        id,
        n,
        "fader_slot",
        dict(w=dt(w, "outline"), d=dt(d, "outline"), h=es(0.06, "dark opening", 0.05)),
        look=dict(type="fader_slot"),
        profile=dict(kind="solids", solids=[dict(box=[w, d, 0.06])], base="surface", c="drw", src="M14", tol=0.2),
        material="opening",
        colour="#050506",
        finish="dark",
        refs=[("M14", "outline"), ("TOPR", "look")],
        build=["Cut it open, or lay a black strip."],
    )
# jog wheel
P.part(
    "jog_ring",
    "Clear ring of the jog wheel",
    "ring",
    dict(dia=dt(115.0, "circle"), h=ph(5.0, "A+B", "edge on two photos; drawn 5.0", 0.4)),
    look=dict(type="ring", style="clear"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[18, 0], [57.1, 0], [57.5, 0.4], [57.5, 4.6], [57.1, 5.0], [18, 5.0], [18, 0]], alpha=0.45)],
        base="lower face",
        c="drw",
        src="M14",
        tol=0.3,
    ),
    material="clear acrylic",
    colour="#cfe2ee",
    finish="polished, clear; blue lamps shine through from below",
    light=dict(colour="#2a62ff"),
    refs=[("M14", "circle"), ("W07", "from the side"), ("REC", "off the unit"), ("B", "edge")],
    build=["Clear disc 5 mm thick under the metal plate; show it lit blue."],
)
bolts = [(f2(13.5 * math.cos(math.radians(a))), f2(13.5 * math.sin(math.radians(a)))) for a in (180, 300, 60)]
P.part(
    "jog",
    "Jog wheel plate",
    "jog",
    dict(dia=dt(95.0, "circle"), h=dr(0.9, "plate on the ring", 0.3)),
    look=dict(type="jog", style="flat metal plate", top_color="#c9cacc", ring_color="#cfe2ee"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [47.5, 0], [47.5, 0.7], [47.3, 0.9], [0, 0.9]])],
        base="ring",
        c="drw",
        src="M14",
        tol=0.3,
    ),
    material="aluminium, painted",
    colour=SIL,
    finish="fine satin silver",
    refs=[("M14", "circle"), ("B", "edge"), ("REC", "off the unit")],
    build=["Flat metal disc, touch sensitive."],
)
P.part(
    "jog_screw",
    "Screw of the jog plate",
    "screw",
    dict(dia=dt(6.0, "circle"), h=ph(0.4, "TOPR", "nearly level", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [3.0, 0], [2.9, 0.15], [2.0, 0.4], [0, 0.45]])] + cross(0.1),
        base="plate",
        c="drw",
        src="M14",
        tol=0.2,
    ),
    material="steel, zinc plated",
    colour="#a9acaf",
    finish="bright",
    refs=[("TOPR", "three"), ("B", "places")],
    build=["Flat cross head."],
)
P.part(
    "hub",
    "Brass hub under the jog wheel",
    "other",
    dict(dia=ph(36.0, "W09", "against its three screw holes", 2), h=ph(4.5, "A+B", "from the cover to the ring", 0.6)),
    look=dict(type="other", style="cylinder"),
    profile=dict(kind="solids", solids=[dict(cyl=[36.0, 4.5])], base="cover", c="photo", src="W09", tol=2),
    material="brass",
    colour="#b8923c",
    finish="turned",
    refs=[("W09", "wheel taken off")],
    build=[
        "Turned brass disc; on the real unit it stands in a square opening of the cover with lamps at both sides, hidden under the wheel."
    ],
)
# rear
P.part(
    "trimmer",
    "Touch level trimmer",
    "knob",
    dict(dia=dr(6.0, "circle"), protrude=ph(0.8, "C", "seen over the wall", 0.6)),
    look=dict(type="knob", style="trimmer", cap_color="#e2dcc4", body_color="#e2dcc4", pointer_color="#3a3526"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.0, 0], [3.0, 0.06], [0, 0.06]], colour="#050506"),
            dict(rz=[[0, 0], [2.6, 0], [2.6, 0.6], [2.3, 0.8], [0, 0.8]]),
            dict(box=[3.4, 0.7, 0.4], at=[0, 0, 0.6], cut=True),
        ],
        base="wall",
        c="drw",
        src="M11",
        tol=0.5,
    ),
    material="plastic",
    colour="#e2dcc4",
    finish="cream",
    refs=[("C", "two"), ("Y2", "cross slot")],
    build=["Cream trimmer with a slot, for a screwdriver."],
)
P.part(
    "curve_knob",
    "C.F.CURVE knob",
    "knob",
    dict(dia=dr(6.0, "circle"), protrude=ph(7.0, "C+Y2", "seen over the wall", 2)),
    look=dict(type="knob", style="shaft", cap_color="#1b1b1d", body_color="#1b1b1d", pointer_color="#77797c"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.3, 0], [3.3, 0.06], [0, 0.06]], colour="#020203"),
            dict(rz=[[0, 0], [2.9, 0], [2.9, 6.6], [2.5, 7.0], [0, 7.0]]),
            dict(box=[0.6, 2.2, 0.1], at=[0, 1.3, 6.95], colour="#77797c"),
        ],
        base="wall",
        c="drw",
        src="M11",
        tol=0.6,
    ),
    material="plastic",
    colour="#1b1b1d",
    finish="satin black",
    refs=[("C", "rear"), ("BOT", "size"), ("W13", "close")],
    build=["Plain thin round knob."],
)
P.part(
    "dc_jack",
    "DC 9V socket",
    "socket",
    dict(w=dr(9.6), hgt=dr(11.6), protrude=es(0.5, "nearly level", 0.4)),
    dims=dict(hole_dia=ph(5.6, "C", "against its frame", 0.6), pin_dia=ph(2.0, "C", "against its frame", 0.3)),
    look=dict(type="jack", style="dc"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9.6, 11.6, 0.5]),
            dict(rz=[[0, 0.2], [2.8, 0.2], [2.8, 1], [0, 1]], at=[0, 0.8, 0], cut=True),
            dict(cyl=[2.0, 0.5], at=[0, 0.8, 0], colour="#b9a36a"),
        ],
        base="wall",
        c="drw",
        src="M11",
        tol=0.5,
    ),
    material="plastic",
    colour="#1d1d20",
    finish="satin black",
    refs=[("C", "rear"), ("W13", "close")],
    build=["Black block with a round hole and a pin."],
)
P.part(
    "power_switch",
    "Power switch",
    "switch",
    dict(w=dr(6.6), hgt=dr(2.8), protrude=es(1.6, "small lever", 0.6)),
    look=dict(type="switch", style="slide", positions=3),
    profile=dict(
        kind="solids",
        solids=[dict(box=[6.6, 2.8, 0.06], colour="#020203"), dict(box=[2.2, 2.3, 1.6], at=[0, 0, 0])],
        base="wall",
        c="drw",
        src="M11",
        tol=0.5,
    ),
    material="plastic",
    colour="#17171a",
    finish="black",
    refs=[("C", "rear"), ("W13", "close"), ("M11", "outline")],
    build=["Three-way slide switch."],
)
P.part(
    "usb_b",
    "USB socket",
    "socket",
    dict(w=ph(12.4, "C", "against the screws", 0.6), hgt=dr(11.6), protrude=es(0.4, "nearly level", 0.3)),
    look=dict(type="usb", style="usb-b"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[12.4, 11.6, 0.4], colour="#c3c5c8", metal=True),
            dict(xy=[[-4.2, -4.0], [4.2, -4.0], [4.2, 2.0], [2.6, 4.0], [-2.6, 4.0], [-4.2, 2.0]], h=0.5, colour="#060607"),
            dict(box=[5.6, 3.0, 0.6], colour="#1b1b1e"),
        ],
        base="wall",
        c="drw",
        src="M11",
        tol=0.5,
    ),
    material="nickel plated steel",
    colour="#c3c5c8",
    finish="bright",
    refs=[("C", "rear"), ("W13", "close")],
    build=["Square metal frame with a dark opening and a tongue."],
)
P.part(
    "rear_screw",
    "Rear screw",
    "screw",
    dict(dia=dr(6.0, "circle"), h=ph(2.0, "C", "round head", 0.5)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.8, 0], [2.7, 0.8], [1.9, 1.7], [0, 2.0]])] + cross(1.3),
        base="wall",
        c="drw",
        src="M11",
        tol=0.5,
    ),
    material="steel, nickel plated",
    colour="#c9bfae",
    finish="bright",
    refs=[("C", "two"), ("Y2", "close")],
    build=["Round cross head; the one beside GND takes the ground wire."],
)
# ==== 5. PLACES
pl, put = P.place, P.put
pl("cover", "body", CX, CY, 9.0)
pl("base", "base", CX, f2((Y0 + Y1) / 2), FOOT, parent="body")
pl("panel_rear", "panel.rear", CX, 60, CV, parent="body")
pl("panel_front", "panel.front", CX, 228, CV, parent="body")
for i, (x, y) in enumerate(((32.5, 30), (327.5, 30), (32.5, 225), (327.5, 225))):
    pl(
        "foot",
        f"foot_{i + 1}",
        ph(x, "BOT", "underside straightened by its four corners", 2.5),
        ph(y, "BOT", "underside straightened by its four corners", 2.5),
        0,
        parent="base",
    )
for i, (x, y) in enumerate(
    (
        (14, 9.9),
        (346.1, 10),
        (180, 58),
        (14, 101.4),
        (346.1, 101.4),
        (14, 220.6),
        (346.2, 220.6),
        (180, 242.7),
        (14.3, 242.9),
        (346.1, 242.9),
    )
):
    pl("screw_black", f"panel_screw_{i + 1}", dt(x), dt(y), H, face="top", parent="panel.rear" if y < 120 else "panel.front")
for i, (x, y) in enumerate(((157.5, 120.9), (202.5, 120.9), (157.5, 200.9), (202.5, 200.9))):
    pl("screw_silver", f"fader_screw_{i + 1}", dt(x), dt(y), CV, face="top", parent="body")
for i, (x, y, a) in enumerate(((0, 31.5, -1), (0, 222, -1), (360, 31.5, 1), (360, 222, 1))):
    pl(
        "screw_side",
        f"side_screw_{i + 1}",
        x,
        ph(y, "B", "left end on the solved photo; the right end taken as its mirror image", 1),
        ph(14.6, "B", "left end on the solved photo", 1),
        axis=(a, 0, 0),
        parent="body",
    )
c = lambda part, i, x, y, g, n, **k: put(part, i, (dt(x), dt(y)), g, n, **k)
LB = {"play/stop": None, "cue/play": "cue/", "cue/pause": "cue/"}
# keys
for i, y in enumerate((29, 46, 62.95)):
    c("key", f"deck_a.loop_{i + 1}", 41.5, y, "deck_a", f"Loop function {i + 1}", label="loop function" if i == 2 else None)
for i, y in enumerate((28, 40, 51.95, 63.9)):
    c("tact", f"deck_a.loop_small_{i + 1}", 59.5, y, "deck_a", f"Small key {i + 1}")
    c("lamp", f"deck_a.loop_lamp_{i + 1}", 67.5, y, "deck_a", f"Lamp of small key {i + 1}")
for i, y, n in (("up", 29, "up"), ("preview", 46, "preview"), ("down", 62.95, "down")):
    c("key", "browser." + i, 101, y, "browser", "Song select: " + n, label=n)
c("key_tall", "browser.load_a", 80, 46, "browser", "Load to A", label="load a")
c("key_tall", "browser.load_b", 122, 46, "browser", "Load to B", label="load b")
for s, xs in (("a", (46, 71, 96, 120)), ("b", (314, 289, 264, 240))):
    for i, x, y, n in zip(
        ("loop4", "key", "vinyl", "sync"), xs, (86.95, 86.95, 86.95, 95.95), ("loop*4", "key", "vinyl mode", "sync")
    ):
        c("key", f"deck_{s}.{i}", x, y, "deck_" + s, f"{n} {s.upper()}", label=LB.get(n, n))
    c("lamp", f"deck_{s}.sensor", 111 if s == "a" else 249, 108.9, "deck_" + s, f"Touch sensor {s.upper()}")
    for i, n, x in zip(
        ("play", "cue_play", "cue_pause", "set_cue"), ("play/stop", "cue/play", "cue/pause", "set cue"), (30.5, 55.5, 80.5, 105.5)
    ):
        c("key", f"deck_{s}.{i}", x + (0 if s == "a" else 224), 234.95, "deck_" + s, f"{n} {s.upper()}", label=LB.get(n, n))
c("lamp", "browser.data_lamp", 115, 18, "browser", "Data is sent")
c("lamp", "browser.power_lamp", 125, 18, "browser", "Power is on")
# mixer part
for s, kx, tx in (("1", 143.5, 167.5), ("2", 216.5, 192.5)):
    for i, y, n in (
        ("eq_hi", 21, "EQ hi"),
        ("mid_hi", 46, "mid hi (mid)"),
        ("mid_low", 70.95, "mid low (low cut)"),
        ("low", 95.9, "low (low)"),
    ):
        c("knob", f"mixer.{i}_{s}", kx, y, "mixer", f"{n} {s}", label=n)
    c("knob", f"mixer.trim_{s}", tx, 21, "mixer", f"trim {s}", label="trim")
    c("pot", f"mixer.balance_{s}", tx, 46, "mixer", f"Balance {s}", label="bal.")
    c("key", f"mixer.effect_{s}", tx, 70.95, "mixer", f"Effect {s}", label="effect")
    c("key", f"mixer.cue_{s}", tx, 95.95, "mixer", f"Cue {s}", label="cue")
# effects
c("key", "effects.select", 243.5, 24, "effects", "Effect parameter select", label="select")
c("key", "effects.effect", 291.5, 24, "effects", "Effect, master part", label="effect")
for i, y, n in (("a", 18, "A"), ("master", 24, "mas."), ("b", 30, "B")):
    c("lamp", f"effects.lamp_{i}", 258.5, y, "effects", f"Parameters of {n}")
for i, y in (("up", 18), ("down", 30)):
    c("tact", f"effects.{i}", 268.5, y, "effects", f"Effect select {i}")
    c("lamp", f"effects.lamp_{i}", 275.5, y, "effects", f"Effect select {i} lamp")
for i, x in enumerate((243.5, 268.5, 293.5, 318.5)):
    c("knob", f"effects.knob_{i + 1}", x, 46, "effects", f"Effect parameter {i + 1}")
    c("key", f"effects.key_{i + 1}", x, 65.95, "effects", f"Effect key {i + 1}")
for i, x, n in (
    ("master_level", 312.5, "master level"),
    ("monitor_level", 327, "monitor level"),
    ("monitor_select", 341.5, "monitor select"),
):
    c("pot", "mixer." + i, x, 24, "mixer", n, label=n)
# faders
for s, x in (("a", 18.5), ("b", 341.5)):
    pl("slot_tempo", f"deck_{s}.tempo_slot", dt(x), dt(68.7), H, parent="panel.rear")
    c(
        "cap_tempo",
        f"deck_{s}.tempo",
        x,
        68.7,
        "deck_" + s,
        f"Tempo {s.upper()}",
        label="tempo",
        slot=dict(x=x, y0=42.85, y1=94.55, w=2.9),
        scale=dict(x0=11.3, x1=27.7, y0=45.9, y1=91.0, ticks=11, major_every=5),
    )
for s, x in (("1", 157.5), ("2", 202.5)):
    pl("slot_channel", f"mixer.fader_slot_{s}", dt(x), dt(161.1), CV, parent="body")
    c(
        "cap_mix",
        f"mixer.fader_{s}",
        x,
        161.1,
        "mixer",
        f"Channel fader {s}",
        h_seat=CV - H,
        slot=dict(x=x, y0=127.75, y1=194.45, w=2.9),
    )
pl("slot_cross", "mixer.crossfader_slot", 180, dt(228.9), H, parent="panel.front")
c(
    "cap_mix",
    "mixer.crossfader",
    180,
    228.9,
    "mixer",
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=228.9, x0=152.2, x1=207.8, w=3.1),
)
# jog wheels
ZR = 40.5
for s, x in (("a", 65.0), ("b", 295.0)):
    pl("hub", f"deck_{s}.jog_hub", x, 161, CV, parent="body")
    pl("jog_ring", f"deck_{s}.jog_ring", x, 161, ph(ZR, "A+B", "lower edge on two photos", 0.6), parent=f"deck_{s}.jog_hub")
    c("jog", f"deck_{s}.jog", x, 161.0, "deck_" + s, f"Jog wheel {s.upper()}", h_seat=f2(ZR + 5 - H))
    for i, (a, b) in enumerate(bolts):
        pl(
            "jog_screw",
            f"deck_{s}.jog_screw_{i + 1}",
            ph(x + a, "A+B", "circle of 13.5 mm radius; the drawing has it too small", 0.5),
            ph(161 + b, "A+B", "same", 0.5),
            f2(ZR + 5.9),
            face="top",
            parent=f"deck_{s}.jog",
        )


# rear
def re_(part, i, x, z, n, **k):
    put(part, "rear." + i, (dr(x), dr(z - 2)), "rear", n, face="rear", face_y=Y0, **k)


re_("rear_screw", "gnd", 216.8, 13.7, "Ground screw", label="GND")
re_("rear_screw", "screw", 32.9, 13.7, "Screw")
re_("trimmer", "touch_1", 136.8, 13.9, "Touch level 1", label="TOUCH SENSOR LEVEL")
re_("trimmer", "touch_2", 123.9, 13.9, "Touch level 2")
re_("curve_knob", "cf_curve", 104.9, 15.7, "Crossfader curve", label="C.F.CURVE")
re_("dc_jack", "dc", 74.9, 14.9, "9 V power", label="DC 9V ADAPTOR")
re_("power_switch", "power", 61.9, 11.3, "Power: adaptor, off, USB")
re_("usb_b", "usb", 47.3, 14.9, "USB", label="USB")
# ==== 6. PRINT
LV = 0.06
tx = lambda t, *r, col=INK, **k: P.text(t, list(r), src=k.pop("src", "M14"), color=col, **k)
bar = lambda x0, y0, x1, y1, w=0.3, col=INK, **k: P.print(
    "printed_line",
    [f2(min(x0, x1)), f2(min(y0, y1)), f2(max(x0, x1)), f2(max(y0, y1))],
    "M14",
    points=[[f2(x0), f2(y0)], [f2(x1), f2(y1)]],
    line_mm=w,
    color=col,
    **k,
)
P.brand([23.2, 10.4, 59.6, 18.2], "A", "maker logo and name, red")
tx("USB MIDI CONTROLLER", 65.8, 10.5, 104.0, 12.4, note="slanted; early units say DJ MIDI CONTROLLER")
tx("VCI-100", 66.1, 13.6, 90.8, 18.1, note="slanted outline letters")
for t, *r in (
    ("data", 110.4, 9.7, 117.4, 12.1),
    ("power", 120.3, 9.9, 130.3, 12.3),
    ("send", 110.3, 12.9, 118.3, 15.0),
    ("EQ hi", 135, 9.8, 142.9, 12.1),
    ("trim", 157.1, 9.9, 163.5, 12),
    ("trim", 196.4, 9.9, 202.8, 12),
    ("EQ hi", 217.2, 9.8, 225, 12.1),
    ("effect", 241.4, 9.3, 252.8, 11.4),
    ("parameter", 238.3, 12.3, 256.1, 14.7),
    ("effect", 266.4, 8.8, 277.9, 10.9),
    ("select", 267, 11.8, 277.4, 13.9),
    ("effect", 285.2, 15.3, 297.8, 17.6),
    ("master", 306.5, 13, 318.5, 15.2),
    ("monitor", 321, 13, 333, 15.2),
    ("monitor", 336, 13, 348, 15.2),
    ("level", 309, 16.4, 316, 18.6),
    ("level", 323.5, 16.4, 330.5, 18.6),
    ("select", 336.3, 16.4, 346.9, 18.6),
    ("A", 253.3, 17, 255.7, 19.4),
    ("mas.", 252.2, 23, 256.8, 25),
    ("B", 253.5, 29, 255.7, 31.4),
    ("select", 237.7, 30.5, 249.2, 32.8),
    ("up", 96.5, 21.1, 100.3, 23.2),
    ("load a", 74.2, 33.7, 84.3, 36.1),
    ("load b", 115.7, 33.7, 126, 36.1),
    ("tempo", 12.8, 36.8, 24.2, 39.5),
    ("tempo", 335.7, 36.8, 347.4, 39.6),
    ("preview", 94.7, 38.2, 107.4, 40.3),
    ("bal.", 158.3, 37.7, 163.7, 39.8),
    ("bal.", 196.3, 37.7, 201.8, 39.8),
    ("mid hi (mid)", 135, 34.6, 152.6, 37),
    ("mid hi (mid)", 207.2, 34.6, 224.8, 37),
    ("down", 94.6, 55, 103.4, 57.2),
    ("mid low (low cut)", 134.9, 59.7, 159.3, 62.1),
    ("mid low (low cut)", 200.8, 59.7, 225.1, 62.1),
    ("effect", 161.2, 62.3, 173.8, 64.6),
    ("effect", 186.2, 62.3, 198.8, 64.6),
    ("loop function", 40.6, 71.6, 64.8, 74.3),
    ("song select", 91.2, 71.6, 113.2, 74.3),
    ("effect parameter", 266, 72.3, 299.7, 75),
    ("loop*4", 40.2, 78.5, 52, 81.2),
    ("key", 67.6, 78.5, 74.7, 81.2),
    ("vinyl mode", 87.9, 78.7, 103.7, 81.0),
    ("vinyl mode", 256.3, 78.7, 272.1, 81.0),
    ("key", 285.5, 78.5, 292.6, 81.2),
    ("loop*4", 308.1, 78.5, 320, 81.2),
    ("(cut)", 134.5, 81.1, 140.8, 83.1),
    ("(cut)", 207.3, 81.1, 213.7, 83.1),
    ("low (low)", 135, 84.4, 148.5, 86.9),
    ("low (low)", 211.2, 84.3, 224.8, 86.8),
    ("sync", 115.2, 87.8, 124.9, 90),
    ("sync", 235.2, 87.8, 244.8, 90),
    ("cue", 164.3, 87.8, 170.7, 89.7),
    ("cue", 189.3, 87.8, 195.7, 89.7),
    ("sensor", 114.9, 107.9, 129.1, 109.8),
    ("sensor", 232, 107.9, 246.1, 109.8),
    ("pgm-1", 151.4, 108.2, 163, 111),
    ("pgm-2", 196.4, 108.1, 208.7, 111),
):
    tx(t, *r)
for dx in (0, 224):
    tx("/", 30.2 + dx, 226.3, 31.4 + dx, 229.1)
    tx("cue/", 49.8 + dx, 226.2, 57.4 + dx, 229.1)
    tx("cue/", 75 + dx, 226.3, 82.6 + dx, 229.1)
    tx("set cue", 98.5 + dx, 226.3, 112.6 + dx, 228.7)
ic = lambda n, o: P.print(
    "printed_icon",
    [
        f2(min(p[0] for q in o for p in q)),
        f2(min(p[1] for q in o for p in q)),
        f2(max(p[0] for q in o for p in q)),
        f2(max(p[1] for q in o for p in q)),
    ],
    "M14",
    icon=n,
    outlines=[[[f2(a), f2(b)] for a, b in q] for q in o],
    color=INK,
)
tri = lambda x, y, dx, dy, s=1.15: ic(
    "triangle",
    [[[x + dx * s, y + dy * s], [x - dx * s + dy * s, y - dy * s + dx * s], [x - dx * s - dy * s, y - dy * s - dx * s]]],
)
tri(103.95, 21.7, 0, -1)
tri(105.9, 56.1, 0, 1)
tri(86.3, 34.9, -1, 0)
tri(128.3, 34.9, 1, 0)
tri(275.6, 21.35, 0, -1, 0.95)
tri(275.6, 26.35, 0, 1, 0.95)
sq = lambda x0, y0, x1, y1: [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
for dx in (0, 224):
    tri(27.5 + dx, 227.7, 1, 0)
    ic("stop", [sq(32.3 + dx, 226.5, 34.7 + dx, 228.9)])
    tri(60 + dx, 227.7, 1, 0)
    ic("pause", [sq(83.6 + dx, 226.5, 84.4 + dx, 228.9), sq(85.2 + dx, 226.5, 86 + dx, 228.9)])
for q in (
    (72.13, 24.96, 72.13, 67.12),
    (231.13, 76.38, 327.72, 76.38),
    (32.45, 75.68, 129.09, 75.68),
    (132.61, 9.07, 132.61, 110.95),
    (180.01, 9.07, 180.01, 55),
    (180.01, 61, 180.01, 110.95),
    (227.41, 9.07, 227.41, 110.95),
):
    bar(*q)
P.print(
    "printed_path",
    [280.9, 9.2, 347, 30.8],
    "M14",
    points=[[280.9, 9.2], [280.9, 28.8], [281.1, 29.8], [281.6, 30.4], [282.6, 30.8], [347, 30.8]],
    line_mm=0.3,
    color=INK,
)
for i in range(11):
    y = 45.9 + 4.51 * i
    for a, b in ((11.3, 16.5), (20.8, 27.7), (332.6, 339.5), (343.8, 349.1)):
        bar(a, y, b, y)
for x in (157.3, 179.8, 202.3):
    bar(x, 216.9, x, 226.1)
    bar(x, 231.8, x, 241)
ring = lambda x, y, r=0.85: P.print(
    "printed_path",
    [f2(x - 1), f2(y - 1), f2(x + 1), f2(y + 1)],
    "M14",
    points=[[f2(x + r * math.cos(math.radians(a))), f2(y + r * math.sin(math.radians(a)))] for a in range(0, 361, 30)],
    line_mm=0.22,
    color=INK,
)
for x, ys in (
    (143.5, (21, 46, 70.95, 95.9)),
    (216.5, (21, 46, 70.95, 95.9)),
    (167.5, (21,)),
    (192.5, (21,)),
    (243.5, (46,)),
    (268.5, (46,)),
    (293.5, (46,)),
    (318.5, (46,)),
):
    for y in ys:
        ring(x - 4.8, y + 8.7)
        P.print(
            "printed_dots",
            [f2(x + 4), f2(y + 7.7), f2(x + 6), f2(y + 9.7)],
            "M14",
            points=[[f2(x + 5.0), f2(y + 8.7)]],
            dot_mm=2.0,
            color=INK,
        )
for dx in (0, 73):
    P.print(
        "printed_path",
        [135 + dx, 76.1, 138.7 + dx, 79.7],
        "M14",
        points=[[135.1 + dx, 76.2], [136.1 + dx, 77.7], [137.3 + dx, 78.9], [138.6 + dx, 79.6]],
        line_mm=0.6,
        color="#c8281e",
        note="red arc from full left to the cut position",
    )
JL = f2(ZR + 5.9 - H + 0.03)
for x in (65, 295):
    tx(
        "USB MIDI",
        x + 13.3,
        157.4,
        x + 31.5,
        160.7,
        level=JL,
        src="M10",
        note="fat slanted letters on the jog plate; turns with it",
    )
    tx("CONTROLLER", x + 13.3, 161.9, x + 44.8, 165.3, level=JL, src="M10", note="fat slanted letters on the jog plate")
WHT = "#eef0ee"
rt = lambda t, x0, z0, x1, z1, col=WHT, **k: P.text(t, [x0, f2(z0 - 2), x1, f2(z1 - 2)], src="C", face="rear", color=col, **k)
rl = lambda *q, w=0.35: rl_([(a, b - 2) for a, b in q], w)
rl_ = lambda q, w: P.print(
    "printed_path",
    [f2(min(p[0] for p in q)), f2(min(p[1] for p in q)), f2(max(p[0] for p in q)), f2(max(p[1] for p in q))],
    "C",
    face="rear",
    points=[[f2(a), f2(b)] for a, b in q],
    line_mm=w,
    color=WHT,
)
box = lambda x0, z0, x1, z1, w=0.5: rl((x0, z0), (x1, z0), (x1, z1), (x0, z1), (x0, z0), w=w)
ri = lambda n, o, col=WHT: ri_(n, [[(a, b - 2) for a, b in q] for q in o], col)
ri_ = lambda n, o, col: P.print(
    "printed_icon",
    [
        f2(min(p[0] for q in o for p in q)),
        f2(min(p[1] for q in o for p in q)),
        f2(max(p[0] for q in o for p in q)),
        f2(max(p[1] for q in o for p in q)),
    ],
    "C",
    face="rear",
    icon=n,
    outlines=[[[f2(a), f2(b)] for a, b in q] for q in o],
    color=col,
)
box(300.5, 20.1, 349.9, 29.1)
box(300.5, 10.6, 349.9, 18.6)
box(245.5, 12.7, 295.3, 29.1)
rl((313.8, 20.1), (313.8, 29.1))
rl((336.8, 20.1), (336.8, 29.1))
ri("white field", [sq(313.9, 24.9, 336.7, 29.0)])
ri("white field", [sq(245.6, 12.8, 295.2, 20.2)])
rt("CAUTION", 315.5, 25.7, 335, 28.2, "#101012")
rt("RISK OF ELECTRIC", 317.5, 22.7, 333.5, 24.1)
rt("SHOCK, DO NOT OPEN", 314.6, 20.8, 336, 22.2)
rt("WARNING ; SHOCK HAZARD - DO NOT OPEN.", 302.3, 15.3, 348.2, 17.2)
rt("AVIS ; RISQUE DE CHOC ELECTRIQUE - NE PAS OUVRIR.", 302.3, 12.3, 348.2, 14.1)
for x in (343.5, 307.1):
    ri("warning triangle", [[[x - 4, 20.9], [x + 4, 20.9], [x, 28.3]]])
rt("Vestax Corporation", 262, 25.2, 293.5, 28.2, note="maker name on the type plate; leave blank")
rt("Design in Japan. Made in China", 254.5, 21.3, 293.6, 23.6)
rt("SERIAL NO.", 280, 18.2, 293.3, 19.8, "#101012")
P.brand([188.9, 19.5, 236.2, 29.9], "C", "maker logo and name, white", face="rear")
rt("VCI-100", 148.5, 21.5, 182.1, 27.6, note="fat slanted letters")
rt("USB MIDI CONTROLLER", 147.1, 17.9, 181.6, 20.2, note="slanted")
rt("GND", 196.7, 11.8, 204.9, 14.5)
rl((213.6, 14.3), (209.0, 14.3), (209.0, 12.3))
rl((212.0, 12.3), (206.2, 12.3))
rl((211.0, 11.2), (207.2, 11.2))
rl((210.0, 10.2), (208.2, 10.2))
rt("TOUCH SENSOR LEVEL", 115.7, 21.2, 144, 23.1)
rt("C.F.CURVE", 98.4, 23.7, 111.9, 25.7)
for x in (136.8, 123.9):
    rl((x, 17.6), (x, 19.4))
    rl((x + 2.0, 10.4), (x + 2.6, 9.3))
    rl((x - 2.0, 10.4), (x - 2.6, 9.3))
    rt("MIN", x + 2.2, 7.4, x + 6.1, 9.2)
    rt("MAX", x - 6.9, 7.4, x - 2.3, 9.2)
rl((104.9, 20.0), (104.9, 21.8))
rl((107.0, 11.9), (107.6, 11.0))
rl((102.8, 11.9), (102.2, 11.0))
rl((114.6, 11.4), (108.6, 11.4))
rl((114.4, 9.2), (108.8, 11.4))
rl((114.4, 11.4), (108.8, 9.2))
rl((102.0, 9.2), (101.0, 11.4), (96.8, 11.4), (95.8, 9.2))
rt("DC 9V", 71.1, 26.2, 78.9, 28.4)
rt("ADAPTOR", 69.6, 23.4, 81.7, 25.3)
rt("USB", 56.4, 26.2, 61.5, 28.4)
rt("POWER", 51.8, 23.4, 61.5, 25.3)
rt("OFF", 59.4, 19.8, 64.5, 21.9)
rt("USB", 44.6, 23.4, 49.9, 25.5)
rl((69.2, 24.3), (67.3, 24.3), (67.3, 14.1), (65.6, 14.1))
rl((61.9, 19.0), (61.9, 14.1))
rl((56.5, 22.2), (56.5, 14.1), (58.3, 14.1))
P.print(
    "printed_dots",
    [57.8, 11.6, 66.1, 12.6],
    "C",
    face="rear",
    points=[[65.3, 12.1], [61.9, 12.1], [58.6, 12.1]],
    dot_mm=0.9,
    color=WHT,
)
rt("+", 78.8, 6.0, 80.4, 7.5)
rt("-", 69.6, 6.0, 71, 7.5)
rl((78.3, 6.7), (75.4, 6.7))
rl((73.1, 6.7), (71.6, 6.7))
rl(*[(74.9 + 1.5 * math.cos(math.radians(a)), 6.7 + 1.5 * math.sin(math.radians(a))) for a in range(0, 361, 30)], w=0.5)
rt("CE", 18.8, 17.9, 28.2, 24.7)
rl((15.2, 26.3), (8.8, 18.8))
rl((8.8, 26.3), (15.2, 18.8))
rl((14.2, 25.0), (13.5, 19.3), (10.5, 19.3), (9.8, 25.0), (14.2, 25.0))
ri("bar under the bin", [sq(8.5, 15.6, 15.6, 17.1)])
# ==== 7. CAMERAS, GAPS
for k in "ABC":
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(k, f"work/cam-{k}.json")
P.gaps = [
    "Front, straight: pictures were looked for, none found. On slanted photos the front wall is plain; on the photo of the underside one small screw or notch shows at the upper edge of the front wall, about 269 mm from the left, half hidden under the cover. It is left out.",
    "Right end: pictures were looked for, none found that shows it straight; its two screws are taken as the mirror image of the left end.",
    "Inside: only the brass hub and the lamps under one jog wheel are seen on a photo. The square opening in the cover under each wheel is hidden and left out.",
    "The manual's height of 35 mm is the case without feet, panels and controls: its own rear drawing gives 35.0. With feet and knobs the unit is about 54 mm high.",
    "The feet are thin: none shows under the case on the rear photo; their exact height (about 1 mm) is not known.",
    "The drawing puts the three screws of each jog plate on too small a circle; the photos agree on a radius of 13.5 mm.",
    "Early units print DJ MIDI CONTROLLER and jogseek, late ones USB MIDI CONTROLLER and vinyl mode, some gain for trim. The packet shows the middle version, as in the manual and on photo A.",
    "The bottom carries a small hole near the rear edge and a round sticker on one used unit; both are left out.",
]
P.brief = dict(
    summary="Compact two-deck controller all in silver metal: one bent cover over a black box, two thin panels, two 115 mm jog wheels with a clear ring that glows blue, slim ribbed silver knobs and flat milky keys.",
    start_from="vestax-vci-300 for the general layout; case, panels and wheels are new.",
    new_shapes=[
        "Cover bent from one sheet, open at front and rear, over a box set back 4.5 mm.",
        "Panels whose edges curve round the jog wheels.",
        "Jog wheel: clear 5 mm disc with a smaller metal plate on top.",
        "Slim ribbed knob on a wide grey foot.",
    ],
)
P.play = [
    "Touch the metal plate of a wheel to scratch; the sensor lamp lights.",
    "loop function, song select and load keys at the upper left.",
    "Each channel has EQ in four bands, trim, balance, effect and cue.",
    "Four effect knobs and keys at the right; select changes between A, master and B.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
