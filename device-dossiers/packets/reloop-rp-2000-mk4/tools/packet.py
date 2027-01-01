"""Reloop RP-2000 MK4 packet. Run:  python packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("reloop-rp-2000-mk4", raw=os.environ.get("RAW", "/home/user/raw/reloop-rp-2000-mk4"), kit=KIT)
M, M2 = "manual/Reloop-248609_Reloop_IM.pdf", "manual/239855_Reloop_IM.pdf"
SISTER = "https://downloads.support.alphatheta.com/manuals/turntables/PLX-500/PLX-500_DRH1378E_manual.pdf"
LIFT = 3.4  # the drawings show the feet screwed in; every studio photo shows them 3.4 mm further out. The numbers below are read with the feet as drawn, UP() adds this
NOTE = "3.4 added for the feet of the studio photos"
UP = lambda v: (
    Num(float(v) + LIFT, v.c, v.src, v.tol, f"{v.how}; {NOTE}" if v.how else NOTE) if isinstance(v, Num) else round(v + LIFT, 2)
)
place0, put0, body0 = P.place, P.put, P.body
P.place = lambda part, id, x, y, z=0.0, **k: place0(
    part, id, x, y, z if part in ("foot", "foot_neck", "foot_pad", "audio_cable") else UP(z), **k
)
P.put = lambda part, id, at, *a, **k: put0(
    part, id, (at[0], UP(at[1])) if k.get("face") else at, *a, **dict(k, **({"z_base": UP(k["z_base"])} if "z_base" in k else {}))
)
P.body = lambda W, D, H, foot, *a, **k: body0(W, D, UP(H), UP(foot), *a, **k)
P.source(
    "M3",
    M,
    page=3,
    title="Manual of the RP-2000 MK4, p.3: line drawings from above, behind and of the cover holders (pixels, 2.2 per mm)",
    tag="drw",
    tol=1.0,
)
P.source("M5", M, page=5, title="Manual of the RP-2000 MK4, p.5: specifications")
P.source(
    "T2",
    M2,
    page=3,
    title="Manual of the RP-2000 MK2, p.3: true-to-scale vector drawing from above; same housing, laid over the MK4 pictures",
    tag="drw",
    tol=0.4,
)
P.source(
    "R2",
    M2,
    page=3,
    title="Manual of the RP-2000 MK2, p.3: true-to-scale vector drawing from behind; same housing, laid over the MK4 rear picture",
    tag="drw",
    tol=0.4,
)
P.source(
    "S8",
    url=SISTER,
    page=8,
    title="Manual of the Pioneer DJ PLX-500, p.8: true-to-scale top view. Same factory family; pieces taken over only where they lie on the MK4 pictures",
    kind="manual",
    tag="drw",
    tol=0.8,
)
P.source(
    "S9",
    url=SISTER,
    page=9,
    title="Manual of the Pioneer DJ PLX-500, p.9: true-to-scale rear view (same factory family)",
    kind="manual",
    tag="drw",
    tol=0.8,
)
P.source(
    "S11",
    url=SISTER,
    page=11,
    title="Manual of the Pioneer DJ PLX-500, p.11: true-to-scale side view (same factory family)",
    kind="manual",
    tag="drw",
    tol=0.8,
)
for k, f, t in (
    ("TP", "reloop_248609_Reloop_TP.jpg", "Maker photo from above, black"),
    ("PP", "reloop_248609_Reloop_PP.jpg", "Maker photo, front right corner, black"),
    ("FR", "reloop_248609_Reloop_FR.jpg", "Maker photo from the front, black"),
    ("BA", "reloop_248609_Reloop_BA.jpg", "Maker photo from behind, black"),
    ("AB1", "reloop_248609_Reloop_AB1.jpg", "Maker photo, three-quarter view with a record"),
    ("AB3", "reloop_248609_Reloop_AB3.jpg", "Maker photo from the right end"),
    ("STP", "reloop_248610_Reloop_TP.jpg", "Maker photo from above, silver"),
    ("SPP", "reloop_248610_Reloop_PP.jpg", "Maker photo, front right corner, silver"),
    ("SFR", "reloop_248610_Reloop_FR.jpg", "Maker photo from the front, silver"),
    ("SBA", "reloop_248610_Reloop_BA.jpg", "Maker photo from behind, silver"),
    ("AB9", "reloop_248609_Reloop_AB9.jpg", "Maker photo: headshell, cartridge and lock nut close up"),
    ("AB8", "reloop_248609_Reloop_AB8.jpg", "Maker photo with the dust cover (accessory)"),
    ("B3", "bonedo_03_Reloop_RP-2000_MK4_Lieferumfang.jpg", "Review photo: contents of the box, platter off"),
    ("B4", "bonedo_04_Reloop_RP-2000_MK4_Top.jpg", "Review photo from above"),
    ("B5", "bonedo_05_Reloop_RP-2000_MK4_Front.jpg", "Review photo from the front"),
    ("B6", "bonedo_06_Reloop_RP-2000_MK4_Seite.jpg", "Review photo from the left end"),
    ("B7", "bonedo_07_Reloop_RP-2000_MK4_Back.jpg", "Review photo from behind"),
    ("B8", "bonedo_08_Reloop_RP-2000_MK4_Tasten.jpg", "Review photo: power knob, start button, speed keys"),
    ("B10", "bonedo_10_Reloop_RP-2000_MK4_Pitch.jpg", "Review photo: headshell and pitch slider"),
    ("B11", "bonedo_11_Reloop_RP-2000_MK4_Tonarmbasis.jpg", "Review photo: tonearm base"),
    ("B13", "bonedo_13_Reloop_RP-2000_MK4_Top-Front.jpg", "Review photo from the front, above"),
    ("B14", "bonedo_14_Reloop_RP-2000_MK4_ohne_Slipmat.jpg", "Review photo: platter without mat"),
    ("B15", "bonedo_15_Reloop_RP-2000_MK4_Plattenteller.jpg", "Review photo: platter from below"),
    ("B16", "bonedo_16_Reloop_RP-2000_MK4_Fuss.jpg", "Review photo: foot, mains inlet and vents from below"),
):
    P.source(k, f, title=t)
P.source("PAGE", url="https://www.reloop.com/reloop-rp-2000-mk4", title="Maker product page", kind="page")
P.source(
    "SOLVE",
    url="https://www.reloop.com/reloop-rp-2000-mk4",
    title="Maker photos TP, PP and FR solved together on the strobe dots, the arm base circle and marks on the top plate (BA, from behind, was solved again on its own)",
    kind="page",
    tag="photo",
    tol=0.6,
)
T, R = P.drawing("work/top.json", "T2"), P.drawing("work/rear.json", "R2")
t2 = lambda v, how="MK2 drawing, laid over the MK4 pictures", tol=0.4: drw(v, "T2", how, tol)
r2 = lambda v, how="MK2 drawing, laid over the MK4 rear picture", tol=0.4: drw(v, "R2", how, tol)
ph = lambda v, how="meeting of the solved maker photos", tol=0.6: photo(v, "SOLVE", how, tol)
SAME = "piece of the PLX-500 (same factory family), laid over the MK4 pictures"
s8 = lambda v, how=None, tol=0.6: drw(v, "S8", SAME + (": " + how if how else ""), max(tol, 0.6))
s9 = lambda v, how=None, tol=0.6: drw(v, "S9", SAME + (": " + how if how else ""), max(tol, 0.6))
s11 = lambda v, how=None, tol=0.6: drw(v, "S11", SAME + (": " + how if how else ""), max(tol, 0.6))
two = lambda v, how="", tol=0.6: photo(v, "SOLVE", SAME + (": " + how if how else ""), max(tol, 0.8))

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(450, "M5"), pub(352, "M5")
H = r2(81.93, "top face; the MK4 pictures were solved with it", 0.5)
CX, CY = t2(179.0, "platter circles"), t2(175.0, "platter circles")
PX, PY, AX = (
    t2(378.0, "arm base circle"),
    t2(95.0, "arm base circle"),
    ph(117.7, "middle of the arm tube: weight scale 117.9, side screw 118.1; the pixel drawing of the manual gives 116.7", 0.9),
)
FEET = [
    (r2(42.6, "the solved review photos give 41.7"), photo(50.0, "B6", "solved front and left-end photo: 50.1", 1.2)),
    (r2(407.4), photo(50.0, "B6", "solved front and left-end photo: 50.1", 1.2)),
    (r2(42.6, "the solved review photos give 41.7"), photo(302.0, "B6", "solved front and left-end photo: 302.0", 1.2)),
    (r2(407.4), photo(302.0, "B6", "solved front and left-end photo: 302.0", 1.2)),
]
P.identity = dict(
    brand="Reloop",
    model="RP-2000 MK4",
    maker="Reloop / Global Distribution",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2026, "M5", "manual of 2026, tests of September 2026"),
    status="on sale",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["black 248609", "silver 248610"],
)
P.body(
    W,
    D,
    H,
    r2(25.4, "under the flat belly, where the round blocks for the feet begin"),
    corner_r=t2(2.5, "corner of the top plate"),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(144, "M5", "highest place of the arm; it is reached with the arm base turned up by 4.4 mm"),
        weight_kg=pub(6.8, "M5"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=UP(r2(24.95)),
        overall_height_mm=UP(ph(136.2, "screw on the arm bracket with the arm base turned down", 0.9)),
    ),
    feet=dict(
        count=4,
        dia_mm=67.9,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        diameter_mm=67.9,
        shape="flat black ring, hollow below, with a grey pad in the middle, on a thinner neck",
    ),
    engine=dict(
        body_color="#1a1a1b",
        face_color="#1d1d1e",
        top_color="#202021",
        legend_color="#a9a9aa",
        legend_dim_color="#8e8e8e",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(part="top plate and band", material="ABS (est)", finish="fine satin paint", color="#202021", src="PP"),
    dict(part="tub", material="moulded resin (est)", finish="grained, satin", color="#1a1a1b", src="B16"),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright turned edges, black strobe band with raised bright dots",
        color="#b9b9bb",
        src="PP",
    ),
]
P.specs = dict(
    drive="direct drive, 8-pole 2-phase brushless DC",
    speeds="33 1/3, 45 rpm",
    tempo_range_pct="+-8",
    starting_torque="more than 1.0 kgf cm",
    start_time_s="less than 1",
    platter_mm=332,
    tonearm="static balance, S-shaped",
    overhang_mm=16,
    tracking_force_g="0-4",
    cartridge_weight_g="3.5-8.5",
    anti_skating="0-7",
    cable="fixed audio cable with RCA plugs and ground wire",
    mains="115/230 V, switch under the platter",
    power_w=13,
    weight_kg=6.8,
)
P.io = [
    dict(panel="below", what="AC inlet, 2 pins", count=1),
    dict(panel="below", what="fixed audio cable, 2 RCA plugs and ground wire", count=1),
    dict(panel="inside", what="voltage selector 115/230 V under the platter", count=1),
]
P.check("width of the outline in the photo from above (platter dots give the scale)", 449.7, 450, "TP", 0.3)
P.check("depth of the outline in the photo from above", 353.3, 352, "TP", 0.5)
P.check("platter diameter: bright lip in three solved photos", 332.5, 332, "M5", 0.4)
P.check("strobe rows: dots of the first row for 33 1/3 rpm at 50 Hz", 180, 2 * 50 * 60 / 33.3333, "M5", 0.1)
P.check("distance of the two cartridge screws against the half inch of the standard", 12.83, 12.7, "M5", 1.5)
P.check(
    "ANTI-SKATING dial, top, feet as drawn: solved photos against the piece of the sister unit in its place",
    107.7,
    107.58,
    "S9",
    0.5,
)
P.check("overall height with the arm base turned up by 6 mm", 145.6, 144, "M5", 1.5)
P.check(
    "spindle top, feet as drawn: solved photos against the platter of the sister unit, set 6.2 lower", 108.0, 108.03, "S9", 0.5
)

# ---- case ----------------------------------------------------------------------------------------------------------------
MX, MY = 225.0, 176.0
TUB = [
    [13.88, 0.0],
    [11.89, 0.17],
    [9.96, 0.69],
    [8.15, 1.54],
    [6.51, 2.68],
    [5.1, 4.09],
    [3.96, 5.73],
    [3.11, 7.54],
    [2.59, 9.47],
    [2.42, 11.46],
    [0.78, 41.93],
]
CHAN = [round(c - 225 + s * 17.7, 2) for c in (85.26, 364.74) for s in (-1, 1)]
VENTS = [round(-107.5 + 5.5 * k, 2) for k in range(12)]
P.part(
    "case",
    "Case",
    "chassis",
    dict(w=W, d=D, h=r2(51.97, "from 24.95 to 76.92")),
    dims=dict(
        tub_top_w=r2(448.17),
        tub_bottom_flat_w=photo(
            422.2, "B5", "outline in the solved front photo, within 0.2 mm; the rear drawing gives 435.8", 1.5
        ),
        tub_bottom_r=photo(11.5, "B5", "outline in the solved front and left-end photos; the rear drawing gives 13.96", 1.0),
        tub_lean=photo(1.6, "B5", "sides move in from 0.8 to 2.4 mm", 0.5),
        tub_top_z=UP(r2(66.88)),
        band_w=r2(450.0),
        band_h=r2(10.04, "from 66.88 to 76.92"),
        tub_corner_r=photo(
            1.2, "B5", "outline of the tub in the solved front and left-end photos, with the insets of the drawing", 1.5
        ),
        vent_pitch=photo(5.5, "B16", "against the hinge holder of 52.5", 0.6),
        vent_len=photo(11.0, "B16", "against the depth of the foot block", 2.5),
        vent_w=photo(2.6, "B16", "against the hinge holder", 0.6),
        belly_hole_dia=photo(7.6, "B16", "against the hinge holder", 0.8),
        wall=est(3.0, "usual wall of a moulded tub", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=TUB, w=450, d=352, r=1.2),
            dict(inset=[[0.15, 41.93], [0, 42.1], [0, 51.6], [0.35, 51.97]], w=450, d=352, r=2.5),
            dict(box=[440, 342, 60], r=2, at=[0, 0, 9.0], cut=True),
            dict(box=[418, 320, 20], r=2, at=[0, 0, 3.0], cut=True),
            dict(box=[46.0, 3, 21.0], at=[-87.35, -176.2, 20.95], cut=True, r=0.5),
            dict(box=[45.4, 1.2, 21.0], at=[-87.35, -174.2, 20.95], r=0.5, colour="#111112"),
        ]
        + [
            q
            for x in CHAN
            for q in (dict(box=[11.03, 6.0, 13.6], at=[x, -173.0, 0], cut=True), dict(box=[12.6, 1.4, 11.2], at=[x, -169.4, 2.3]))
        ]
        + [dict(xy=[[0.7, -5.5], [3.3, -5.5], [-0.7, 5.5], [-3.3, 5.5]], h=9, at=[x, -161.0, -4], cut=True) for x in VENTS]
        + [dict(cyl=[7.6, 8], at=[-139.0, -164.3, -4], cut=True)],
        c="drw",
        src="R2+B16",
        tol=0.6,
    ),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#1a1a1b",
    finish="tub grained and satin black on both versions; the smooth band above it is black or silver like the top",
    detail=[
        "A tub that leans in by about 1.6 mm on each side toward the bottom and rolls over into the flat belly with a radius of about 11.5 mm.",
        "Above it a smooth band 10 mm high that stands out a little; a fine dark line separates tub, band and top plate.",
        "The upright corners of the tub are nearly sharp (radius 1 to 3 in two solved review photos); the lower corners are rounded like a ball where both curves meet.",
        "Two flat channels per hinge holder are cut into the rounded lower rear edge.",
        "In the flat belly behind the tray: a row of slanted vent slots, about 2.6 x 11 mm, 5.5 mm apart, and a round hole 7.6 mm wide between hinge holder and foot. Places read against holder and foot in one photo, good to about 4 mm; the far end of the row is not seen.",
        "The rear wall has a shallow blank field, darker and smoother than the grain round it, with round lower corners (from x 114.7 to 160.6).",
    ],
    refs=[
        ("R2", "outline from behind"),
        ("SBA", "black tub, silver band and top"),
        ("AB3", "right end"),
        ("B6", "left end"),
        ("FR", "front"),
        ("B5", "outline from the front"),
        ("B16", "rounded lower edge, channels, vents, round hole"),
    ],
    build=["Tub from the inset profile, hollow.", "Band on top of it.", "Shallow blank field in the rear wall."],
    unknown=["inside of the tub", "how far the row of vents runs on"],
)
P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(w=r2(449.3), d=est(351.3, "as the width: 0.35 inside the band on each side", 0.4), h=r2(5.01, "from 76.92 to 81.93")),
    dims=dict(corner_r=t2(2.5), edge_r=r2(1.4), well_dia=t2(335.4), sheet=est(2.5, "usual wall of a moulded plate", 0.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0.35, 0], [0.35, 3.6], [0.75, 4.55], [1.75, 5.01]], w=450, d=352, r=2.5),
            dict(cyl=[335.4, 20], at=[-46.0, 1.0, -5], cut=True),
        ],
        c="drw",
        src="R2+T2",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#202021",
    finish="fine satin paint, printing light grey; silver on the other version",
    refs=[
        ("T2", "outline and every opening"),
        ("TP", "printing"),
        ("STP", "silver version"),
        ("B3", "round well with the platter off"),
    ],
    build=[
        "Flat plate with a rounded upper edge.",
        "Round well for the platter.",
        "Cut one opening for every control from assembly.json.",
    ],
    unknown=["true thickness"],
)
WELLSCREWS = [[158.0 * math.sin(math.radians(a)), 158.0 * math.cos(math.radians(a))] for a in (0, 45, 110, 180, 225, 290)]
P.part(
    "platter_well",
    "Well under the platter",
    "plate",
    dict(dia=t2(335.4), h=est(12.0, "the depth is only seen at an angle", 4)),
    dims=dict(
        shelf_dia=photo(313.0, "B3", "fine line inside the well", 8),
        hub_field_dia=photo(120.0, "B3", "raised round field with four screws", 10),
        screw_count_outer=photo(6, "B3", "counted", 1),
        screw_count_inner=photo(4, "B3", "counted", 0),
        voltage_window_w=photo(14.0, "B3", "red and black window", 3),
    ),
    profile=dict(
        kind="solids",
        base="12.0 below the top face",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [169.0, 0],
                    [169.0, 6.9],
                    [167.7, 6.9],
                    [167.7, 2.0],
                    [157, 2.0],
                    [156.5, 2.4],
                    [62, 2.4],
                    [58, 4.0],
                    [0, 4.0],
                ]
            )
        ]
        + [
            dict(
                cyl=[8.0, 1.2],
                at=[round(158 * math.sin(math.radians(a)), 2) * 0.93, round(-158 * math.cos(math.radians(a)), 2) * 0.93, 2.3],
                bevel=0.3,
                colour="#2a2a2b",
            )
            for a in (5, 50, 115, 185, 230, 300)
        ]
        + [
            dict(
                cyl=[7.0, 1.4],
                at=[round(50 * math.sin(math.radians(a)), 2), round(-50 * math.cos(math.radians(a)), 2), 3.9],
                bevel=0.3,
                colour="#0c0c0c",
            )
            for a in (45, 135, 225, 315)
        ]
        + [
            dict(cyl=[27, 0.3], at=[0, 0, 3.9], colour="#d8d8d8"),
            dict(rz=[[0, 0], [8.0, 0], [8.0, 3], [6.0, 3.2], [6.0, 4.8], [0, 4.8]], at=[0, 0, 4.0], colour="#c79a3a", metal=True),
            dict(box=[14, 7, 0.3], at=[-84, 53, 2.4], colour="#a01818"),
        ],
        c="photo",
        src="B3",
        tol=5,
    ),
    look=dict(type="plate"),
    material="as the top plate, brass bearing",
    colour="#161617",
    finish="satin black",
    detail=[
        "Seen only when the platter is off: a round well with a flat floor, six screws near the edge, four round the bearing, a brass bearing collar and the window of the 115/230 V switch at the lower left."
    ],
    refs=[("B3", "platter off"), ("B14", "seen through the holes of the platter")],
    build=["Flat pan under the platter.", "The inside is hidden in normal use; keep it simple."],
    unknown=["depth and exact places: only one photo at an angle"],
)
P.part(
    "belly",
    "Belly with feet blocks, tray and inlet box",
    "chassis",
    dict(
        w=r2(429.7, "over the round blocks"),
        d=photo(317.0, "AB3", "over the round blocks", 3),
        h=r2(16.17, "from 8.78 under the inlet box to 24.95"),
    ),
    dims=dict(
        block_dia=r2(64.88),
        block_z0=UP(r2(14.17, "the solved review photos give 13.5")),
        tray_x0=r2(125.7),
        tray_x1=r2(395.1),
        tray_z=UP(r2(13.48)),
        tray_y0=photo(22.0, "B16", "its rear wall stands just in front of the vents", 5),
        tray_y1=est(290.0, "front end not seen", 40),
        inlet_x0=r2(78.77),
        inlet_x1=r2(125.69),
        inlet_z0=UP(r2(8.78)),
        inlet_y0=est(34.0, "its front stands between the rear edge and the middle of the foot", 10),
        peg_dia=r2(17.97),
        peg_z0=UP(r2(12.48)),
    ),
    profile=dict(
        kind="solids",
        base="12.18 above the desk",
        solids=[dict(cyl=[64.88, 12.0], at=[a, b, 5.39], bevel=0.6) for a in (-182.4, 182.4) for b in (-126, 126)]
        + [dict(inset=[[3, 0], [1.2, 0.6], [0, 2.5], [0, 13.5]], w=269.4, d=268.0, r=4, at=[35.4, -20.0, 4.7])]
        + [
            dict(inset=[[3.2, 0], [1.0, 0.9], [0, 3.2], [0, 17.0]], w=46.92, d=50.0, r=3.2, at=[-122.77, -117.0, 0]),
            dict(box=[22.5, 14, 13.2], r=1.0, at=[-122.8, -138.0, 3.0], cut=True),
        ]
        + [
            q
            for x in (-85.8, 0.0, 85.9)
            for q in (
                dict(rz=[[6.9, 0], [8.98, 0], [8.98, 3.4], [6.9, 3.4], [6.9, 0]], at=[x, -133.0, 3.7]),
                dict(box=[14.4, 1.6, 2.0], at=[x, -133.0, 4.1]),
                dict(box=[1.6, 14.4, 2.0], at=[x, -133.0, 4.1]),
            )
        ],
        c="drw",
        src="R2+B16",
        tol=1.0,
    ),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#19191a",
    finish="fine grain, satin",
    detail=[
        "Round blocks over the four feet.",
        "A shallow tray covers motor and electronics; three small round air outlets with a cross in them stand under its rear edge.",
        "The mains inlet sits in a box of its own beside the tray, facing the rear.",
    ],
    refs=[("R2", "outline from behind"), ("B16", "inlet, vents, air outlet and foot from below"), ("B7", "from behind")],
    build=["Four round blocks, tray, inlet box, three round outlets."],
    unknown=["plan of the underside: only one photo of a corner exists", "screws", "where the audio cable leaves"],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=r2(67.87), h=r2(12.18)),
    dims=dict(
        bottom_dia=r2(64.0, tol=0.8),
        top_dia=r2(66.9),
        groove_z=r2(10.4, "fine line under the upper bevel", 0.3),
        hollow_dia=photo(60.0, "B16", "dark hollow round the pad", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [30.0, 0],
                    [32.0, 0],
                    [33.94, 2.0],
                    [33.94, 10.0],
                    [33.7, 10.1],
                    [33.7, 10.6],
                    [33.9, 10.7],
                    [33.4, 12.18],
                    [0, 12.18],
                    [0, 3.5],
                    [30.0, 3.5],
                    [30.0, 0],
                ]
            ),
            dict(cyl=[43.0, 3.6], at=[0, 0, 0.4], bevel=0.6, colour="#111112"),
        ],
        c="drw",
        src="R2+B16",
        tol=0.5,
    ),
    look=dict(type="foot"),
    material="plastic with rubber (est)",
    colour="#1b1b1c",
    finish="satin black",
    detail=["A flat ring, bevelled at top and bottom, hollow below.", "In the hollow stands a black disc with the grey pad."],
    refs=[("R2", "outline"), ("B16", "from below"), ("AB3", "two feet from the right")],
    build=["Revolve the profile."],
    unknown=[
        "how far it can be screwed out",
        "one review photo from the front shows a fine diamond pattern on the side of the front feet; every other photo shows them smooth",
    ],
)
P.part(
    "foot_neck",
    "Foot, neck",
    "foot",
    dict(
        dia=r2(45.9),
        h=photo(
            5.4,
            "FR+PP+BA",
            "visible gap between ring and block in the studio photos: front feet 3.7 and 3.0, rear feet 3.4 lower than in the drawing",
            0.7,
        ),
    ),
    dims=dict(
        gap_lowest=r2(1.99, "from 12.18 to 14.17: foot screwed in as in the drawing, the lowest setting known"),
        gap_review=photo(7.8, "B6", "feet 6.0 lower in the solved front and left-end photo; gap read 6.2 to 8", 1.0),
    ),
    look=dict(type="foot"),
    material="plastic (est)",
    colour="#141415",
    finish="satin",
    refs=[("R2", "neck between ring and block"), ("B16", "neck from below"), ("B6", "wide gap"), ("B5", "wide gap")],
    detail=[
        "The gap between ring and block is 2 mm in the drawing, about 5.4 mm in the studio photos and about 8 mm in the review photos: the feet are screwed out by different amounts (the manual does not mention it).",
        "Built as in the studio photos. For the lowest setting shorten the neck to 2.0 and lower everything above it by 3.4 mm; for the review photos lengthen it to 8.0 and lift everything by 2.6 mm.",
    ],
    build=["Short cylinder; its length sets how high the unit stands."],
)
P.part(
    "foot_pad",
    "Foot pad",
    "foot",
    dict(dia=photo(39.0, "B16", "grey disc against the ring of 67.9", 1.5), h=est(1.6, "thin pad", 0.8)),
    dims=dict(hole_dia=photo(8.0, "B16", "dark hole in the middle", 1.5)),
    profile=dict(
        kind="revolve", rz=[[4.0, 0], [19.2, 0], [19.5, 0.3], [19.5, 1.6], [4.0, 1.6], [4.0, 0]], c="photo", src="B16", tol=1.5
    ),
    look=dict(type="foot"),
    material="rubber or felt",
    colour="#8a8a8a",
    finish="matt light grey",
    refs=[("B16", "grey pad with a hole"), ("R2", "ends level with the ring")],
    build=["Flat ring."],
)

# ---- rear wall -----------------------------------------------------------------------------------------------------------
P.part(
    "hinge_holder",
    "Holder for the cover hinge",
    "hinge",
    dict(
        w=r2(52.5),
        hgt=r2(28.45, "from 38.43 to 66.88"),
        protrude=photo(3.0, "B16", "frame stands out from the leaning wall", 1.2),
    ),
    dims=dict(
        inner_w=r2(47.5),
        inner_z0=UP(r2(40.93)),
        hole_dia=r2(2.5),
        hole_dx=r2(32.94),
        hole_z_top=UP(r2(62.78)),
        hole_z_low=UP(r2(50.41)),
        channel_w=r2(11.03, "channel in the tub below the frame"),
        channel_z0=UP(r2(24.95)),
    ),
    profile=dict(
        kind="solids",
        base="rear wall; the point is x and z 52.65",
        solids=[
            dict(
                xy=[
                    [-26.25, -14.2],
                    [-23.75, -14.2],
                    [-23.75, 11.7],
                    [23.75, 11.7],
                    [23.75, -14.2],
                    [26.25, -14.2],
                    [26.25, 11.7],
                    [25.5, 13.5],
                    [23.75, 14.2],
                    [-23.75, 14.2],
                    [-25.5, 13.5],
                    [-26.25, 11.7],
                ],
                h=3.0,
            ),
            dict(xy=[[-23.8, -14.1], [23.8, -14.1], [23.8, 11.8], [-23.8, 11.8]], h=0.4, colour="#0c0c0d"),
        ]
        + [dict(xy=[[-12.2, -14.1], [12.2, -14.1], [12.2, 11.7], [-12.2, 11.7]], h=2.4)]
        + [
            q
            for s in (-1, 1)
            for q in (
                dict(
                    xy=[
                        [min(s * 12.2, s * 21.0), -2.0],
                        [max(s * 12.2, s * 21.0), -2.0],
                        [max(s * 12.2, s * 21.0), 6.6],
                        [min(s * 12.2, s * 21.0), 6.6],
                    ],
                    h=2.4,
                    holes=[
                        [
                            [s * 16.47 + 1.25 * math.cos(k * math.pi / 8), 2.24 + 1.25 * math.sin(k * math.pi / 8)]
                            for k in range(16)
                        ]
                    ],
                ),
                dict(
                    xy=[
                        [min(s * 12.2, s * 23.7), -14.1],
                        [max(s * 12.2, s * 23.7), -14.1],
                        [max(s * 12.2, s * 23.7), -6.0],
                        [min(s * 12.2, s * 23.7), -6.0],
                    ],
                    h=2.4,
                    holes=[
                        [
                            [s * 16.47 + 1.25 * math.cos(k * math.pi / 8), -10.13 + 1.25 * math.sin(k * math.pi / 8)]
                            for k in range(16)
                        ]
                    ],
                ),
            )
        ]
        + [
            dict(rz=[[2.6, 2.38], [2.85, 2.38], [2.85, 2.46], [2.6, 2.46], [2.6, 2.38]], at=[x, y, 0], colour="#2c2c2d")
            for x in (-16.47, 16.47)
            for y in (-10.13, 2.24)
        ],
        c="drw",
        src="R2+B16",
        tol=0.6,
    ),
    look=dict(type="hinge"),
    material="moulded with the tub",
    colour="#161617",
    finish="satin black",
    detail=[
        "A U-shaped frame, open at the top; in it a plate with four screw holes. The hinge of the dust cover (accessory) is screwed on here.",
        "Under each hole lies a dark step-shaped pocket; a flat ring 5.5 mm wide is pressed round each hole.",
        "Below the frame two flat channels, 11 mm wide, are cut into the rounded lower edge of the tub (they belong to the piece case).",
    ],
    refs=[("R2", "frame, steps and four holes"), ("B16", "close up from below"), ("SBA", "both holders")],
    build=["Frame, plate with four holes, pockets below them."],
    unknown=["depth of the pockets beside the holes"],
)
P.part(
    "ac_inlet",
    "Power inlet, 2 pins",
    "socket",
    dict(
        w=r2(22.46, "opening from 91.0 to 113.46"),
        hgt=r2(13.17, "opening from 11.78 to 24.95"),
        recess=est(1.0, "the figure-8 body stands just inside the box", 0.8),
    ),
    dims=dict(pin_dia=est(2.4, "IEC C8 standard", 0.1), pin_pitch=est(8.6, "IEC C8 standard", 0.1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[22.0, 12.6, 1.2], r=0.8, colour="#1b1b1c"),
            dict(cyl=[7.6, 3], at=[-3.9, 0, 0.2], cut=True),
            dict(cyl=[7.6, 3], at=[3.9, 0, 0.2], cut=True),
            dict(cyl=[2.4, 0.9], at=[-4.3, 0, 0.2], colour="#d9d9da", metal=True),
            dict(cyl=[2.4, 0.9], at=[4.3, 0, 0.2], colour="#d9d9da", metal=True),
        ],
        c="drw",
        src="R2+B16",
        tol=0.5,
    ),
    look=dict(type="socket", style="iec_c8"),
    material="black plastic, metal pins",
    colour="#1b1b1c",
    finish="satin",
    standard="iec-c8-inlet",
    refs=[("B16", "figure-8 inlet with two pins"), ("R2", "opening")],
    build=["Use the shared IEC C8 inlet (figure 8 with two pins)."],
)
P.part(
    "unit_label",
    "Serial number label",
    "plate",
    dict(
        w=photo(34.0, "B7", "white label on the rear wall", 3),
        hgt=photo(8.0, "B7", "white label on the rear wall", 1.5),
        protrude=est(0.1, "paper label", 0.05),
    ),
    look=dict(type="plate"),
    material="paper",
    colour="#e6e6e4",
    finish="matt white",
    refs=[("B7", "label at the right end of the rear wall"), ("B16", "same label, close")],
    build=["Flat label; leave it blank or with an invented number."],
)
P.part(
    "audio_cable",
    "Fixed audio cable with two RCA plugs and ground wire",
    "cable",
    dict(dia=est(4.0, "usual screened core", 0.8), length=est(1200, "the manual does not give it", 300)),
    profile=dict(
        kind="solids",
        base="desk; the point is where the cable leaves the tray",
        solids=[
            dict(path=[[0, 0, 16.4], [0, -6, 10], [-3, -24, 3.2], [-10, -60, 2.2], [-40, -84, 2.1], [-120, -88, 2.1]], dia=4.0),
            dict(
                path=[[4.2, 0, 16.4], [4.2, -5, 10], [1.5, -22, 3.2], [-6, -56, 2.2], [-38, -79, 2.1], [-120, -83, 2.1]], dia=4.0
            ),
            dict(path=[[8, 0, 13], [8, -4, 8], [5, -20, 2.4], [-2, -50, 1.2], [-36, -74, 1.0], [-140, -78, 1.0]], dia=1.8),
        ]
        + [
            dict(rz=[[0, 0], [2.6, 0], [4.2, 3], [4.6, 18], [4.6, 27], [0, 27]], at=[-120, y, 4.7], axis=[-1, 0, 0], colour=c)
            for y, c in ((-92.0, "#c22340"), (-80.6, "#e2e0d8"))
        ]
        + [
            dict(
                rz=[[0, 0], [4.15, 0], [4.15, 6.0], [1.6, 6.0], [1.6, 13.4], [0.8, 14.6], [0, 14.6]],
                at=[-147, y, 4.7],
                axis=[-1, 0, 0],
                colour="#cfcfd1",
                metal=True,
            )
            for y in (-92.0, -80.6)
        ],
        c="est",
        src="B3",
        tol=6,
    ),
    look=dict(type="cable"),
    material="black twin cable, red and white grips",
    colour="#141415",
    finish="satin",
    detail=[
        "Fixed to the unit; one red and one white plug and a thin ground wire.",
        "The mains cable with its flat Euro plug is loose.",
    ],
    refs=[("B3", "cables beside the unit"), ("B7", "coil behind the unit"), ("M5", "phono out with ground wire")],
    build=["Two round cores and a thin wire behind the unit.", "Leave it out when the stand hides it."],
    unknown=["length", "the place where it leaves the belly"],
)

# ---- platter: the piece of the PLX-500, set 6.22 lower ---------------------------------------------------------------------
ZP = ph(
    81.78, "lower edge of the lip; cone, shoulder, dots and spindle of the PLX-500 platter all fit when it is set 6.2 lower", 0.5
)
CONE = lambda r: 90.05 + (163.73 - r) * math.tan(math.radians(30)) - 88.0
ROWS = [(152.15, 180, 0.0, 2.5, 2.1), (155.48, 133, 0.17, 3.3, 2.9), (158.80, 216, 1.658, 2.5, 2.1), (162.13, 160, 0.0, 3.3, 2.9)]
wedge = lambda a, r0, r1, w: [
    [
        round(r * math.sin(math.radians(a)) + s * w / 2 * math.cos(math.radians(a)), 2),
        round(r * math.cos(math.radians(a)) - s * w / 2 * math.sin(math.radians(a)), 2),
    ]
    for r, s in ((r0, -1), (r0, 1), (r1, 1), (r1, -1))
]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=pub(332, "M5"), h=ph(11.9, "lip 81.8 to top 93.7: shoulder read at 93.7 and 93.8", 0.5)),
    dims=dict(
        lip_top_h=s9(2.05),
        cone_angle_deg=s9(30.0),
        cone_top_dia=s9(300.64),
        top_dia=s9(294.92),
        dot_rows=4,
        dot_rise=s9(0.4),
        dot_small_dia_base=t2(2.5),
        dot_big_dia_base=t2(3.3),
        round_hole_dia=photo(26.0, "B14", "two round holes", 3),
        round_hole_r=photo(66.0, "B14", "from the spindle", 6),
        square_hole_w=photo(40.0, "B14", "two holes with four corners", 5),
        square_hole_d=photo(28.0, "B15", "along the radius", 4),
        square_hole_r=photo(114.0, "B14", "from the spindle", 8),
        hub_ring_dia_below=photo(190.0, "B15", "ring wall under the platter", 8),
        rib_count_below=photo(10, "B15", "spokes counted from below", 0),
    ),
    profile=dict(
        kind="solids",
        base="85.18 above the desk",
        solids=[
            dict(
                rz=[
                    [0, 6.4],
                    [0, 11.9],
                    [147.46, 11.9],
                    [150.32, 10.25],
                    [150.32, 9.79],
                    [163.73, 2.05],
                    [164.53, 2.05],
                    [166.0, 1.2],
                    [166.0, 0],
                    [160.5, 0],
                    [160.5, 1.2],
                    [147.0, 7.8],
                    [95.0, 7.8],
                    [95.0, -1.5],
                    [91.5, -1.5],
                    [91.5, 7.0],
                    [16, 7.0],
                    [16, 6.4],
                    [0, 6.4],
                ]
            ),
            dict(rz=[[150.4, 9.5], [163.6, 1.88], [163.6, 2.13], [150.4, 9.75]], colour="#0e0e0f"),
            dict(rz=[[4, 11.8], [146.3, 11.8], [146.3, 12.0], [4, 12.0]], colour="#1c1c1d"),
        ]
        + [
            dict(
                cyl=[26.0, 30],
                at=[round(66 * math.sin(math.radians(a)), 2), round(-66 * math.cos(math.radians(a)), 2), -5],
                cut=True,
            )
            for a in (-51, 129)
        ]
        + [dict(xy=wedge(a, 100, 128, 40), h=30, at=[0, 0, -5], cut=True) for a in (44, 224)],
        dots=[
            dict(r=r, z=round(CONE(r), 3), count=n, first_deg=a, dia=b, top_dia=t, rise=0.4, lean_deg=30)
            for r, n, a, b, t in ROWS
        ],
        c="drw",
        src="S9+T2+B14",
        tol=0.6,
    ),
    look=dict(type="turntable_platter", dot_color="#dcdcde"),
    material="die-cast aluminium",
    colour="#b9b9bb",
    finish="bright turned lip and shoulder; the 30 degree cone between them is satin black with raised bright dots; the flat top is satin black",
    detail=[
        "Four rows of dots. Counted from the spindle: 180 small, 133 big, 216 small, 160 big.",
        "Each dot is a low round stud, 0.4 mm high.",
        "first_deg counts from the rear edge, clockwise seen from above; it was read with the platter in the place of the maker photos.",
        "Under the mat: two round and two four-cornered holes. From below: bare metal, a ring wall, ten spokes, a hub.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45]),
    refs=[
        ("T2", "689 dots from above"),
        ("SOLVE", "672 dots found in the photo from above, 445 and 428 in the two others"),
        ("B14", "holes in the top"),
        ("B15", "from below"),
        ("S9", "outline from the side"),
    ],
    build=[
        "Revolve the profile.",
        "Paint the cone and the flat top black.",
        "Add the 689 studs from dots.",
        "Cut the four holes; the mat hides them.",
    ],
    unknown=["thickness of the casting"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=t2(295.0), h=ph(2.4, "printed ring read at 96.9, edge at 95.0, platter at 93.7", 0.9)),
    dims=dict(
        ring_dia=ph(273.2, "middle of the grey printed ring", 0.5),
        ring_w=photo(2.2, "TP", "grey printed ring", 0.4),
        hole_dia=photo(7.5, "B3", "against the mat", 1.0),
    ),
    look=dict(type="platter"),
    material="felt",
    colour="#1a1a1b",
    finish="woven felt, black",
    refs=[("TP", "mat with its ring"), ("B3", "mat on its own"), ("T2", "circle")],
    build=["Flat disc.", "One printed ring; the maker logo stays blank."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=s8(7.15, "photos 6.9 to 7.2"), h=ph(12.0, "from the mat to 108.1", 0.8)),
    dims=dict(cone_from_z=UP(ph(103.9, "edge where the cone begins", 0.5))),
    profile=dict(
        kind="revolve",
        base="top of the slip mat",
        rz=[[0, 0], [3.576, 0], [3.576, 7.8], [1.285, 11.3], [0.8, 11.75], [0, 12.0]],
        c="photo",
        src="SOLVE+S9",
        tol=0.6,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c8c8ca",
    finish="polished",
    refs=[("FR", "cone and shaft"), ("PP", "cone and shaft"), ("S9", "outline")],
    build=["Revolve the profile."],
)
# ---- power, start, speed -------------------------------------------------------------------------------------------------
WINDOW = lambda r0, r1, a0=-61.0, a1=29.5: [
    [
        round(r * math.cos(math.radians(a0 + (a1 - a0) * (k if r == r1 else 14 - k) / 14)), 3),
        round(r * math.sin(math.radians(a0 + (a1 - a0) * (k if r == r1 else 14 - k) / 14)), 3),
    ]
    for r in (r1, r0)
    for k in range(15)
]  # degrees from the right side, positive toward the player
P.part(
    "power_sleeve",
    "POWER knob, metal sleeve",
    "knob",
    dict(dia=t2(30.4), h=ph(21.3, "top at 106.6 above the desk", 0.5)),
    dims=dict(
        top_dia=ph(29.4, "bright ring in the picture from above", 0.5),
        inner_dia=t2(25.4),
        opening_dia=t2(30.9),
        notch_depth=s9(4.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[12.7, 0], [15.2, 0], [15.0, 20.8], [14.6, 21.3], [14.05, 21.35], [12.7, 21.1], [12.7, 0]]),
            dict(box=[8, 40, 10], at=[-13.9, 0, 17.3], cut=True),
            dict(xy=WINDOW(11, 18), h=15.85, at=[0, 0, -1], cut=True),
        ],
        c="photo",
        src="SOLVE+T2",
        tol=0.5,
    ),
    look=dict(type="power_switch_knob", style="metal"),
    material="metal or metallised plastic",
    colour="#a9a9ab",
    finish="satin silver, bright edge",
    detail=[
        "The far left of the sleeve is cut down so that the ribbed edge of the black cap can be gripped.",
        "A red strobe window sits in its side toward the platter.",
    ],
    refs=[("T2", "plan"), ("B8", "close up"), ("TP", "bright ring with its cut"), ("PP", "at an angle")],
    build=["Revolve the profile, cut the notch on the left.", "Set strobe_window into the side."],
)
P.part(
    "power_cap",
    "POWER knob, cap",
    "knob",
    dict(dia=t2(25.0), h=ph(21.3, "level with the sleeve", 0.6)),
    dims=dict(
        face_dia=photo(23.6, "TP", "smooth face inside the ribs", 0.6), ribs=est(90, "fine ribs, counted on a short stretch", 12)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [round(r * math.cos(math.radians(4 * k + a)), 3), round(r * math.sin(math.radians(4 * k + a)), 3)]
                    for k in range(90)
                    for r, a in ((12.5, -1.0), (12.5, 1.0), (12.2, 1.5), (12.2, 2.5))
                ],
                h=20.7,
            ),
            dict(rz=[[0, 20.7], [12.2, 20.7], [11.8, 21.3], [0, 21.3]]),
        ],
        c="photo",
        src="SOLVE+B8",
        tol=0.6,
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, fine ribs round the edge, light printing",
    printed=["OFF", "ON", "POWER", "arc with two arrow heads from OFF to ON"],
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "arc on the cap between OFF and ON", 20)),
    refs=[("TP", "printing and ribs"), ("B8", "close up"), ("T2", "circle")],
    build=["Revolve the profile, rib the edge.", "Printing lies on the cap: see the prints with level 21.3."],
)
P.part(
    "strobe_window",
    "Strobe light window",
    "lamp",
    dict(
        w=t2(9.0, tol=0.8),
        d=t2(21.4, "from y 266.8 to 288.2", 0.8),
        h=ph(14.8, "as deep below the top of the sleeve as on the PLX-500", 0.8),
    ),
    dims=dict(
        cover_r=photo(16.9, "TP", "the clear cover bulges out of the sleeve; seen from the front too", 0.8),
        red_r=est(13.9, "red face behind the clear cover, as on the PLX-500", 0.6),
        front_edge_deg=photo(29.5, "TP", "from the right side toward the player", 3),
        rear_edge_deg=t2(-61, tol=3),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(xy=WINDOW(12.75, 13.9, -58, 25), h=12.2, at=[0, 0, 1.4], colour="#ff2a2a", glow=1.0),
            dict(xy=WINDOW(13.95, 15.3), h=14.8, colour="#f2b8b0", alpha=0.3),
            dict(
                rz=[
                    [15.2, 0.1],
                    [16.5, 0.1],
                    [16.9, 1.0],
                    [16.9, 3.4],
                    [16.5, 6.0],
                    [15.9, 8.4],
                    [15.25, 10.4],
                    [15.2, 10.4],
                    [15.2, 0.1],
                ],
                colour="#f2dcd8",
                alpha=0.3,
                within=dict(xy=WINDOW(14, 19, -50, 27), h=14),
            ),
        ],
        c="photo",
        src="TP+B8",
        tol=0.8,
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#ff2a22", where="the red face behind the clear cover glows and lights the dots beside it"),
    material="clear plastic over a red lamp",
    colour="#e8281f",
    finish="gloss",
    detail=["A clear cover; its lower part bulges about 2.6 mm out of the sleeve like a lens. Behind it a red glowing face."],
    refs=[("TP", "red window and clear cover from above"), ("PP", "at an angle"), ("B8", "close up"), ("T2", "outline")],
    build=["Cut the opening out of the sleeve.", "Clear cover in it, red face behind it.", "Red light on the dots next to it."],
    unknown=["the lamp behind it"],
)
FR4 = lambda w, d, r=0.6: [
    [
        round(sx * (w / 2 - r) + r * math.cos(math.radians(a + 22.5 * k)), 3),
        round(sy * (d / 2 - r) + r * math.sin(math.radians(a + 22.5 * k)), 3),
    ]
    for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
    for k in range(5)
]
P.part(
    "start_frame",
    "Frame of START/STOP",
    "bezel",
    dict(w=t2(43.1), d=t2(33.1), h=est(1.6, "depth of the frame", 0.6)),
    dims=dict(
        opening_w=t2(43.1),
        opening_d=t2(33.1),
        inner_w=photo(40.4, "TP", "round the cap", 0.5),
        inner_d=photo(30.0, "TP", "round the cap", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="1.4 below the top face",
        solids=[dict(xy=FR4(43.0, 33.0), holes=[FR4(40.4, 30.0, 0.4)], h=1.6), dict(box=[41.0, 31.0, 0.3])],
        c="drw",
        src="T2",
        tol=0.5,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black",
    refs=[("T2", "frame outline"), ("B8", "close up"), ("TP", "from above")],
    build=["Flat frame let into the top plate."],
    unknown=["depth"],
)
P.part(
    "start_cap",
    "START/STOP button",
    "button",
    dict(
        w=ph(39.6, "corners in three pictures", 0.4),
        d=ph(29.2, "corners in three pictures", 0.4),
        h=ph(3.25, "front edge; the rear edge stands 2.35 high", 0.4),
    ),
    dims=dict(rear_h=ph(2.35, tol=0.4), side_below_face=est(1.0, "the side goes down into the frame", 0.5)),
    profile=dict(
        kind="solids",
        base="top face; the side goes on 1.0 below it",
        solids=[
            dict(
                pts=[[-14.6, -1.0], [14.6, -1.0], [14.6, 2.9], [14.25, 3.25], [-14.25, 2.35], [-14.6, 2.0]],
                d=39.6,
                turn=90,
                round=0.2,
            )
        ],
        c="photo",
        src="SOLVE",
        tol=0.4,
    ),
    look=dict(type="button", style="metal_top square"),
    material="metal cap",
    colour="#b8b8ba",
    finish="brushed silver, black lettering",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual push button", 0.5)),
    printed=["START/STOP"],
    refs=[("B8", "brushed face and lettering"), ("TP", "corners and lettering"), ("PP", "height"), ("T2", "outline")],
    build=["Flat box that rises .9 mm toward the player.", "Brushed metal, black lettering."],
)
P.part(
    "key_frame",
    "Frame of the speed keys",
    "bezel",
    dict(w=t2(49.1), d=t2(9.6), h=est(1.6, "depth of the frame", 0.6)),
    dims=dict(opening_w=t2(49.1), opening_d=t2(9.6), key_hole_w=t2(22.4), key_hole_d=t2(6.9), key_pitch=t2(24.0)),
    profile=dict(
        kind="solids",
        base="1.4 below the top face",
        solids=[
            dict(
                xy=FR4(49.0, 9.5, 0.5),
                holes=[
                    [[-23.3, -3.46], [-0.85, -3.46], [-0.85, 3.46], [-23.3, 3.46]],
                    [[0.7, -3.46], [23.3, -3.46], [23.3, 3.46], [0.7, 3.46]],
                ],
                h=1.6,
            ),
            dict(box=[47.4, 8.1, 0.3]),
        ],
        c="drw",
        src="T2",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black",
    refs=[("T2", "frame and two openings"), ("B8", "close up"), ("TP", "from above")],
    build=["Flat frame with two openings let into the top plate."],
    unknown=["depth"],
)
P.part(
    "speed_key",
    "Speed key",
    "button",
    dict(w=t2(22.18), d=t2(6.68), h=ph(2.0, "tops in three pictures", 0.5)),
    dims=dict(
        top_w=photo(20.4, "TP", "flat top", 0.5),
        top_d=photo(4.9, "TP", "flat top", 0.5),
        window_w=photo(4.0, "TP", "slot at the right end", 0.4),
        window_d=photo(1.3, "TP", "slot at the right end", 0.3),
        window_x=photo(7.7, "TP", "middle of the window from the middle of the key", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -0.9], [0, 1.2], [0.9, 2.0]], w=22.18, d=6.68, r=0.4),
            dict(box=[4.0, 1.3, 0.12], r=0.3, at=[7.7, 0.25, 1.93], colour="#ff5a3a", glow=0.8),
        ],
        c="photo",
        src="SOLVE+T2",
        tol=0.4,
    ),
    look=dict(type="button", style="slim"),
    material="metal or metallised plastic",
    colour="#b9b9bb",
    finish="satin silver, dark printing",
    light=dict(
        colour="#ff5a3a", where="small window at the right end; only the chosen speed lights orange-red, the other window is dark"
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("T2", "plan"), ("B8", "close up"), ("PP", "33 lit orange-red, 45 dark")],
    build=["Bevelled bar with a window 4.0 x 1.3 mm; dark (#151515) when it is off."],
)
pill = lambda r, half=7.0: [
    [round(half * s + r * math.sin(math.radians(a)), 3), round(-r * math.cos(math.radians(a)), 3)]
    for s, b in ((1, 0), (-1, 180))
    for a in range(b, b + 181, 12)
]
P.part(
    "light_pod",
    "Plate of the stylus light",
    "bezel",
    dict(w=t2(28.3), d=t2(14.3), h=est(2.2, "as deep as the seat of the switch", 0.6)),
    dims=dict(
        opening_w=t2(28.3),
        opening_d=t2(14.3),
        opening_corner_r=t2(7.15),
        top_above_face=est(0.2, "fine step round it", 0.2),
        seat_dia_top=photo(9.6, "TP", "dark ring of the dished seat", 0.8),
        seat_dia_floor=photo(8.6, "TP", "inside the dark ring; the drawing gives 9.5", 0.8),
        seat_floor=est(-0.8, "the floor is as light as the plate, so the seat is shallow", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="2.0 below the top face",
        solids=[
            dict(xy=pill(7.1), h=1.4),
            dict(xy=pill(6.7), h=2.2),
            dict(rz=[[0, 1.2], [4.3, 1.2], [4.8, 2.3], [0, 2.3]], at=[7.2, 0, 0], cut=True),
        ],
        c="drw",
        src="T2",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#19191a",
    finish="as the top plate",
    refs=[("T2", "outline, circles"), ("B10", "pill with the dished seat"), ("TP", "from above")],
    build=["Pill-shaped plate with a groove round it.", "Cone seat for the switch."],
)
P.part(
    "stylus_light",
    "Stylus light",
    "lamp",
    dict(
        dia=ph(10.4, "side of the post in PP and FR, top in TP; the drawing gives 11.0", 0.4),
        h=ph(28.6, "raised; top at 110.5", 0.5),
    ),
    dims=dict(top_dia=photo(10.0, "TP", "bright spun top", 0.4)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(rz=[[0, -1.6], [5.2, -1.6], [5.2, 28.0], [5.1, 28.3], [4.8, 28.6], [0, 28.55]])],
        c="photo",
        src="SOLVE+T2",
        tol=0.4,
    ),
    look=dict(type="target_light"),
    light=dict(colour="#f4f6ff", where="white light from the side of the raised post toward the needle"),
    material="metal",
    colour="#cfcfd1",
    finish="smooth polished chrome, spun top",
    motion=dict(kind="pop up", axis="z", travel_mm=est(27.5, "sinks until its top is level with the plate", 2)),
    refs=[("FR", "height"), ("T2", "circles"), ("PP", "post at an angle"), ("B13", "from the front")],
    build=["Revolve the profile; smooth mirror-like side.", "Shown raised, as in the maker pictures."],
    unknown=["size of the light opening in its side"],
)
P.part(
    "light_switch",
    "Switch of the stylus light",
    "button",
    dict(dia=t2(5.55), h=ph(5.1, "top at 87.0", 0.5)),
    dims=dict(top_dia=photo(4.9, "TP", "bright top", 0.4)),
    profile=dict(
        kind="solids",
        base="top face; it goes down to the floor of its seat",
        solids=[
            dict(rz=[[0, -1.8], [2.775, -1.8], [2.775, 4.7], [2.4, 5.1]]),
            dict(rz=[[0, 4.8], [2.4, 5.1], [0, 5.05]], colour="#c4c4c6", metal=True),
        ],
        c="photo",
        src="SOLVE+T2",
        tol=0.4,
    ),
    look=dict(type="button", style="metal round"),
    material="metal",
    colour="#b4b4b6",
    finish="bright metal, spun top",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual push button", 0.6)),
    refs=[("T2", "circle"), ("B10", "bright top in its seat"), ("PP", "height")],
    build=["Revolve the profile."],
)

# ---- pitch ---------------------------------------------------------------------------------------------------------------
NAR = [
    [-10, 0.35],
    [10, 0.35],
    [10, 2.6],
    [8.2, 3.3],
    [6.4, 4.6],
    [5.0, 6.6],
    [4.0, 9.0],
    [3.5, 10.6],
    [3.2, 10.85],
    [-3.2, 10.85],
    [-3.5, 10.6],
    [-4.0, 9.0],
    [-5.0, 6.6],
    [-6.4, 4.6],
    [-8.2, 3.3],
    [-10, 2.6],
]
P.part(
    "pitch_cap",
    "Pitch slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t2(16.5),
            d=t2(20.0),
            h=ph(10.85, "ridge at 96.2 above the desk", 0.5),
            color="#1b1b1c",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    dims=dict(
        ridge_d=ph(7.0, "from y 249.5 to 256.5", 0.4),
        line_d=photo(1.0, "TP", "white line on the ridge", 0.2),
        gap_below=est(0.35, "free of the plate", 0.3),
        slot_w=t2(2.5),
        travel=t2(100.0, "scale from 203.1 to 303.1"),
    ),
    profile=dict(
        kind="two outlines",
        wide=[[-8.25, 0.35], [8.25, 0.35], [8.25, 10.85], [-8.25, 10.85]],
        narrow=NAR,
        c="photo",
        src="SOLVE+B10",
        tol=0.6,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#1b1b1c",
    finish="satin black, silver on the silver unit; white line across the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=t2(100.0, "printed scale from 8 to +8")),
    refs=[
        ("B10", "hollow flanks, ridge and line"),
        ("TP", "from above"),
        ("PP", "ridge height"),
        ("SPP", "silver version"),
        ("T2", "plan"),
    ],
    build=[
        "Side outline pulled 16.5 mm wide.",
        "White line 1.0 mm wide over the ridge.",
        "It runs in a plain slot of the top plate.",
    ],
)
P.part(
    "zero_light",
    "Zero light",
    "led",
    dict(w=photo(5.4, "TP", "glowing bar", 0.4), d=photo(2.0, "TP", "glowing bar", 0.3), h=est(0.1, "flush lens", 0.1)),
    look=dict(type="led", style="bar"),
    light=dict(colour="#d8ff2a", where="lights at zero"),
    material="plastic",
    colour="#d8ff2a",
    finish="yellow-green, glowing",
    refs=[("TP", "glowing bar beside 0"), ("B10", "switched off: a dark bar with a thin edge"), ("T2", "outline")],
    build=["Flush bar left of the middle of the scale."],
)

# ---- tonearm base: pieces of the PLX-500, proved on the MK4 pictures ------------------------------------------------------
PLX = "read on the PLX-500 pictures; "
plx = lambda v, how="", tol=0.6: drw(v, "S8", SAME + ": " + PLX + how, tol)
QX, QY = (
    376.7,
    94.3,
)  # the pivot stands 1.3 to the left and .7 behind the middle of the discs: read in three solved pictures (376.6, 94.0)
V = (-0.0753, 0.9972, 0)
U = (0.9085, 0.4179, 0)
HS = (-0.5045, 0.8634, 0)  # along the arm body to the player, along the gimbal, along the headshell
arm = lambda v, u=0.0: (QX + v * V[0] + u * V[1], QY + v * V[1] - u * V[0])  # a point on the arm body axis
YAW = math.degrees(math.atan2(U[1], U[0]))
SHELL = math.degrees(math.atan2(-HS[0], HS[1]))
P.part(
    "scale_plate",
    "Arm height scale plate",
    "plate",
    dict(dia=s8(115.0), h=ph(2.2, "from 81.4 inside the top plate to 83.6; the edge was read at 82, the ring at 83.7", 1)),
    dims=dict(
        inner_dia=s8(88.0),
        ring_edge_dia=s8(115.94, "groove in the top plate"),
        opening_dia=s8(115.94, "groove round the disc", 0.6),
        cut_radius=plx(167.5, "cut off along the platter", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -2.0], [57.5, -2.0], [57.3, 0.15], [54.0, 0.6], [50.0, 1.3], [47.0, 1.6], [44.0, 1.7], [0, 1.7]]),
            dict(cyl=[335.0, 9], at=[-199.0, 80.0, -5], cut=True),
        ],
        c="drw",
        src="S8+S9",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black, plain",
    detail=[
        "It falls away toward the edge.",
        "Beside the platter it is cut off along an arc round the spindle.",
        "Plain: other than on the PLX-500 no height scale is printed on it.",
    ],
    refs=[
        ("TP", "plain disc with its cut along the platter"),
        ("S8", "circles"),
        ("PP", "edge and slope"),
        ("B11", "plain black disc close up"),
    ],
    build=["Revolve the profile, cut it round the spindle."],
)
GEAR = [
    [round(r * math.sin(math.radians(3 * k + a)), 3), round(-r * math.cos(math.radians(3 * k + a)), 3)]
    for k in range(120)
    for r, a in ((44.0, 1.14), (44.0, 2.52), (42.7, 2.68), (42.7, 3.98))
]  # ribs 1.38 degrees wide, one of them in the middle of 145.83 degrees
P.part(
    "height_ring",
    "Arm height ring",
    "dial",
    dict(dia=s8(88.0), h=ph(9.37, "from 83.63 to 93.0", 0.6)),
    dims=dict(
        rib_count=plx(120, "counted on three stretches of the edge", 1),
        rib_w_deg=two(1.38, "at the outer edge", 0.1),
        rib_root_dia=plx(85.4, "bottom of the grooves", 0.4),
        chamfer=s9(1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=GEAR, h=8.37), dict(rz=[[0, 8.37], [43.0, 8.37], [42.3, 9.37], [0, 9.37]])],
        c="drw",
        src="S9+S8",
        tol=0.3,
    ),
    look=dict(type="arm_height_ring", style="ribbed"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    detail=["120 upright ribs, 3 degrees apart.", "No white line was seen on it in any MK4 picture."],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=plx(180, "from 0 at the front right to 6 mm at the rear left, 30 degrees for each millimetre", 3),
        lifts_arm_mm=est(6, "as on the PLX-500; the MK4 manual gives no travel", 2),
    ),
    refs=[("S9", "height and outline"), ("S8", "diameter"), ("PP", "ribs"), ("TP", "ribs from above")],
    build=["Ribbed outline pulled up, small chamfer on top."],
)
P.part(
    "arm_base",
    "Arm base disc",
    "other",
    dict(dia=s8(79.0), h=s9(1.54, "from 92.96 to 94.50")),
    dims=dict(slot_x0=s8(394.45), slot_x1=s8(397.47), slot_y0=s8(113.2), slot_y1=s8(127.0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [39.5, 0], [39.5, 1.04], [39.0, 1.54], [0, 1.54]]),
            dict(box=[3.0, 13.8, 6], at=[17.96, 25.1, -1], cut=True),
        ],
        c="drw",
        src="S9+S8",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#111112",
    finish="satin black",
    refs=[("S8", "circle and lever slot"), ("S9", "height"), ("TP", "from above")],
    build=["Flat disc with a slot for the lever.", "Two small raised marks beside the slot: arm up, arm down."],
)
P.part(
    "turret",
    "Arm bearing seat",
    "other",
    dict(dia=s8(37.2), h=s9(9.1, "from 94.50 to 103.60")),
    dims=dict(step_dia=s8(30.0)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [18.6, 0], [18.6, 8.1], [18.1, 8.6], [15.0, 8.6], [14.7, 9.1], [0, 9.1]],
        c="drw",
        src="S8+S9",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#131314",
    finish="satin black",
    refs=[("S8", "four circles about the pivot"), ("PP", "round step under the bracket")],
    build=["Revolve the profile."],
)
LK = [[4.6, -4.2], [12.6, -3.9], [12.4, 1.6], [4.3, 2.4]]
AH = (
    [[-34.0, -10], [0, -10]]
    + [[round(10 * math.sin(math.radians(a)), 3), round(-10 * math.cos(math.radians(a)), 3)] for a in range(10, 180, 10)]
    + [[0, 10], [-34.0, 10]]
)
P.part(
    "antiskate_housing",
    "Anti-skating housing",
    "other",
    dict(w=s8(44.0), d=s8(20.0), h=s9(8.2, "from 94.46 to 102.66")),
    dims=dict(end_radius=s8(10.0), mark_x=s8(405.5), mark_size=plx(2.3, "raised triangle that points at the dial", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=AH, h=8.2),
            dict(xy=[[-13.6, -1.1], [-11.1, 0], [-13.6, 1.1]], h=0.5, at=[0, 0, 8.2]),
            dict(xy=[[0, -10]] + AH[2:-2] + [[0, 10], [-6, 10], [-6, -10]], h=1.5, at=[0, 0, -1.4]),
        ],
        c="drw",
        src="S8+S9",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#131314",
    finish="satin black",
    refs=[("S8", "outline with the round end"), ("S9", "height"), ("PP", "arm with the dial on it"), ("TP", "triangle mark")],
    build=["Bar with a round end that runs from the bearing seat to the dial."],
)
P.part(
    "antiskate_dial",
    "ANTI-SKATING dial",
    "dial",
    dict(dia=s9(19.0), h=two(4.92, "printed marks at 110.98 above the desk, from 102.66; 107.7 in the solved MK4 pictures", 0.1)),
    dims=dict(top_dia=s9(17.5)),
    profile=dict(kind="revolve", rz=[[0, 0], [9.5, 0], [9.25, 4.42], [8.75, 4.92], [0, 4.92]], c="drw", src="S9", tol=0.2),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#1b1b1c",
    finish="grained black, light printing",
    printed=[
        "ANTI-SKATING",
        "0 1 2 3 4 5 6 7",
        "dot at 0, a long mark at 1 to 7 and three short marks between; none between 0 and 1",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=plx(180, "from 0 to 7 on its scale", 5)),
    refs=[("S8", "circle"), ("S9", "outline"), ("TP", "scale"), ("B11", "close up")],
    build=["Revolve the profile.", "Printing lies on it: see the prints with level 27.62."],
)
BR = [
    [-35.7, 0],
    [-32.1, 36.8],
    [-31.5, 39.2],
    [-30.0, 40.9],
    [-27.6, 41.54],
    [0, 41.54],
    [0, 36.54],
    [-22.6, 36.54],
    [-24.6, 35.4],
    [-25.45, 32.5],
    [-25.45, 12.5],
    [-23.4, 10.5],
    [8.0, 10.5],
    [8.0, 0],
]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(
        w=two(40.6, "leg to the end over the pivot; the rear view agrees", 0.3),
        d=s11(9.8, "width of the bar seen from the right"),
        h=s9(41.54, "from 94.10 to 135.64"),
    ),
    dims=dict(
        foot_d=s8(13.0),
        gap_h=s9(26.0),
        top_bar_h=s9(5.0),
        lean_of_leg=two(3.6, tol=0.3),
        leg_d_bottom=s9(12.8, tol=0.4),
        end_radius=s8(4.9),
        edge_radius=s9(0.75, "two lines along every edge"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=BR, d=9.8, round=0.75),
            dict(cyl=[9.8, 5.0], at=[0, 0, 36.54], round=0.75),
            dict(pts=[[-35.7, 0], [-35.2, 5.5], [-24, 5.5], [-24, 0]], d=13.0, round=0.5),
        ],
        c="drw",
        src="S9+S11",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#1d1d1f",
    finish="satin black",
    detail=[
        "A C-shaped yoke seen from the front: a broad leaning leg on the left, a bar over the top that ends right over the pivot.",
        "All edges are rounded 0.75 mm; the end over the pivot is a half circle.",
    ],
    refs=[
        ("FR", "the yoke almost from the front; both top edges read in two pictures"),
        ("PP", "at an angle"),
        ("S8", "plan, turned 25 degrees"),
        ("S9", "outline"),
        ("S11", "outline from the side"),
    ],
    build=["Pull the outline 9.8 mm deep, widen the foot to 13 mm.", "Round the edges, round the end over the pivot."],
)
FRAME = lambda x0, z0, x1, z1, r, n=5: [
    [round(x + r * math.cos(math.radians(a + 90 * k / n)), 3), round(z + r * math.sin(math.radians(a + 90 * k / n)), 3)]
    for x, z, a in ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180), (x1 - r, z0 + r, 270))
    for k in range(n + 1)
]
P.part(
    "gimbal",
    "Gimbal frame",
    "other",
    dict(
        w=two(39.8, "from 22.2 left to 17.6 right of the pivot; the rear view gives 39.5", 0.3),
        d=s11(9.85, "side face 8.9 wide seen from the right, turned 25 degrees"),
        h=s9(24.73, "from 105.50 to 130.23"),
    ),
    dims=dict(
        bar_left=two(4.05, tol=0.2),
        bar_right=two(4.5, tol=0.3),
        bar_top=two(4.8, tol=0.2),
        corner_r=two(4.6, tol=0.5),
        cross_tube_dia=s11(12.0, "part of its circle beside the frame", 0.6),
        cross_tube_step_dia=plx(9.0, "thinner step at both ends", 0.8),
        edge_radius=s9(0.75, "two lines along every edge"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=FRAME(-22.2, 0, 17.6, 24.73, 4.6), d=9.85, at=[0, -0.2, 0], round=0.75),
            dict(pts=FRAME(-18.15, 4.9, 13.1, 19.95, 2.0), d=30, cut=True),
            dict(cyl=[12.0, 27.8], at=[-17.0, 0, 11.73], axis=[1, 0, 0], colour="#3a3a3c", metal=True),
            dict(cyl=[9.0, 31.2], at=[-18.1, 0, 11.73], axis=[1, 0, 0], colour="#2a2a2c"),
        ],
        c="drw",
        src="S9+S11+PLXP",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#1b1b1d",
    finish="satin black, dark grey tube across",
    detail=[
        "A rounded frame that hangs in the bracket on the pivot screw and turns with the arm.",
        "The arm body tilts on a cross tube held by two side screws.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(65, "from the rest to the end of a record", 10)),
    refs=[
        ("FR", "frame, cross tube and side screw"),
        ("PP", "at an angle"),
        ("S9", "outline"),
        ("S11", "side face and tube"),
        ("S8", "plan"),
    ],
    build=["Rounded frame with 5 mm bars.", "Cross tube through it."],
)
P.part(
    "pivot_screw",
    "Pivot screw",
    "screw",
    dict(dia=s8(6.1), h=s9(0.5)),
    dims=dict(inner_dia=plx(4.2, "inner screw", 0.3), slot_w=s8(0.6, tol=0.2), nut_ring=plx(1.0, "bright ring", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.1, 0.5], bevel=0.15),
            dict(cyl=[4.2, 0.7], bevel=0.1),
            dict(box=[8, 0.6, 1], at=[0, 0, 0.3], cut=True),
        ],
        c="photo",
        src="PLXP",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#cfcfd1",
    finish="bright",
    refs=[("TP", "slotted screw in a bright ring"), ("S8", "circle"), ("PP", "top and side screw")],
    build=["Bright ring with a slotted screw in it."],
)
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=s8(14.0), h=s8(51.0, "length along the arm")),
    dims=dict(front_dia=s8(12.1), rear_dia=s8(9.8)),
    profile=dict(
        kind="revolve",
        base="rear end; runs along the arm",
        rz=[[0, 0], [4.9, 0], [7.0, 1.0], [7.0, 41.5], [6.05, 50.5], [5.45, 51.0], [4.75, 51.0], [0, 51.0]],
        c="drw",
        src="S8",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#1c1c1e",
    finish="satin black, also on the silver version",
    refs=[("S8", "outline from above"), ("TP", "body from above"), ("PP", "taper toward the tube")],
    build=["Revolve the profile and lay it along the arm."],
)
REST = [
    [-11.9, 7.8],
    [-11.6, 8.6],
    [-10.9, 9.0],
    [-4.5, 9.0],
    [-3.3, 8.3],
    [-1.5, 7.98],
    [0.3, 8.3],
    [1.5, 9.0],
    [2.6, 10.4],
    [3.3, 12.2],
    [3.5, 13.6],
    [3.5, 24.7],
    [3.75, 25.4],
    [4.3, 25.9],
    [4.9, 26.0],
    [5.5, 25.85],
    [6.05, 25.3],
    [6.3, 24.6],
    [6.3, -3.3],
    [2.4, -3.3],
    [2.2, 2.6],
    [1.2, 4.6],
    [-0.6, 5.4],
    [-5.7, 5.7],
    [-8.4, 6.25],
    [-10.75, 6.65],
    [-11.6, 7.0],
]
CLAMP = (
    [
        [-8.95, 8.4],
        [-8.45, 8.95],
        [-7.6, 8.75],
        [-5.5, 7.25],
        [-4.0, 6.9],
        [-1.8, 6.95],
        [0.2, 6.98],
        [2.6, 6.45],
        [4.6, 5.55],
        [6.7, 4.3],
        [8.2, 2.4],
        [8.95, 0],
        [8.7, -1.7],
        [7.2, -4.3],
        [5.8, -5.5],
        [4.6, -5.4],
        [4.8, -1.3],
    ]
    + [[round(4.9 * math.sin(math.radians(a)), 3), round(4.9 * math.cos(math.radians(a)), 3)] for a in range(90, -96, -15)]
    + [[-4.6, -1.7], [-4.9, -1.2], [-6.0, 1.8], [-7.05, 3.4]]
)
NOSE = (
    [[-10.4, 0], [-10.4, 22.0], [-9.6, 27.5], [-7.9, 33.0]]
    + [
        [round(-0.5 - 7.4 * math.cos(math.radians(a)), 2), round(33.4 + 7.4 * math.sin(math.radians(a)), 2)]
        for a in range(10, 175, 12)
    ]
    + [[7.6, 31.5], [9.0, 27.0], [9.9, 20.0], [9.9, 0]]
)
P.part(
    "rest_housing",
    "Arm rest housing",
    "other",
    dict(w=s8(20.3), d=s8(41.8), h=ph(9.2, "from 91.45 to 100.65; the nose goes 1.6 lower than on the PLX-500", 0.8)),
    dims=dict(nose_w=ph(14.8, "round front end", 1)),
    profile=dict(
        kind="solids",
        base="96.45 above the desk; the point is x 378.0, y 111.0",
        solids=[dict(xy=NOSE, h=9.2, at=[0, 0, -1.6])],
        c="drw",
        src="S8+S9",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    refs=[("S8", "outline"), ("PP", "nose with the clamp on it"), ("FR", "from the front")],
    build=["Rounded nose that carries rest, clamp and lifter."],
)
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(
        w=two(18.2, "from the tip of the left arm to the outside of the prong", 0.3),
        d=s11(7.0, "prong and stem, from y 140.15 to 147.0", 0.2),
        h=s11(29.3, "from 100.66 to 129.96; read lower by 7.04 than on the PLX-500", 0.3),
    ),
    dims=dict(
        prong_w=two(2.8, "the plan gives 3.05", 0.2),
        prong_top_z=UP(s11(129.96)),
        left_arm_top_z=UP(two(112.96, "corner in both pictures", 0.2)),
        left_arm_h=two(2.7, tol=0.3),
        saddle_dia=s8(9.5, "the tube lies in it"),
        stem_w=ph(3.9, "the prong runs straight down to the housing", 1),
        stem_bottom_z=UP(ph(100.66, tol=0.8)),
        turned_deg=two(8.5, "counterclockwise seen from above; 10.4 in the plan", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="107.36 above the desk; the point is x 377.0, y 144.6; pull the front outline 7.0 deep",
        solids=[dict(pts=REST, d=7.0, at=[0, -0.4, 0], round=0.3)],
        c="photo",
        src="PLXP+PLXP",
        tol=0.4,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#1c1c1d",
    finish="satin black",
    detail=[
        "One piece: a short flat arm on the left, a shallow saddle for the tube, a tall thin prong on the right with a rounded top.",
        "Other than on the PLX-500 the prong runs straight down to the housing; the bright screw stands in front of it.",
    ],
    refs=[
        ("PP", "prong, left arm and the tapered stem"),
        ("FR", "left arm from the front, prong"),
        ("TP", "from above"),
        ("S8", "plan"),
        ("S11", "outline from the side"),
    ],
    build=["Pull the front outline 7 mm deep, round the edges .3 mm.", "The prong stands right against the tube."],
)
P.part(
    "arm_clamp",
    "Arm clamp",
    "other",
    dict(
        w=two(18.0, "from the tip of the tab to the right side", 0.3),
        d=s8(2.05, "thickness along the tube"),
        h=two(14.5, "from 111.16 to the tip of the tab at 125.66", 0.4),
    ),
    dims=dict(
        over_tube=two(2.3, "thickness above the tube", 0.2),
        top_z=UP(two(123.7, "on the tube of the PLX-500, lower by 7.04", 0.15)),
        tab_tip_z=UP(two(125.7, tol=0.2)),
        behind_rest=s8(0.1, "it lies against the rear side of the prong", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="the middle of the tube in the rest: x 375.4, y 144.9 (the plate starts 3.3 behind it)",
        solids=[dict(pts=CLAMP, d=2.05, at=[0, 0, 0], round=0.3)],
        c="photo",
        src="PLXP+PLXP",
        tol=0.4,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    motion=dict(kind="swing", axis="along the arm", range_deg=est(100, "swings off the tube to the right", 30)),
    refs=[
        ("PP", "hook over the tube, round hub behind the prong"),
        ("FR", "hook with its tab"),
        ("S8", "plan"),
        ("S11", "hub from the side"),
    ],
    build=[
        "Flat hook 2 mm thick behind the rest: over the tube, a tab that points up on the left, a round hub behind the prong."
    ],
    unknown=["the hinge pin behind the prong"],
)
ARC = (
    lambda rm, hw, a0, a1, n=20: [
        [
            round((rm + hw) * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(-(rm + hw) * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]
    + [
        [
            round(rm * math.sin(math.radians(a1)) + hw * math.sin(math.radians(a1 + 22.5 * k)), 3),
            round(-rm * math.cos(math.radians(a1)) - hw * math.cos(math.radians(a1 + 22.5 * k)), 3),
        ]
        for k in range(1, 8)
    ]
    + [
        [
            round((rm - hw) * math.sin(math.radians(a1 + (a0 - a1) * i / n)), 3),
            round(-(rm - hw) * math.cos(math.radians(a1 + (a0 - a1) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]
    + [
        [
            round(rm * math.sin(math.radians(a0)) + hw * math.sin(math.radians(a0 + 180 + 22.5 * k)), 3),
            round(-rm * math.cos(math.radians(a0)) - hw * math.cos(math.radians(a0 + 180 + 22.5 * k)), 3),
        ]
        for k in range(1, 8)
    ]
)  # a curved bar with round ends
P.part(
    "lifter_bar",
    "Arm lifter",
    "other",
    dict(w=s8(45.0, "from x 341.4 to 386.6", 0.5), d=s8(26.5, tol=0.6), h=s9(7.0, "from 100.66 to 107.65")),
    dims=dict(
        radius=s8(38.0),
        band_w=s8(4.2, "from 28.86 to 33.06 round the pivot; 36.2 to 40.5 in the pictures", 0.3),
        ridge_w=s8(2.2),
        band_top_z=UP(two(105.9, "right end", 0.3)),
        ridge_top_z=UP(s9(107.65)),
        end_right_deg=two(166.4, "degrees from the rear edge, clockwise", 1),
        end_left_deg=s8(249.5, tol=1),
    ),
    profile=dict(
        kind="solids",
        base="104.06 above the desk; the point is the pivot",
        solids=[
            dict(xy=ARC(38.0, 2.1, 169.5, 246.4), h=5.3),
            dict(xy=ARC(38.0, 1.1, 178.0, 246.4), h=7.0, colour="#2f2f31"),
            dict(cyl=[5.3, 6.8], at=[-23.0, 23.1, -4.0]),
            dict(xy=[[-25.6, 21.0], [-21.0, 20.2], [-9.0, 31.0], [-9.0, 36.5], [-14.0, 35.5]], h=3.0, at=[0, 0, -2.5]),
        ],
        c="drw",
        src="S8+S9",
        tol=0.5,
    ),
    look=dict(type="arm_lift"),
    material="plastic with a soft ridge",
    colour="#121213",
    finish="satin black",
    detail=[
        "A curved bar round the pivot with round ends; it runs on under the tube to the right of the rest.",
        "The tube lies on the soft ridge when the arm is lifted.",
    ],
    motion=dict(kind="lift", axis="z", travel_mm=est(8.0, "arm up and down", 3)),
    refs=[
        ("PP", "round right end beside the rest, ridge on the left"),
        ("TP", "curved bar"),
        ("FR", "band with its ridge"),
        ("S9", "heights"),
        ("S8", "named elevation"),
    ],
    build=["Curved band with a narrow ridge on top, one post below."],
    unknown=["where the ridge ends under the tube"],
)
P.part(
    "lifter_block",
    "Block with the lifter screw",
    "other",
    dict(
        w=est(12.4, "the left side is hidden under the tube", 3),
        d=s11(8.85, "from y 120.45 to 129.3"),
        h=s11(2.95, "from 100.66 to 103.61"),
    ),
    dims=dict(
        screw_hole_dia=two(4.9, "dark ring round the screw", 0.4), step_h=s11(1.5, "lower step behind it, from y 112.8 to 120.4")
    ),
    profile=dict(
        kind="solids",
        base="104.06 above the desk; the point is the middle of the screw",
        solids=[
            dict(xy=[[-8.1, -4.35], [3.3, -4.35], [4.0, -1.8], [4.3, 3.5], [4.3, 4.5], [-8.1, 4.5]], h=2.95),
            dict(cyl=[4.9, 3], at=[0, 0, 1.9], cut=True),
            dict(box=[8.0, 7.6, 1.5], at=[-4.1, -8.2, 0]),
        ],
        c="photo",
        src="PLXP+S11",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    refs=[("PP", "block with the screw beside the prong"), ("S11", "heights and depth")],
    build=["Small flat block on the housing with a seat for the screw."],
    unknown=["how far it goes to the left under the tube"],
)
P.part(
    "lifter_screw",
    "Lifter height screw",
    "screw",
    dict(dia=two(3.75, "seen in one picture, height from the side view", 0.3), h=est(1.4, "usual pan head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#8d8d8f",
    finish="bright",
    refs=[("PP", "cross-head screw in its round seat"), ("B11", "close up")],
    build=["Pan head with a cross recess, sunk a little into the block."],
    unknown=["thread"],
)
P.part(
    "base_cover",
    "Cover plate beside the lever",
    "other",
    dict(w=s8(29.0, tol=0.4), d=s8(22.3), h=s9(1.55, "from 94.50 to 96.05")),
    dims=dict(
        outer_dia=s8(79.1, "glint of the edge at 39.6 in the picture"), slot_w=s8(3.02), slot_y0=s8(113.2), slot_y1=s8(127.0)
    ),
    profile=dict(
        kind="solids",
        base="97.9 above the desk; the point is the pivot",
        solids=[
            dict(
                rz=[[0, 0], [36.0, 0], [36.0, -1.5], [39.55, -1.5], [39.55, 1.05], [39.4, 1.4], [39.05, 1.55], [0, 1.55]],
                within=dict(box=[35.0, 43.8, 6], at=[27.5, 38.1, -2]),
            ),
            dict(box=[3.02, 13.8, 6], at=[17.96, 25.1, -2], cut=True),
        ]
        + [
            dict(xy=q, h=0.5, at=[0, 0, 1.55])
            for q in (
                [[21.1, 19.2], [23.2, 19.2], [22.15, 21.75]],
                [[21.05, 22.7], [23.2, 22.7], [23.2, 23.3], [21.05, 23.3]],
                [[21.1, 26.2], [23.2, 26.2], [22.15, 28.7]],
                [[21.05, 28.65], [23.2, 28.65], [23.2, 29.25], [21.05, 29.25]],
            )
        ],
        c="drw",
        src="S8+S9",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    refs=[("PP", "raised plate with the lever slot"), ("S9", "height"), ("TP", "from above")],
    detail=[
        "Two raised marks right of the slot, .5 mm high: an arrow head with a gap to its bar means arm up, an arrow head that touches its bar means arm down."
    ],
    build=[
        "Segment of a disc with the lever slot, the two raised marks beside it.",
        "Its round side is flush with the arm base disc and goes down over it to 92.96; only that edge is rounded, .5 mm.",
    ],
)


# ---- arm tube, lock nut, headshell, cartridge, weight ----------------------------------------------------------------------
def arc(p, a0, a1, r, side, n=9):
    out = []
    for i in range(1, n + 1):
        a = a0 + (a1 - a0) * i / n
        m = math.radians((a + a0) / 2)
        L = 2 * r * math.sin(math.radians(abs(a - a0) / 2))
        out.append((p[0] + L * math.sin(m), p[1] + L * math.cos(m)))
    return out


H1, H2 = 10.7, -30.3
END = (371.5, 264.1)
ZT = lambda v: 117.25 - 0.0215 * v  # height of the arm axis: it falls 1.2 degrees toward the headshell
A0 = arm(29.0, -0.19)
A1 = arm(35.06, -0.19)
P1 = arc(A1, -4.32, H1, 65.4, 1)
B2 = arc((0, 0), H1, H2, 50.0, -1, 14)[-1]
DX, DY = END[0] - P1[-1][0] - B2[0], END[1] - P1[-1][1] - B2[1]
s1, c1, s2, c2 = (f(math.radians(a)) for a in (H1, H2) for f in (math.sin, math.cos))
S2 = (DX * c2 - DY * s2) / (s1 * c2 - c1 * s2)  # length of the long straight piece, so that the last one runs into the nut
L1 = (P1[-1][0] + S2 * s1, P1[-1][1] + S2 * c1)
P2 = arc(L1, H1, H2, 50.0, -1, 14)
TUBE = [A0, A1] + P1 + [L1] + P2 + [END]
along = lambda a, b: (a - QX) * V[0] + (b - QY) * V[1]
TUBE = [[round(a - QX, 3), round(b - QY, 3), round(ZT(along(a, b)) - 117.25, 3)] for a, b in TUBE]
P.part(
    "arm_tube",
    "Arm tube",
    "other",
    dict(
        dia=ph(8.7, "width in six strips across the tube in three solved photos: 8.3 to 9.5; the PLX-500 drawing has 9.5", 0.5),
        h=est(12.0, "its thickness and its fall of 3 mm along the way", 1),
    ),
    dims=dict(
        bend_1_radius=s8(65.4),
        bend_1_deg=s8(15.0),
        bend_2_radius=s8(50.0),
        bend_2_deg=ph(41.0, "directions of both straight pieces", 1.5),
        fall_deg=ph(1.2, "axis at 118.0 beside the weight, 115.4, 114.1 and 113.5 at the nut", 0.3),
        length=round(sum(math.dist(a, b) for a, b in zip(TUBE, TUBE[1:])), 1),
    ),
    profile=dict(
        kind="path",
        dia=8.7,
        path=TUBE,
        base="the pivot at the height of the arm axis, 120.65 above the desk",
        c="photo",
        src="SOLVE+S8",
        tol=0.6,
    ),
    look=dict(type="tonearm"),
    material="metal tube",
    colour="#1c1c1e",
    finish="satin black; chrome on the silver version",
    detail=[
        "The S: straight 6 mm, bend to the right (radius 65.4, 15 degrees), straight about 66 mm, bend to the left (radius 50, 41 degrees), straight about 20 mm.",
        "On its rest the arm falls a little toward the headshell.",
    ],
    refs=[
        ("SOLVE", "both edges in three pictures"),
        ("TP", "from above"),
        ("STP", "chrome version"),
        ("B4", "from above"),
        ("S8", "shape of the S"),
    ],
    build=["Sweep an 8.7 mm circle along the path."],
)
KN = lambda n, z0, z1: dict(
    xy=[
        [round(r * math.cos(math.radians(360 / n * k + a)), 3), round(r * math.sin(math.radians(360 / n * k + a)), 3)]
        for k in range(n)
        for r, a in ((6.45, -2.2), (6.45, 2.2), (6.1, 2.9), (6.1, 6.1))
    ],
    h=round(z1 - z0, 2),
    at=[0, 0, z0],
)
P.part(
    "locking_nut",
    "Headshell lock nut",
    "ring",
    dict(dia=ph(12.9, "knurl", 0.5), h=ph(17.8, "length along the arm", 1)),
    dims=dict(
        body_dia=ph(11.8, tol=0.5),
        knurl_from=ph(2.0, tol=0.8),
        knurl_to=ph(6.6, tol=0.8),
        knurl_rows=photo(4, "AB9", "two pairs of rows with a groove between", 0),
        teeth=est(43, "pitch of about .9 mm in the close up", 5),
        front_ring_dia=ph(11.0, tol=0.5),
        neck_dia=est(8.8, "plug between nut and shell", 0.8),
    ),
    profile=dict(
        kind="solids",
        base="end of the tube; runs toward the shell",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [5.4, 0],
                    [5.95, 0.4],
                    [6.0, 2.0],
                    [6.1, 6.6],
                    [5.9, 6.9],
                    [5.9, 13.6],
                    [5.6, 14.3],
                    [5.0, 14.3],
                    [0, 14.3],
                ]
            )
        ]
        + [KN(43, a, b) for a, b in ((2.1, 3.1), (3.3, 4.2), (4.5, 5.4), (5.6, 6.5))]
        + [
            dict(
                rz=[[0, 14.3], [4.6, 14.3], [4.6, 15.0], [5.3, 15.1], [5.3, 16.1], [4.4, 16.2], [4.4, 17.8], [0, 17.8]],
                colour="#cfcfd1",
                metal=True,
            )
        ],
        c="photo",
        src="SOLVE+AB9",
        tol=0.7,
    ),
    look=dict(type="locking_nut"),
    material="metal",
    colour="#1b1b1d",
    finish="satin black; the plug and its ring next to the shell are bright metal; chrome on the silver version",
    detail=[
        "From the tube: a smooth band, two pairs of coarse knurled rows with a groove between, a smooth body, a thin lip.",
        "Two small bright screws sit under the tube just behind it.",
    ],
    motion=dict(kind="rotate", axis="along the arm", range_deg=est(30, "bayonet lock", 15)),
    refs=[
        ("AB9", "close up"),
        ("PP", "knurl, body and bright rings"),
        ("FR", "from the front"),
        ("B10", "knurling"),
        ("SPP", "chrome version"),
    ],
    build=["Revolve the body, square teeth on the four rows.", "The last 3.5 mm (plug and ring) are bright metal."],
    unknown=["the two small screws under the tube are not built"],
)
slot = lambda x, y0, y1, r, n=6: [
    [round(x + r * math.cos(math.pi * i / n), 3), round(y1 - r + r * math.sin(math.pi * i / n), 3)] for i in range(n + 1)
] + [[round(x - r * math.cos(math.pi * i / n), 3), round(y0 + r - r * math.sin(math.pi * i / n), 3)] for i in range(n + 1)]
PLAN = [
    [-6.7, -43.4],
    [6.7, -43.4],
    [6.7, -19.6],
    [6.85, -17.4],
    [7.8, -15.4],
    [9.2, -13.6],
    [9.9, -12.4],
    [10.1, -11.4],
    [10.1, 4.6],
    [9.7, 5.3],
    [6.0, 6.2],
    [0, 6.7],
    [-6.0, 6.2],
    [-9.7, 5.3],
    [-10.1, 4.6],
    [-10.1, -11.4],
    [-9.9, -12.4],
    [-9.2, -13.6],
    [-7.8, -15.4],
    [-6.85, -17.4],
    [-6.7, -19.6],
]
SKIRT = [
    [-43.4, 0.05],
    [-43.4, -11.6],
    [-41.9, -11.7],
    [-40.9, -11.0],
    [-39.4, -8.8],
    [-36.9, -5.9],
    [-33.3, -3.3],
    [-29.2, -1.6],
    [-25.5, -0.8],
    [-21.5, 0.05],
]
TIP = [
    [6.4, 2.4],
    [9.0, 3.4],
    [13.0, 4.6],
    [17.0, 5.15],
    [22.0, 5.2],
    [25.3, 4.9],
    [27.0, 4.1],
    [28.2, 2.2],
    [27.6, 1.5],
    [26.2, 1.4],
    [25.3, 3.0],
    [22.0, 3.4],
    [17.0, 3.2],
    [13.0, 2.2],
    [9.8, 0.4],
    [7.8, -1.4],
    [6.4, -2.0],
]
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(
        w=ph(20.2, "front plate", 0.5),
        d=ph(50.1, "from the nut to the middle of the bowed front edge", 0.8),
        h=ph(16.9, "from the skirt at 105.4 to the top of the finger lift at 122.3", 0.6),
    ),
    dims=dict(
        plate_t=ph(2.4, "behind; the front part is a wedge", 0.5),
        front_t_rear=photo(5.4, "AB9", "height of the side at the shoulder", 0.6),
        front_t_edge=photo(2.6, "AB9", "height of the front edge", 0.4),
        neck_w=ph(13.4, "close up 12.8, from above 13.2 to 14.6", 0.7),
        top_z=UP(ph(119.5, tol=0.4)),
        front_top_z=UP(ph(116.7, "front edge", 0.4)),
        fold_from=ph(-8.0, "the top falls from here, counted from the middle of the two screws", 1.2),
        fold_deg=ph(11.5, tol=1.5),
        big_hole_dia=photo(7.1, "TP", "three round holes", 0.3),
        small_hole_dia=photo(4.0, "TP", "threaded hole with a countersink", 0.3),
        screw_slot_w=photo(5.2, "AB9", "wide upper part for the screw heads", 0.4),
        screw_slot_through_w=est(2.7, "the thread of 2.5 runs through it", 0.3),
        screw_slot_len=photo(12.7, "AB9", "wide upper part", 0.7),
        screw_pitch=ph(12.8, "the half inch of the standard is 12.7", 0.2),
        skirt_low_z=UP(ph(105.4, "solved photos 105.8, close up 105.1", 0.6)),
        lift_out=ph(27.9, "tip from the middle of the shell", 0.6),
        lift_top_z=UP(ph(122.3, tol=0.5)),
    ),
    profile=dict(
        kind="solids",
        base="underside of the rear plate, 120.5 above the desk; the point is the middle between the two cartridge screws",
        solids=[
            dict(xy=PLAN, h=2.4, within=dict(box=[30, 25.0, 6], at=[0, -31.5, -1])),
            dict(
                pts=[[-19.0, 0], [-15.5, -3.0], [7.0, -3.1], [7.0, -0.6], [-8.0, 2.4], [-19.0, 2.4]],
                d=22,
                turn=90,
                within=dict(xy=PLAN, h=12, at=[0, 0, -6]),
            ),
        ]
        + [dict(pts=SKIRT, d=1.6, turn=90, at=[x, 0, 0]) for x in (-5.9, 5.9)]
        + [dict(box=[13.4, 1.8, 11.6], at=[0, -42.5, -11.6])]
        + [dict(cyl=[7.1, 6], at=[0, v, -1], cut=True) for v in (-18.9, -27.3, -36.8)]
        + [
            dict(cyl=[3.4, 9], at=[0, -11.4, -5], cut=True),
            dict(rz=[[0, 1.3], [1.7, 1.3], [2.5, 2.5], [0, 2.5]], at=[0, -11.4, 0], cut=True),
        ]
        + [dict(xy=slot(x, -7.9, 0.3, 1.35), h=12, at=[0, 0, -7], cut=True) for x in (-6.35, 6.35)]
        + [dict(xy=slot(x, -6.35, 6.35, 2.6), h=6, at=[0, -3.95, -0.35], axis=[0, 0.196, 0.981], cut=True) for x in (-6.35, 6.35)]
        + [
            dict(cyl=[8.2, 9.0], at=[0, -43.6, -3.75], axis=[0, 1, 0], colour="#c9c9cb", metal=True),
            dict(pts=TIP, d=2.8, at=[0, -18.2, 0], round=0.4),
        ],
        c="photo",
        src="SOLVE+AB9",
        tol=0.6,
    ),
    look=dict(type="headshell"),
    material="metal",
    colour="#19191b",
    finish="satin black, all edges softly rounded",
    detail=[
        "A flat narrow rear part; the front part is wider and its top falls by some 11 degrees to a thin bowed front edge.",
        "Two side walls reach down behind in a curve to a hook beside the nut; a wall closes the rear.",
        "Three big round holes in a row show the bright plug and the lead wires; in front of them a threaded hole with a countersink.",
        "Two slots for the cartridge screws, wide above for the heads and narrow below.",
        "The finger lift is a flat curved blade that grows out of the right shoulder and turns down at its end.",
        "The front carries the maker logo: leave it blank.",
    ],
    refs=[
        ("AB9", "every shape close up, 20 px per mm"),
        ("B10", "from above"),
        ("PP", "side wall, fold, lift"),
        ("FR", "front edge and lift"),
        ("TP", "outline and holes"),
    ],
    build=[
        "Pull the rear plan 2.4 mm; the front part is a wedge under the same plan.",
        "Two side walls and a rear wall below the neck.",
        "Cut holes and slots.",
        "Lift from its front outline, 2.8 mm deep.",
        "Round all edges about .5 mm.",
    ],
    unknown=["inside of the shell behind the plug"],
)
P.part(
    "shell_screw",
    "Cartridge screw with nut",
    "screw",
    dict(
        dia=photo(4.6, "AB9", "4.2 close up, 5.0 in the picture from above", 0.5),
        h=ph(11.0, "from the thread end at 107.2 to the head at 118", 0.7),
    ),
    dims=dict(
        head_h=est(1.6, "usual cheese head", 0.4),
        slot_w=photo(0.6, "B10", "slot in the head", 0.2),
        thread_dia=est(2.5, "M2.5, the standard for cartridges", 0.1),
        nut_z=UP(photo(109.4, "AB9", "lower face of the nut; it lies under the ear", 0.7)),
        nut_dia=photo(3.9, "AB9", "round nut", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="lower end of the thread",
        solids=[
            dict(cyl=[2.5, 9.6], bevel=0.2),
            dict(cyl=[4.6, 1.7], at=[0, 0, 9.3], bevel=0.2),
            dict(box=[7, 0.6, 1], at=[0, 0, 10.3], cut=True),
            dict(rz=[[0, 2.2], [1.8, 2.2], [1.95, 2.4], [1.95, 4.25], [0, 4.25]]),
        ],
        c="photo",
        src="SOLVE+B10",
        tol=0.6,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#d2d2d4",
    finish="bright",
    refs=[("B10", "slotted heads in the slots"), ("PP", "heads, thread end and nut below"), ("FR", "both ends")],
    build=["Cylinder head with a slot, thread and nut below."],
)
P.part(
    "cartridge",
    "Cartridge body",
    "other",
    dict(
        w=photo(16.5, "FR", "over the two ears", 0.8),
        d=ph(13.2, "from the rear face to the joint with the stylus block", 0.8),
        h=ph(13.5, "from 100.6 to the shell at 114.1", 0.8),
    ),
    dims=dict(
        body_w=photo(8.6, "AB9", "right side face 4.3 from the middle", 0.6),
        rear_low_z=UP(ph(103.2, tol=0.7)),
        rear_high_z=UP(ph(108.7, tol=0.8)),
        ear_h=photo(2.6, "AB9", "between shell and nut", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="102.4 above the desk; the point is the middle between the two screws",
        solids=[
            dict(pts=[[-13.0, 4.2], [-10.8, 3.6], [-1.4, 1.6], [0.2, 5.3], [-13.0, 9.7]], d=8.6, turn=90),
            dict(pts=[[-9.0, 5.0], [0.0, 4.0], [1.5, 12.5], [1.5, 15.05], [-9.0, 15.05]], d=8.0, turn=90),
            dict(box=[16.5, 5.6, 2.55], r=1.2, at=[0, 0, 12.5]),
        ]
        + [
            dict(cyl=[1.2, 2.2], at=[a, -12.9, b], axis=[0, -1, 0], colour="#c9c9cb", metal=True)
            for a in (-2.2, 2.2)
            for b in (5.7, 8.2)
        ],
        c="photo",
        src="SOLVE+AB9",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#141415",
    finish="satin black",
    detail=[
        "Its lower edge falls by 11 degrees toward the front, its upper edge by 18.",
        "Two ears lie under the shell and take the screws; four pins at the rear.",
        "Fine joints: one near the rear, one at the stylus block.",
    ],
    refs=[("AB9", "side, joints, rear with clips"), ("PP", "side and rear edge"), ("FR", "from the front")],
    build=["Black block with a sloping top, a riser and two ears below the shell."],
    unknown=["shape of the riser between body and ears"],
)
P.part(
    "stylus",
    "Stylus block",
    "other",
    dict(
        w=photo(8.6, "AB9", "as wide as the body at the joint", 0.6),
        d=ph(12.8, "from the joint to the tip", 0.8),
        h=ph(6.7, "from the needle at 97.6 to 104.3", 1.0),
    ),
    dims=dict(
        tip_v=ph(11.4, "tip in front of the middle of the screws", 0.6),
        tip_w=photo(3.6, "AB9", "two points with a notch between", 0.6),
        kink_z=UP(photo(99.8, "AB9", "lowest place of the block", 0.8)),
        needle_z=UP(est(97.6, "the needle itself is not seen; it ends a little below the block", 1)),
    ),
    profile=dict(
        kind="solids",
        base="tip of the needle, 101 above the desk; the point is the middle between the two screws",
        solids=[
            dict(
                pts=[[-1.4, 3.0], [1.3, 2.1], [11.4, 2.0], [11.5, 2.8], [5.3, 4.8], [0.2, 6.7]],
                d=10,
                turn=90,
                within=dict(
                    xy=[
                        [-4.3, -2],
                        [4.3, -2],
                        [4.2, 1.3],
                        [3.3, 5.5],
                        [1.8, 11.6],
                        [0.75, 11.6],
                        [0, 8.8],
                        [-0.75, 11.6],
                        [-1.8, 11.6],
                        [-3.3, 5.5],
                        [-4.2, 1.3],
                        [-4.3, 1.3],
                    ],
                    h=12,
                    at=[0, 0, -1],
                ),
            ),
            dict(path=[[0, 3.5, 2.4], [0, 8.4, 0.5]], dia=0.5, colour="#c8c8ca", metal=True),
            dict(rz=[[0, 0], [0.25, 0.5], [0, 0.5]], at=[0, 8.5, 0], colour="#303033"),
        ],
        c="photo",
        src="SOLVE+AB9",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black",
    detail=[
        "A wedge that narrows and falls toward the front and ends in two points with a notch between them.",
        "A light maker logo about 5 mm wide lies on its slope: leave it blank.",
    ],
    refs=[("AB9", "close up"), ("PP", "wedge"), ("FR", "the same from the front"), ("B10", "tip")],
    build=["Wedge that narrows to the tip, notch in the tip.", "Needle below."],
    unknown=["needle and its holder"],
)
WIRE = lambda x, z: [
    [x, -18.4, z + 0.3],
    [x, -20.6, z + 1.0],
    [x * 0.95, -22.0, z * 0.5 + 6.5],
    [x * 0.8, -24.5, 13.6],
    [x * 0.7, -28.5, 15.2],
    [x * 0.7, -34.0, 14.4],
]
P.part(
    "lead_wires",
    "Four lead wires with clips",
    "cable",
    dict(dia=photo(1.2, "AB9", "coloured wires", 0.2), h=est(10.0, "from the lower clips up to the plug", 2)),
    dims=dict(clip_dia=photo(1.7, "AB9", "bright clip", 0.3), clip_len=photo(5.5, "AB9", "bright clip", 1)),
    profile=dict(
        kind="solids",
        base="as the cartridge",
        solids=[
            q
            for a, b, c in ((2.2, 8.2, "#e8e8e8"), (-2.2, 8.2, "#c0252b"), (2.2, 5.7, "#2356a8"), (-2.2, 5.7, "#2b8a3e"))
            for q in (
                dict(path=[[a, -13.2, b], [a, -18.6, b + 0.3]], dia=1.7, colour="#c9c9cb", metal=True),
                dict(path=WIRE(a, b), dia=1.2, colour=c),
            )
        ],
        c="photo",
        src="AB9",
        tol=1.5,
    ),
    look=dict(type="cable"),
    material="wire, metal clips",
    colour="#c0252b",
    finish="red, white, green and blue",
    detail=["The wires go from the pins up to the plug; red, green and white show through the front round hole."],
    refs=[
        ("AB9", "red above, white in the middle, blue below; green behind"),
        ("FR", "red, green and white through the hole"),
        ("PP", "light loop behind the cartridge"),
        ("B10", "clips through the hole"),
    ],
    build=["Four thin wires from the pins to the plug."],
    unknown=["the pin of the green wire is behind the others"],
)

RIB72 = [
    [round(r * math.cos(math.radians(5 * k + a)), 3), round(r * math.sin(math.radians(5 * k + a)), 3)]
    for k in range(72)
    for r, a in ((15.0, -1.2), (15.0, 1.2), (14.65, 1.6), (14.65, 3.4))
]
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "dial",
    dict(dia=ph(30.0, "the PLX-500 drawing has 30.9", 0.6), h=ph(10.2, "length along the arm", 0.6)),
    dims=dict(
        cone_dia_front=s8(10.6),
        cone_dia_rear=ph(28.2, tol=0.7),
        knurl_from=ph(4.8, tol=0.5),
        knurl_to=ph(10.2, tol=0.5),
        rib_count=est(72, "fine ribs, not counted all round", 12),
    ),
    profile=dict(
        kind="solids",
        base="front end; runs to the rear",
        solids=[
            dict(rz=[[0, 0], [5.3, 0], [14.1, 4.0], [14.6, 4.8], [0, 4.8]]),
            dict(xy=RIB72, h=5.0, at=[0, 0, 4.8]),
            dict(rz=[[0, 9.8], [14.6, 9.8], [14.2, 10.2], [0, 10.2]]),
        ],
        c="photo",
        src="SOLVE+S8",
        tol=0.6,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="plastic",
    colour="#101011",
    finish="satin black, light printing on the cone, ribbed edge",
    printed=["0", "0.5", "1", "1.5", "2", "2.5", "3", "3.5", "a mark every 0.1"],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None),
    refs=[("TP", "cone and ribbed edge"), ("B11", "scale on the cone, 1 on top"), ("FR", "from the front")],
    build=[
        "Revolve the profile, ribs on the edge.",
        "Print the scale on the cone: 0.5 every 45 degrees, clockwise seen from the front; in the pictures 1 is on top.",
    ],
)
P.part(
    "counterweight",
    "Balance weight",
    "other",
    dict(dia=ph(28.0, "width from above and from the front", 0.8), h=ph(19.4, "length along the arm", 0.7)),
    dims=dict(
        side_screw_dia=photo(4.0, "BA", "slotted screw at the upper left seen from behind", 0.6),
        dish_dia=photo(22.4, "BA", "ring on the black rear face", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="front end; runs to the rear",
        solids=[
            dict(rz=[[0, 0], [13.5, 0], [14.0, 0.5], [14.0, 18.6], [13.3, 19.4], [0, 19.4]]),
            dict(
                rz=[[4.6, 19.3], [13.0, 19.3], [13.0, 19.5], [11.4, 19.5], [11.1, 18.4], [4.6, 18.4], [4.6, 19.3]],
                colour="#19191b",
            ),
        ],
        c="photo",
        src="SOLVE",
        tol=0.6,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#c6c6c8",
    finish="polished chrome, rear face black",
    detail=[
        "Plain chrome: other than on the PLX-500 it has no knurled bands.",
        "A slotted screw sits in its side.",
        "The rear end is black and dished.",
    ],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None, travel_mm=est(10, "moves on its thread", 4)),
    refs=[("B11", "plain chrome body"), ("TP", "from above"), ("BA", "black rear face"), ("B7", "from behind")],
    build=["Revolve the profile, rear face black."],
)
P.part(
    "rear_shaft",
    "Weight shaft",
    "other",
    dict(dia=s8(8.8), h=ph(42.4, "from the arm body to its end behind the weight", 0.8)),
    dims=dict(bore=photo(5.0, "BA", "dark hole in its end", 1)),
    profile=dict(
        kind="solids",
        base="rear end of the arm body; runs to the rear",
        solids=[dict(rz=[[0, 0], [4.4, 0], [4.4, 41.6], [4.0, 42.4], [0, 42.4]]), dict(cyl=[5.0, 6], at=[0, 0, 38.4], cut=True)],
        c="photo",
        src="SOLVE+S8",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#1c1c1e",
    finish="satin black with a light line on top",
    refs=[("B11", "dark shaft with a light mark on top"), ("TP", "between body and weight"), ("BA", "hollow end")],
    build=["Revolve the profile and lay it along the arm."],
)
P.part(
    "weight_screw",
    "Side screw of the weight",
    "screw",
    dict(dia=photo(4.0, "BA", "slotted screw", 0.6), h=est(1.0, "nearly flush", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[4.0, 1.0], bevel=0.2), dict(box=[6, 0.6, 0.8], at=[0, 0, 0.6], cut=True)],
        c="photo",
        src="BA",
        tol=0.6,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#9b9b9d",
    finish="bright",
    refs=[("BA", "upper left of the weight seen from behind"), ("B7", "the same")],
    build=["Slotted head, nearly flush in the side of the weight."],
)

P.part(
    "lifter_lever",
    "Arm lifter lever",
    "switch",
    dict(
        dia=s8(5.5, "thick end of the handle", 0.4),
        h=ph(36.6, "from 93.0 in the slot to the tip at 129.6, handle turned up", 1.2),
    ),
    dims=dict(handle_len=ph(19.9, "the PLX-500 drawing gives 20.05", 0.8), tip_dia=s11(3.0), rod_dia=s11(2.4)),
    profile=dict(
        kind="solids",
        base="97.9 above the desk; the point is the middle of the slot",
        solids=[
            dict(
                path=[
                    [0.1, 5.6, -1.5],
                    [0.1, 5.0, 2.5],
                    [-0.5, 1.6, 5.3],
                    [-1.4, -3.4, 8.2],
                    [-1.6, -5.0, 9.4],
                    [-0.9, -5.4, 11.2],
                    [3.7, -4.7, 18.6],
                ],
                dia=2.4,
            ),
            dict(
                rz=[[0, 0], [2.25, 0], [2.75, 3.44], [1.5, 18.4], [1.3, 19.1], [0.75, 19.7], [0, 19.9]],
                at=[3.4, -4.7, 18.1],
                axis=[10.7, 0.8, 17.0],
            ),
        ],
        c="photo",
        src="SOLVE+S11",
        tol=1.2,
    ),
    look=dict(type="cue_lever"),
    material="plastic handle on a bent rod",
    colour="#141415",
    finish="satin black, bright rod",
    detail=[
        "Other than on the PLX-500 the rod bends to the right: the handle points to the right end, not to the player.",
        "Two maker pictures show it turned up, the one from the front and the review show it lower and further to the player.",
    ],
    motion=dict(kind="swing", axis="x", range_deg=est(50, "from arm down to arm up", 15), positions=["up", "down"]),
    refs=[
        ("PP", "rod, bend and handle turned up"),
        ("TP", "from above"),
        ("B11", "handle turned down"),
        ("FR", "from the front"),
    ],
    build=["Bent rod out of the slot, on it a handle that is thickest near the rod and runs out to a small round tip."],
)
P.part(
    "boss_screw",
    "Screw with a spring at the front of the arm rest housing",
    "screw",
    dict(
        dia=ph(8.0, "lowest of the bright rings: 9.4 from the front, 6.8 from the corner", 1.5),
        h=ph(2.6, "from the housing to the bright dome", 0.9),
    ),
    dims=dict(head_dia=ph(3.6, "bright dome", 0.7), ring_count=photo(3, "PP", "bright rings under the dome", 1)),
    profile=dict(
        kind="revolve",
        rz=[
            [0, 0],
            [4.0, 0],
            [4.0, 0.4],
            [3.3, 0.5],
            [3.3, 1.0],
            [2.7, 1.1],
            [2.7, 1.5],
            [1.8, 1.6],
            [1.75, 2.1],
            [1.2, 2.5],
            [0, 2.6],
        ],
        c="photo",
        src="PP+FR",
        tol=1.0,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#c2c2c4",
    finish="bright",
    detail=["A small dome above two or three bright rings that get wider downward: a screw with washers or a spring."],
    refs=[("PP", "dome and rings in front of the rest"), ("FR", "the same"), ("SPP", "the same on the silver unit")],
    build=["Stepped bright cone with a domed screw on top."],
    unknown=["whether the rings are a spring or washers"],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
P.place("case", "body", MX, MY, r2(24.95))
P.place("top_cover", "cover", MX, MY, r2(76.92))
P.place("platter_well", "well", CX, CY, H - 12.0, parent="body")
P.place("belly", "lower", MX, MY, r2(8.78), parent="body")
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot", f"foot_{n}", a, b, r2(0.0), parent="lower")
    P.place("foot_neck", f"foot_{n}.neck", a, b, r2(12.18), parent=f"foot_{n}")
    P.place(
        "foot_pad", f"foot_{n}.pad", a, b, photo(0.3, "B16", "level with the ring or a little above it", 0.4), parent=f"foot_{n}"
    )
for n, a in (("l", 85.25), ("r", 364.74)):
    P.place("hinge_holder", f"hinge_{n}", r2(a), est(1.2, "the wall leans in", 0.6), r2(52.65), face="rear", parent="body")
P.place(
    "unit_label",
    "rear.label",
    photo(28.5, "B7", "middle of the label", 3),
    est(1.2, "on the leaning wall", 0.5),
    photo(56.0, "B7", "middle of the label", 2.5),
    face="rear",
    parent="body",
)
P.put("ac_inlet", "rear.ac_in", (r2(102.2), r2(18.4)), "rear", "Power inlet", face="rear", face_y=35.0, manual_ref="AC")
P.place(
    "audio_cable",
    "audio_cable",
    est(250.0, "the pictures show only that it comes from below the middle", 60),
    est(52.0, "behind the tray", 20),
    0,
    parent="lower",
)

# ---- placement: deck -----------------------------------------------------------------------------------------------------
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=81.78,
    rim=dict(
        bottom_r=166.0,
        bottom_h=1.0,
        lip_r=164.53,
        cone_bottom_h=3.05,
        cone_top_r=150.32,
        cone_top_h=10.79,
        chamfer_top_r=147.46,
        top_h=12.9,
    ),
    strobe=dict(
        rows=[
            dict(r_top_view=r, count=n, dot_mm=b, first_deg=a, reads=t)
            for (r, n, a, b, _), t in zip(ROWS, ("33 at 50 Hz", "45 at 50 Hz", "33 at 60 Hz", "45 at 60 Hz"))
        ],
        rise_mm=0.4,
        lit="red beside the power knob",
    ),
    slipmat=dict(dia=295.0, top_h=14.3, thickness=2.4, ring_r=136.6, ring_w=2.2, color="#1a1a1b"),
    manual_ref="platter",
)
P.place("slip_mat", "deck.slip_mat", CX, CY, ph(93.68, tol=0.5), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=96.08)
PWX, PWY = ph(27.3, "foot of the sleeve on the top plate, 27.8 in PP and 27.2 in FR; the drawing puts it at 26.4", 0.5), t2(
    280.1, "the photos give 279.6", 0.6
)
P.put(
    "power_sleeve",
    "deck.power",
    (PWX, PWY),
    "deck",
    "POWER knob",
    face_dia=23.6,
    cap_dia=25.0,
    legend="OFF to ON arc and POWER on the knob",
    manual_ref="power",
)
P.place("power_cap", "deck.power.cap", PWX, PWY, H, parent="deck.power")
P.put(
    "strobe_window",
    "deck.strobe_light",
    (PWX, PWY),
    "deck",
    "Strobe light",
    arc=dict(centre=[27.3, 280.1], r=16.0, from_deg=-61, to_deg=29.5),
    manual_ref="strobe",
)
P.place(
    "start_frame",
    "deck.start_frame",
    ph(34.1, "outline of the frame: TP 33.9, PP 34.3, FR 34.1; the drawing puts it at 33.4", 0.5),
    t2(324.1, "the photos give 324.5", 0.6),
    H - 1.4,
)
P.put(
    "start_cap",
    "deck.start_stop",
    (ph(34.1, "corners of the cap in TP, PP and FR; the drawing puts it at 33.6", 0.5), t2(323.8, tol=0.6)),
    "deck",
    "START/STOP",
    cap_text="START/STOP",
    manual_ref="start/stop",
)
P.place("key_frame", "deck.key_frame", t2(84.4, "the photos give 84.7: TP 84.8, PP 84.9, FR 84.5", 0.5), t2(336.0), H - 1.4)
for n, a in ((33, 72.4), (45, 96.4)):
    P.put("speed_key", f"deck.speed_{n}", (t2(a), t2(336.0)), "deck", f"Speed {n}", legend=str(n), manual_ref="speed")
P.place(
    "light_pod",
    "deck.light_pod",
    ph(265.3, "groove round the plate: 265.3 in TP, PP and FR; the drawing puts it at 266.0", 0.5),
    t2(334.0),
    H - 2.0,
)
P.put(
    "stylus_light",
    "deck.stylus_light",
    (ph(258.3, "foot of the post: 258.2 in PP and FR; the drawing puts it at 259.0", 0.5), t2(334.0)),
    "deck",
    "Stylus light",
    raised=True,
    h_up=28.6,
    manual_ref="stylus light",
)
P.put(
    "light_switch",
    "deck.stylus_light_switch",
    (ph(272.5, "seat in TP 272.5, button in PP 272.9 and FR 272.4; the drawing puts it at 273.0", 0.5), t2(334.0)),
    "deck",
    "Stylus light switch",
    manual_ref="stylus light",
)
P.put(
    "pitch_cap",
    "pitch.fader",
    (
        ph(415.3, "slot and cap in three pictures; the MK2 drawing puts it at 412.75 to 415.5", 0.5),
        ph(253.0, "cap in the zero place", 0.4),
    ),
    "pitch",
    "PITCH slider",
    label="PITCH",
    slot=dict(x=415.3, y0=198.0, y1=308.0, w=2.5),
    travel_mm=100.0,
    range="+-8 %",
    orientation="vertical",
    manual_ref="pitch",
)
P.put(
    "zero_light",
    "pitch.zero_light",
    (photo(395.1, "TP", "glowing bar", 0.3), photo(253.2, "TP", "glowing bar", 0.3)),
    "pitch",
    "Zero light",
    light_color="#d8ff2a",
)

# ---- placement: tonearm --------------------------------------------------------------------------------------------------
on = lambda q, i, x, y, zz, tg=s9, **k: P.place(q, i, s8(round(x, 3)), s8(round(y, 3)), tg(round(zz, 2)), **k)
TOP = 94.5  # top of the arm base disc; the PLX-500 has it at 101.54
on("scale_plate", "tonearm.scale_plate", PX, PY, 81.93)
on("height_ring", "tonearm.height_ring.ring", PX, PY, 83.63)
on("arm_base", "tonearm.base", PX, PY, 92.96, parent="tonearm.height_ring.ring")
on("turret", "tonearm.turret", PX, PY, TOP, parent="tonearm.base")
on("antiskate_housing", "tonearm.anti_skating.housing", 417.92, 101.15, 94.46, parent="tonearm.base")
on("antiskate_dial", "tonearm.anti_skating.dial", 417.92, 101.15, 102.66, parent="tonearm.anti_skating.housing")
on("arm_bracket", "tonearm.bracket", QX, QY, 94.1, rot=round(YAW, 2), parent="tonearm.turret")
on("gimbal", "tonearm.gimbal", QX, QY, 105.5, rot=round(YAW, 2), parent="tonearm.bracket")
on("pivot_screw", "tonearm.pivot_screw_top", QX, QY, 135.64, rot=30, parent="tonearm.bracket", face="top")
on("pivot_screw", "tonearm.pivot_screw_side", QX + 17.6 * U[0], QY + 17.6 * U[1], 117.25, axis=U, rot=40, parent="tonearm.gimbal")
FWD, BACK = (V[0], V[1], -0.0215), (-V[0], -V[1], 0.0215)


def ax(q, i, v, d, par):
    x, y = arm(v, -0.19)
    on(q, i, x, y, ZT(v), tg=lambda z: ph(z, "arm axis, falling 1.2 degrees toward the shell", 0.8), axis=d, parent=par)


ax("arm_body", "tonearm.body", -21.07, FWD, "tonearm.gimbal")
on("arm_tube", "tonearm.tube", QX, QY, 117.25, tg=lambda z: ph(z, "arm axis at the pivot", 0.8), parent="tonearm.body")
ax("rear_shaft", "tonearm.rear_shaft", -21.07, BACK, "tonearm.body")
ax("pressure_ring", "tonearm.pressure_ring", -30.0, BACK, "tonearm.counterweight")
ax("counterweight", "tonearm.counterweight", -40.2, BACK, "tonearm.rear_shaft")
x, y = arm(-43.4, -0.19)
P.place(
    "weight_screw",
    "tonearm.weight_screw",
    photo(round(x - V[1] * 0.93 * 13.6, 2), "TP", "left side of the weight, just behind the ring", 1),
    photo(round(y + V[0] * 0.93 * 13.6, 2), "TP", "left side of the weight, just behind the ring", 1),
    est(round(ZT(-43.4) + 0.37 * 13.6, 2), "follows from its place across the round side", 2),
    axis=(-V[1] * 0.93, V[0] * 0.93, 0.37),
    parent="tonearm.counterweight",
)
NUTX = (HS[0], HS[1], -0.019)
P.place("locking_nut", "tonearm.locking_nut.nut", ph(END[0]), ph(END[1]), ph(113.63), axis=NUTX, parent="tonearm.tube")
O = (340.8, 317.05)
os_ = lambda u, v: (O[0] + 0.8634 * u - 0.5045 * v, O[1] + 0.5045 * u + 0.8634 * v)
sh = lambda q, i, u, v, z, **k: P.place(
    q, i, ph(round(os_(u, v)[0], 2), tol=0.5), ph(round(os_(u, v)[1], 2), tol=0.5), ph(z, tol=0.6), **k
)
sh("headshell", "tonearm.headshell.shell", 0, 0, 117.1, rot=round(SHELL, 2), parent="tonearm.locking_nut.nut")
for n, u in (("l", -6.35), ("r", 6.35)):
    sh(
        "shell_screw",
        f"tonearm.shell_screw_{n}",
        u,
        0,
        107.2,
        rot=round(SHELL + 70, 1),
        face="top",
        parent="tonearm.headshell.shell",
    )
sh("cartridge", "tonearm.cartridge", 0, 0, 99.0, rot=round(SHELL, 2), parent="tonearm.headshell.shell")
sh("stylus", "tonearm.stylus", 0, 0, 97.6, rot=round(SHELL, 2), parent="tonearm.cartridge")
sh("lead_wires", "tonearm.lead_wires", 0, 0, 99.0, rot=round(SHELL, 2), parent="tonearm.cartridge")
on("rest_housing", "tonearm.rest_housing", 378.0, 111.0, 93.05, parent="tonearm.base")
on("boss_screw", "tonearm.boss_screw", 377.5, 143.2, 100.65, parent="tonearm.rest_housing", face="top")
on("arm_rest", "tonearm.arm_rest.rest", 377.0, 144.6, 103.96, rot=-8.5, parent="tonearm.rest_housing")
on("arm_clamp", "tonearm.arm_clamp.strap", 374.82, 140.5, 116.69, rot=-8.5, parent="tonearm.arm_rest.rest")
on("lifter_bar", "tonearm.arm_lifter.bar", PX, PY, 100.66, parent="tonearm.base")
on("lifter_block", "tonearm.arm_lifter.block", 378.1, 124.8, 100.66, parent="tonearm.rest_housing")
on("lifter_screw", "tonearm.lifter_screw", 378.1, 124.8, 101.76, parent="tonearm.arm_lifter.block", face="top")
on("lifter_lever", "tonearm.lifter_lever.lever", 395.96, 120.1, TOP, parent="tonearm.base")
on("base_cover", "tonearm.base_cover", PX, PY, TOP, parent="tonearm.base")

# ---- tonearm as the studio reads it --------------------------------------------------------------------------------------
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="S8", **k)
path = [[round(a + QX, 1), round(b + QY, 1)] for a, b, _ in TUBE]
h_ = lambda z: round(z - float(H), 1)
NX, NY = os_(0, 8.7)
LEN = round(math.dist((NX, NY), (QX, QY)), 1)
G(
    "tonearm.arm",
    "Tone arm (S-shaped, static balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.scale_plate",
        "tonearm.base",
        "tonearm.turret",
        "tonearm.bracket",
        "tonearm.gimbal",
        "tonearm.body",
        "tonearm.tube",
        "tonearm.rear_shaft",
    ],
    dia=115.0,
    h=h_(136.2),
    tonearm=dict(
        kind="S-shaped, gimbal bearing, static balance, detachable headshell",
        pivot=dict(x=QX, y=QY),
        effective_length_mm=LEN,
        overhang_mm=16,
        offset_angle_deg=round(math.degrees(math.atan2(-NX + QX, NY - QY)) * -1 + SHELL, 1),
        pivot_to_spindle_mm=dict(measured=round(math.dist((QX, QY), (179, 175)), 1)),
        rest_stylus=dict(x=round(NX, 1), y=round(NY, 1)),
        pivot_to_stylus_line_deg=round(-math.degrees(math.atan2(QX - NX, NY - QY)), 2),
        headshell_axis_deg=round(-SHELL, 2),
        arm_axis_h_mm=h_(117.25),
        top_h_mm=h_(136.2),
        tube_dia_mm=8.7,
        tube_path_rest_xy=dict(points=[[QX, QY]] + path),
        rear_stub=dict(dir_xy=[-V[0], -V[1]], length_mm=63.5, dia_mm=8.8),
        counterweight=dict(
            centre_behind_pivot_mm=49.9,
            dia_mm=28.0,
            length_mm=19.4,
            end_cap=dict(dish_dia=22.4, hole_dia=9.2),
            pressure_ring=dict(dia_mm=30.0, len_mm=10.2, scale="0 to 3.5 g"),
        ),
        gimbal_yoke=dict(
            len_mm=41.8, w_mm=10.0, bottom_h_mm=12.2, yaw_deg=round(YAW, 1), top_h_mm=h_(135.64), centre_offset_xy=[-14.4, -6.7]
        ),
        turret=dict(dia_mm=37.2, h_mm=h_(103.6)),
        base_well=dict(dia_mm=115.0, depth_mm=0, rings_dia_mm=[115.0, 88.0, 79.0, 37.2, 30.0]),
        height_ring=dict(dia_mm=88.0, h_mm=11.1),
        headshell=dict(
            root_xy=[round(q, 1) for q in os_(0, -43.3)],
            plate_len_mm=50.1,
            plate_w_mm=20.2,
            plate_t_mm=2.4,
            nut_dia_mm=11.8,
            nut_len_mm=17.8,
            finger_lift_len_mm=20,
            color="#19191b",
        ),
        arm_rest=dict(x=377.0, y=144.6, h_mm=h_(129.96)),
        arm_lift=dict(x=355.0, y=118.1, dia_mm=5.3, h_mm=h_(107.65)),
    ),
)
wx, wy = arm(-49.9)
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    (s8(round(wx, 1)), s8(round(wy, 1))),
    ["tonearm.counterweight", "tonearm.weight_screw"],
    dia=28.0,
    h=h_(132.3),
    part_of="tonearm.arm",
)
wx, wy = arm(-35.1)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    (s8(round(wx, 1)), s8(round(wy, 1))),
    ["tonearm.pressure_ring"],
    dia=30.0,
    h=h_(133.0),
    part_of="tonearm.arm",
)
wx, wy = os_(0, -18.4)
G(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    (ph(round(wx, 1)), ph(round(wy, 1))),
    [
        "tonearm.headshell.shell",
        "tonearm.shell_screw_l",
        "tonearm.shell_screw_r",
        "tonearm.cartridge",
        "tonearm.stylus",
        "tonearm.lead_wires",
    ],
    w=20.2,
    d=50.1,
    h=h_(122.3),
    rotation_deg=round(-SHELL, 2),
    part_of="tonearm.arm",
)
wx, wy = os_(0, -52)
G(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    (ph(round(wx, 1)), ph(round(wy, 1))),
    ["tonearm.locking_nut.nut"],
    dia=12.9,
    h=h_(120.1),
    part_of="tonearm.arm",
)
G("tonearm.height_ring", "Arm height ring", "arm_height_ring", (PX, PY), ["tonearm.height_ring.ring"], dia=88.0, h=11.1)
G(
    "tonearm.anti_skating",
    "ANTI-SKATING dial",
    "tonearm_dial",
    (s8(417.92), s8(101.15)),
    ["tonearm.anti_skating.dial", "tonearm.anti_skating.housing"],
    dia=19.0,
    h=h_(107.58),
    base_z=h_(102.66),
    legend="ANTI-SKATING, 0 to 7",
)
G(
    "tonearm.lifter_lever",
    "Lifter lever",
    "cue_lever",
    (s8(395.96), s8(120.1)),
    ["tonearm.lifter_lever.lever", "tonearm.base_cover"],
    tip=dict(x=410.1, y=116.4),
    w=18.0,
    d=16.0,
    h=h_(129.6),
)
G(
    "tonearm.arm_lifter",
    "Arm lifter",
    "arm_lift",
    (s8(355.0), s8(118.1)),
    ["tonearm.arm_lifter.bar", "tonearm.lifter_screw"],
    dia=5.3,
    h=h_(107.65),
    curve_r_mm=37.7,
)
G(
    "tonearm.arm_rest",
    "Arm rest",
    "arm_rest",
    (s8(379.0), s8(145.0)),
    ["tonearm.arm_rest.rest", "tonearm.rest_housing"],
    dia=9.0,
    h=h_(129.96),
)
G(
    "tonearm.arm_clamper",
    "Arm clamp",
    "arm_clamp",
    (s8(374.7), s8(140.3)),
    ["tonearm.arm_clamp.strap"],
    w=17.0,
    d=3.2,
    h=h_(123.7),
    part_of="tonearm.arm_rest",
)

# ---- printing ------------------------------------------------------------------------------------------------------------
GREY = "#b9b9ba"


def say(t, x0, y0, x1, y1, src="TP", **k):
    P.print("printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(y1 - y0, 2), color=k.pop("color", GREY), **k)


line = lambda pts, w, **k: P.print(
    "printed_line",
    [
        round(min(p[0] for p in pts) - 0.05, 2),
        round(min(p[1] for p in pts) - 0.05, 2),
        round(max(p[0] for p in pts) + 0.05, 2),
        round(max(p[1] for p in pts) + 0.05, 2),
    ],
    k.pop("src", "TP"),
    points=pts,
    line_mm=w,
    color=k.pop("color", GREY),
    **k,
)
dot = lambda x, y, d, **k: P.print(
    "printed_dots",
    [round(x - d, 2), round(y - d, 2), round(x + d, 2), round(y + d, 2)],
    k.pop("src", "TP"),
    points=[[x, y]],
    dot_mm=d,
    color=GREY,
    **k,
)
for hz, y0, y1, a, b in (("50Hz", 292.3, 294.3, 291.7, 295.2), ("60Hz", 299.4, 301.5, 298.7, 302.1)):
    say(hz, 39.0, y0, 45.0, y1)
    line([[48.0, a], [45.9, a], [45.9, b], [48.0, b]], 0.3)
    dot(50.0, a, 1.1)
    dot(50.0, b, 2.2)
    say("33", 52.3, round(a - 0.95, 2), 54.8, round(a + 0.95, 2))
    say("45", 52.3, round(b - 0.95, 2), 54.8, round(b + 0.95, 2))
P.brand([310.8, 331.0, 343.0, 335.8], "TP", "maker logo and name")
say("RP-2000 MK4", 344.5, 331.2, 377.3, 335.6, note="model name")
line([[310.5, 336.4], [377.3, 336.4]], 0.25, note="line under the name")
say("DIRECT-DRIVE TURNTABLE SYSTEM", 310.6, 337.8, 377.4, 340.2)
line([[407.5, 203.0], [407.5, 303.1]], 0.3, note="scale line, broken at zero by the separate tick")
for k in range(9):
    y = round(203.1 + 12.5 * k, 2)
    line([[401.0, 253.1], [406.9, 253.1]] if k == 4 else [[403.8, y], [407.5, y]], 0.35, note="zero mark" if k == 4 else None)
    if k < 8:
        line([[405.1, round(y + 6.25, 2)], [407.5, round(y + 6.25, 2)]], 0.3)
    if k not in (4, 8):
        say(str(abs(8 - 2 * k)), 400.9, round(y - 1.0, 2), 402.7, round(y + 1.0, 2))
say("+8", 399.0, 302.1, 402.7, 304.1)
say("PITCH", 411.0, 186.7, 420.8, 189.45)
# on the button, the keys, the knob and the mat: level = height above the top face
say("START/STOP", 24.2, 322.2, 43.5, 325.0, level=2.85, color="#101010")
say("33", 65.7, 335.0, 69.2, 337.4, level=2.0, color="#1c1c1c")
say("45", 89.9, 335.0, 93.4, 337.4, level=2.0, color="#1c1c1c")
turned_text = lambda t, r, a0, a1, h, lv, c, src, **k: P.print(
    "printed_arc_text",
    [round(c[0] - r - h, 2), round(c[1] - r - h, 2), round(c[0] + r + h, 2), round(c[1] + r + h, 2)],
    src,
    text=t,
    centre=[float(c[0]), float(c[1])],
    r_mm=r,
    from_deg=a0,
    to_deg=a1,
    size_mm=h,
    level=lv,
    color=k.pop("color", GREY),
    note="letters stand on a circle; degrees from the rear edge, clockwise seen from above",
    **k,
)
PW = (27.3, 280.1)
turned_text("OFF", 9.5, -40, -10, 2.2, 21.3, PW, "TP")
turned_text("ON", 8.8, 103, 127, 2.2, 21.3, PW, "TP")
turned_text("POWER", 9.4, 256, 197, 2.2, 21.3, PW, "TP", reads="from outside")
P.print(
    "printed_line",
    [27.5, 268.6, 38.8, 279.8],
    "TP",
    points=[
        [round(27.3 + 11.3 * math.sin(math.radians(a)), 2), round(280.1 - 11.3 * math.cos(math.radians(a)), 2)]
        for a in range(3, 88, 6)
    ],
    line_mm=0.35,
    level=21.3,
    color=GREY,
    note="arc with an arrow head at each end, from OFF to ON",
)
P.print(
    "printed_arc",
    [41.3, 37.3, 316.7, 312.7],
    "TP",
    centre=[179.0, 175.0],
    r_outer=137.7,
    arcs=[dict(a0=0, a1=360, w0=2.2, w1=2.2)],
    level=14.25,
    color="#a9a9aa",
    note="ring on the slip mat",
)
P.brand([197.9, 168.0, 298.6, 184.0], "TP", "maker logo on the slip mat (it turns with the platter)", level=14.25)
rad = lambda r, a, c=(378.0, 95.0): [
    round(c[0] + r * math.sin(math.radians(a)), 2),
    round(c[1] - r * math.cos(math.radians(a)), 2),
]
AK = (417.92, 101.15)
LV = 25.65
turned_text("ANTI-SKATING", 6.55, -62, 62, 1.7, LV, AK, "B11")
line([rad(6.25, 270, AK), rad(8.1, 270, AK)], 0.25, src="B11", level=LV)
for k in range(1, 29):
    a = 270 - 6.43 * k
    line([rad(6.25 if k % 4 == 0 else 7.0, a, AK), rad(8.1, a, AK)], 0.25, src="B11", level=LV)
for k in range(8):
    turned_text(
        str(k), 4.9, round(270 - 25.7 * k + 6, 1), round(270 - 25.7 * k - 6, 1), 1.4, LV, AK, "B11", reads="upright at 270"
    )

# ---- pictures, cameras, words ----------------------------------------------------------------------------------------------
P.camera_file("TP", "work/cam-tp-up.json", "TP", None)
P.camera_file("PP", "work/cam-pp-up.json", "PP", None)
P.camera_file("FR", "work/cam-fr-up.json", "FR", None)
P.camera_file(
    "BA", "work/cam-ba-up.json", "SBA", "solved on its own from 17 marks; only good to about 1 mm: use it to look, not to measure"
)
P.camera_file(
    "B5",
    "work/cam-b5-up.json",
    "B5",
    "real unit, its feet are screwed out 2.6 mm further than in this packet; good to about 1 mm",
)
P.camera_file(
    "B6",
    "work/cam-b6-up.json",
    "B6",
    "real unit, its feet are screwed out 2.6 mm further than in this packet; good to about 2 mm, the light post is blurred",
)
P.gaps = [
    'The feet can be screwed in and out, and no two sets of pictures show the same height. This packet stands as in the studio photos of the maker: a gap of 5.4 mm between ring and block (read in FR, PP and BA, good to about 0.7 mm). In the drawing, the lowest setting known, the gap is 2.0 mm and everything above the feet stands 3.4 mm lower; in the review photos it is 8 mm and everything stands 2.6 mm higher. Heights quoted as "from .. to .." in the notes of the rear drawing are those of the drawing; placed heights are 3.4 mm larger.',
    "Left controls and stylus light: the photos do not agree with each other to better than 0.5 mm. Measured from the left edge of the case the power knob lies at 26.9, measured from the middle of the platter at 27.6; the packet takes the middle. The photos put platter middle and left edge 178.4 mm apart, the drawing 179.0; the drawing was kept. In the picture from the front right corner (PP) the far left edge of the case lies about 1.2 mm further in than built; from above and from the front it fits within 0.5 mm.",
    "The camera of the picture from behind is weak (test about 1.1 mm); the older solution with the platter dots was wrong by up to 38 px at the power knob and was replaced.",
    "Lifter lever and power lamp stand differently from picture to picture; both states are described.",
    "Vents and round hole in the belly come from one photo at a steep angle.",
    "No picture straight from below was found: the plan of the underside (tray, inlet box, vents, screws, rating label) is an estimate from the rear drawing and one photo of a corner.",
    "The published height of 144 mm: with the arm base turned down the highest place is at about 139.6 mm (136.2 with the feet as drawn, 142.2 with the feet of the review photos); with the base turned up by 6 mm about 145.6. That the base rises by about 6 mm is taken from the sister unit PLX-500, not from this manual.",
    "The pixel drawing of the rear in the MK4 manual puts platter, spindle and power knob 4 to 9 mm higher than four solved photos do. The photos were followed; at the arm both agree.",
    "The arm base (disc, ring, bracket, gimbal, rest, clamp, lifter, lever) was taken from the drawings of the PLX-500 and laid over the MK4 pictures; only its main heights were read again on this unit.",
    "The slider slot lies at x 415.3 in the photos, at 415.5 in the MK2 drawing, while that drawing puts the cap at 412.75: the photos were followed.",
    "Depth of the well under the platter, of the button frames and of the mains inlet are estimates; the review shows the well at an angle only.",
    "Thickness of the slip mat: 1.3 to 3.2 mm in the pictures.",
    "The length of the fixed audio cable is not published; where it leaves the belly is not seen.",
    "The dust cover is an accessory, seen in two maker pictures, and is not in the packet.",
    "The needle and its holder are not seen in any picture.",
    "Thomann, scan.co.uk and zzounds refused automatic reading; their links are kept.",
]
P.brief = dict(
    summary="Direct drive turntable in satin black (also in silver with a black tub), with an S-shaped tonearm, a square START/STOP button, two silver speed keys, a red strobe lamp beside the power knob and a pitch slider with a printed scale.",
    start_from="The PLX-500 packet: same factory family, same platter (set 6.2 lower) and same arm unit (set 7.0 lower). Case, controls, pitch slider, headshell, cartridge and weight are different: take them from here.",
    new_shapes=[
        "Tub that leans in and rolls over into a flat belly, with a separate smooth band and top plate.",
        "Headshell with three round holes, a front that falls to a thin bowed edge and a blade-shaped finger lift.",
        "Square metal START/STOP button that rises toward the player.",
        "Pitch cap with hollow flanks in a plain slot.",
        "Hinge holders: open frame with four screw holes on the rear wall.",
        "Power knob: metal sleeve with a red lamp window behind a clear bulging cover.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above.",
    f"The arm turns about the gimbal: the stylus is about {LEN} mm from the pivot.",
    "START/STOP and the speed keys are pressed; the chosen speed lights.",
    "The pitch slider clicks at zero and the bar beside it lights.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
