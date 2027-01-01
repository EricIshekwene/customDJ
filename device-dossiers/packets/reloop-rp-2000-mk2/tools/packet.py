"""Reloop RP-2000 MK2 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("reloop-rp-2000-mk2", raw=os.environ.get("RAW", "/home/user/raw/reloop-rp-2000-mk2"), kit=KIT)
M = "manual/239855_Reloop_IM.pdf"
P.source("M3", M, page=3, title="RP-2000 MK2 manual rev 1.2 p.3: true-to-scale top view (vector)", tag="drw", tol=0.3)
P.source("M3R", M, page=3, title="RP-2000 MK2 manual rev 1.2 p.3: true-to-scale rear view (vector)", tag="drw", tol=0.3)
P.source("MSPEC", M, page=6, title="RP-2000 MK2 manual: specifications and use")
P.source("UM2", "manual/239856_Reloop_IM.pdf", page=2, title="RP-2000 USB MK2 manual p.2: top and rear view of the USB version")
P.source(
    "PAGE", url="https://www.reloop.com/reloop-rp-2000-mk2", title="Maker product page RP-2000 MK2 (art. 239855)", kind="page"
)
P.source(
    "UPAGE",
    url="https://www.reloop.com/reloop-rp-2000-usb-mk2",
    title="Maker product page RP-2000 USB MK2 (art. 239856)",
    kind="page",
)
for k, n, t in (
    ("HERO", 1, "Studio photo of a real unit, from the front left, 3000 px"),
    ("FRONT", 2, "Studio photo of a real unit, high front view, 3000 px"),
    ("REAR", 3, "Studio photo of a real unit, high rear view, 3000 px"),
    ("TOP", 4, "Studio photo of a real unit, straight from above, 3000 px"),
    ("CORNER", 5, "Studio close-up, front left corner with the keys, 3000 px"),
    ("TEMPOCU", 6, "Studio close-up, tempo slider, 3000 px"),
    ("ARMCU", 7, "Studio close-up, tonearm from above, 3000 px"),
    ("REARCU", 8, "Studio close-up, hinge pocket, power inlet and foot, 3000 px"),
    ("CABLE", 10, "Studio close-up, fixed audio cable with RCA plugs and ground wire, 3000 px"),
):
    P.source(k, f"sonovente_67209_{n}.jpg", title=t)
P.source("UREAR", "thedjhookup_239856_reloop_ba.jpg", title="Maker picture, straight rear view of the USB version, 1800 px")
P.source("USIDE", "thedjhookup_239856_reloop_fr.jpg", title="Maker picture, front view of the USB version, 1800 px")
P.source(
    "ULID", "thedjhookup_239856_reloop_ab5.jpg", title="Maker picture, USB version with the optional dust cover open, 1800 px"
)
P.source("B06", "bonedo_06_Reloop_RP2000MK2_Plattenteller.jpg", title="Test photo, platter from above without mat")
P.source("B07", "bonedo_07_Reloop_RP-2000MK2_Plattenteller_unten.jpg", title="Test photo, platter from below")
P.source("B08", "bonedo_08_Reloop_RP2000MK2_Dorn.jpg", title="Test photo, spindle, bush and motor screws under the platter")
P.source("B11", "bonedo_11_Reloop_RP2000MK2_Lieferumfang.jpg", title="Test photo, unit without platter and the supplied parts")
P.source("B09", "bonedo_09_Reloop_RP2000MK2_Tonarmbasis.jpg", title="Test photo, tonearm base")
P.source("B04", "bonedo_04_Reloop_RP2000MK2_Start_Stopp.jpg", title="Test photo, power knob and START/STOP")
T, R = P.drawing("work/top.json", "M3"), P.drawing("work/rear.json", "M3R")
t = lambda v, how=None, tol=0.3: drw(v, "M3", how, tol)
r = lambda v, how=None, tol=0.3: drw(v, "M3R", how, tol)
tri = lambda v, how="cameras of three 3000 px photos solved on the strobe dots; same point read in two or three of them", tol=0.4: photo(
    v, "FRONT+HERO+REAR", how, tol
)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(450, "PAGE"), pub(352, "PAGE")
WALLY = lambda z: round(0.92 + (66.88 - z) * 0.0713, 2)  # how far the rear wall lies in at a height above the desk
WALLN = (0, -0.9975, -0.0711)
H = r(81.93, "printed top face above the desk; edges seen in the front and rear photo give 82.1")
CX, CY = t(179.0, "platter circles", 0.5), t(175.0, "platter circles", 0.5)
PX, PY, AX = (
    t(377.92, "arm base circles", 0.4),
    t(95.0, "arm base circles", 0.4),
    tri(118.2, "middle of the arm at the pivot: outlines of tube, body and weight laid over four photos", 0.8),
)
ZN = tri(
    114.9, "middle of the lock nut: its three rings laid over four photos", 0.6
)  # the tube falls by 3.3 from the pivot to the nut
FEET = [
    (r(43.34), est(43.34, "the rear view gives x; the same distance from the rear edge fits the photo", 2)),
    (r(406.66), est(43.34, "as the left one", 2)),
    (r(43.34), est(308.66, "as at the rear; the front feet in two photos agree", 2)),
    (r(406.66), est(308.66, "as at the rear", 2)),
]
P.identity = dict(
    brand="Reloop",
    model="RP-2000 MK2",
    maker="Global Distribution GmbH (Reloop)",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2018, "MSPEC", "manual revision of 2018"),
    status="replaced by the RP-2000 MK4",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["black"],
    versions='This packet is the RP-2000 MK2 (art. 239855): fixed phono cable, ground wire and a blank plate at the rear. The RP-2000 USB MK2 (art. 239856) has the same body, but in the place of the blank plate a panel with a PHONO/LINE switch (x 137.7, left of it from behind) and a USB type B socket, no ground wire, a small "USB" beside the model name and "USB Turntable" in the line below.',
)
P.body(
    W,
    D,
    H,
    r(13.48, "under the tray; the case itself ends at 24.96"),
    corner_r=t(3.0, "rounded corners of the top; the photo from above gives 3.1", 0.5),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(144, "PAGE"), weight_kg=pub(6.75, "PAGE", "the manual says 6.83")),
    measured=dict(
        body_bottom_above_desk_mm=r(24.96),
        overall_height_mm=tri(
            137.4, "screw on the arm bracket; the published 144 is not reached with the arm at its lowest height", 0.6
        ),
        width_in_photos_mm=photo(448.4, "FRONT+HERO+REAR+TOP", "against the platter of 332; the drawing has exactly 450", 1.0),
    ),
    feet=dict(
        count=4,
        dia_mm=67.87,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        diameter_mm=67.87,
        shape="round ring on a thinner neck under a round block",
    ),
    engine=dict(
        body_color="#1c1c1d",
        face_color="#1f1f20",
        top_color="#1f1f20",
        legend_color="#c9c9ca",
        legend_dim_color="#8e8e8e",
        top_roughness=0.45,
        top_metalness=0.3,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="steel sheet (the maker says metal)",
        finish="black metallic paint, very fine sparkle, satin",
        color="#1f1f20",
        src="FRONT",
    ),
    dict(part="case", material="ABS (est)", finish="satin black, very fine grain", color="#1c1c1d", src="FRONT"),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright turned edges, black band with raised metal dots",
        color="#b9b9bb",
        src="HERO",
    ),
]
P.specs = dict(
    drive="quartz driven direct drive",
    speeds="33 1/3 and 45 rpm",
    tempo_range_pct="+-8",
    starting_torque="more than 1 kg cm",
    platter_mm=332,
    tonearm="static balance, S-shaped",
    effective_length_mm=230.5,
    overhang_mm=16,
    anti_skating_g="0 to 7",
    cartridge_weight_g="3.5 to 8.5",
    cable="fixed phono cable with RCA plugs and ground wire",
    supply="AC 115/230 V, 50/60 Hz, 13 W, selector under the platter",
    weight_kg=6.75,
)
P.io = [
    dict(panel="rear", what="AC inlet, 2 pins (C8)", count=1),
    dict(panel="below", what="fixed audio cable, 2 RCA plugs, ground wire", count=1),
    dict(panel="below the platter", what="voltage selector 115/230 V", count=1),
]
P.check("width of the top view with the platter drawn as 332.0", 450.0, 450, "M3", 0.1)
P.check("depth of the top view", 352.0, 352, "M3", 0.1)
P.check("platter circle of the top view", 332.0, 332, "M3", 0.1)
P.check("top face above the desk: edge in the front and rear photo against the rear view", 82.12, 81.93, "FRONT+REAR", 0.6)
P.check("pivot to stylus tip in the photos against the published effective length", 229.4, 230.5, "HERO+FRONT", 0.6)
P.check("case width in four photos when the platter is 332, against the published width", 448.4, 450, "TOP+FRONT+HERO", 0.5)
P.check("strobe dots found in the photos: 688 of 689 in rows of 180, 133, 216, 160", 688, 689, "TOP", 0.3)

# ---- case ----------------------------------------------------------------------------------------------------------------
MX, MY = 225.0, 176.0
P.part(
    "case",
    "Case, rim and lower shell",
    "chassis",
    dict(w=W, d=D, h=r(51.97, "from 24.96 to 76.93")),
    dims=dict(
        corner_r=t(3.0, tol=0.8),
        rim_h=r(10.05, "from 66.88 to 76.93"),
        wall_w_top=r(448.17),
        wall_w_bottom=r(443.6, "where the round lower edge begins, 34.9 above the desk", 0.6),
        bottom_radius=r(11.0, tol=1),
        wall_lean_deg=r(4.0, tol=0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                inset=[
                    [round(14.15 - 11 * math.cos(math.radians(a)), 2), round(11 - 11 * math.sin(math.radians(a)), 2)]
                    for a in (90, 80, 70, 60, 50, 40, 30, 20, 11, 4)
                ]
                + [[0.92, 41.92]],
                w=450,
                d=352,
                r=5,
            ),
            dict(inset=[[0.3, 41.9], [0, 42.1], [0.3, 51.5], [0.45, 51.97]], w=450, d=352, r=3),
        ]
        + [dict(box=[47.51, 12, 25.95], at=[x, -175.0 + 2.2, 15.97], cut=True) for x in (-139.74, 139.74)],
        c="drw",
        src="M3R",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1c1c1d",
    finish="satin black, very fine grain",
    detail=[
        "Upper rim 10 mm high, upright; a fine step at 66.9 above the desk, below it the wall leans in and ends in a large round edge.",
        "The rear wall has two hinge pockets that open upward to the step, a blank plate between them and the power inlet below.",
        "The metal top plate lies on the rim like a lid; a dark seam runs round at 76.9.",
    ],
    refs=[("M3R", "outline"), ("FRONT", "front wall, step and round edge"), ("REAR", "pockets"), ("REARCU", "pocket close up")],
    build=["Lower shell: stepped, leaning box.", "Rim box on top, its sides lean in by .3.", "Cut the two hinge pockets."],
    unknown=["wall thickness and ribs inside"],
)
P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(w=r(449.3), d=est(351.3, "the same .35 inside the rim as at the sides", 0.5), h=r(5.0, "edge from 76.93 to 81.93")),
    dims=dict(
        corner_r=t(3.0, "corners", 0.5),
        edge_bevel=r(1.3, "round upper edge; the same light line in the photos", 0.3),
        well_dia=t(335.42, "opening round the platter"),
        well_depth=est(4.0, "the platter runs in a round recess; its floor is seen without the platter in one photo", 2),
    ),
    look=dict(type="plate"),
    material="steel sheet",
    colour="#1f1f20",
    finish="black metallic paint with very fine sparkle",
    refs=[
        ("M3", "outline and every opening"),
        ("FRONT", "folded edge"),
        ("B11", "round recess without the platter"),
        ("TOP", "from above"),
    ],
    build=[
        "Lid 5 mm high with a small round edge.",
        "Cut one opening for every control from assembly.json.",
        "Round recess for the platter.",
    ],
    unknown=["sheet thickness"],
)
P.part(
    "platter_well",
    "Floor of the platter recess",
    "plate",
    dict(dia=t(335.42), h=est(1.0, "sheet", 0.4)),
    dims=dict(
        opening_dia=t(335.42),
        bush_hole_dia=photo(29.0, "B08", "round opening round the bush, against the spindle of 7.2", 3),
        screw_circle_dia=photo(98.0, "B08", "four motor screws", 10),
        groove_dia=photo(105.0, "B08", "fine pressed ring", 10),
        screw_count=4,
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[14.5, 0], [167.7, 0], [167.7, 3.0], [166.9, 3.0], [166.9, 1.0], [14.5, 1.0], [14.5, 0]])]
        + [
            dict(
                cyl=[7.0, 2.6],
                at=[round(49 * math.cos(math.radians(a)), 2), round(49 * math.sin(math.radians(a)), 2), 1.0],
                bevel=0.6,
                colour="#0b0b0c",
            )
            for a in (40, 140, 220, 320)
        ]
        + [
            dict(cyl=[8.0, 8.0], at=[0, 0, 0], colour="#c9b27a", metal=True),
            dict(cyl=[14.0, 3.0], at=[0, 0, 0], colour="#c9b27a", metal=True),
            dict(cyl=[29.0, 0.4], colour="#a9a9aa", metal=True),
        ],
        c="est",
        src="B08+B11",
        tol=3,
    ),
    look=dict(type="plate"),
    material="steel sheet, brass bush",
    colour="#1a1a1b",
    finish="as the top plate",
    detail=[
        "Hidden under the platter: a brass bush with the steel spindle, four black cross-head screws of the motor, a fine pressed ring, some small holes and the voltage selector."
    ],
    refs=[("B08", "bush, screws and pressed ring"), ("B11", "whole recess from above")],
    build=["Flat ring with a low wall.", "Bush and four screw heads."],
    unknown=["depth of the recess", "place of the voltage selector"],
)
P.part(
    "lower_chassis",
    "Lower chassis",
    "chassis",
    dict(
        w=r(428.21, "over the outer sides of the foot blocks"),
        d=est(330.2, "the blocks stand as far in at the front as at the sides", 3),
        h=r(12.0, "from 12.96 to 24.96"),
    ),
    dims=dict(
        block_dia=r(64.88),
        block_bottom_z=r(14.18),
        tray_bottom_z=r(13.48),
        tray_x0=r(54.94),
        tray_x1=r(395.06),
        pad_w=r(17.97),
        pad_h=r(2.99),
        pad_x1=r(139.16),
        pad_x2=r(225.0),
        pad_x3=r(310.84),
    ),
    profile=dict(
        kind="solids",
        base="12.48 above the desk",
        solids=[
            dict(inset=[[2, 1.0], [0, 2.2], [0, 12.6]], w=340.1, d=290, r=20),
            dict(inset=[[0, 11.0], [0, 14.0]], w=404, d=306, r=20),
        ]
        + [
            dict(rz=[[0, 1.7], [32.0, 1.7], [32.44, 2.2], [32.44, 13.6], [0, 13.6]], at=[a, b, 0])
            for a in (-181.66, 181.66)
            for b in (-132.66, 132.66)
        ]
        + [dict(cyl=[17.97, 2.99], at=[x, -127, 0], bevel=0.3) for x in (-85.84, 0, 85.84)]
        + [dict(box=[60, 70, 13], at=[-122.8, -135, 0], cut=True)],
        c="drw",
        src="M3R",
        tol=0.5,
    ),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#19191a",
    finish="fine grain, matt",
    detail=["A flat tray under the case, a round block above each foot, three small round pads near the rear edge."],
    refs=[("M3R", "tray, blocks and pads"), ("UREAR", "the same shaded"), ("REARCU", "block above the foot")],
    build=["Flat tray.", "Four round blocks.", "Three pads."],
    unknown=[
        "plan of the underside: no picture from below was found; tray and pads stand at least 28 in from the rear edge, because the high rear photo does not show them",
        "screws, vents and rating label",
    ],
)
P.part(
    "inlet_box",
    "Box of the power inlet",
    "chassis",
    dict(w=r(46.91), d=est(40.0, "depth not visible", 15), h=r(16.17, "from 8.79 to 24.96")),
    dims=dict(recess_w=r(22.46), recess_h=r(13.18, "from 11.78 to 24.96"), corner_r=r(5.0, tol=0.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[
                    [-23.45, 16.17],
                    [23.45, 16.17],
                    [23.45, 5.0],
                    [22.0, 1.5],
                    [18.5, 0],
                    [-18.5, 0],
                    [-22.0, 1.5],
                    [-23.45, 5.0],
                ],
                d=40,
            ),
            dict(box=[22.46, 12, 14], at=[0, -20.0, 2.99], cut=True),
        ],
        c="drw",
        src="M3R",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#19191a",
    finish="coarser grain than the case",
    refs=[("REARCU", "box with its round corners"), ("M3R", "outline")],
    build=["Box with round lower corners, a recess for the socket at the rear."],
    unknown=["depth"],
)
P.part(
    "ac_inlet",
    "Power inlet, 2 pins (C8)",
    "socket",
    dict(
        w=photo(19.7, "REARCU", "socket face against its recess of 22.46", 0.6),
        hgt=photo(10.7, "REARCU", "socket face", 0.8),
        recess=est(9.0, "standard inlet", 2),
    ),
    dims=dict(
        opening_w=photo(16.6, "REARCU", "dark figure-of-eight", 0.5),
        opening_h=photo(8.8, "REARCU", "dark figure-of-eight", 0.5),
        pin_pitch=photo(8.6, "REARCU", "taken as the scale of this close-up: the pitch of the standard", 0.3),
        pin_dia=est(2.4, "standard", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[19.7, 10.7, 1.2], r=1.0, colour="#161617"),
            dict(box=[8.3, 8.6, 3], at=[-4.1, 0, 0.3], cut=True),
            dict(cyl=[8.6, 3], at=[4.0, 0, 0.3], cut=True),
            dict(box=[8.2, 5.4, 3], at=[0, 0, 0.3], cut=True),
            dict(cyl=[2.4, 1.2], at=[-4.3, 0, 0.2], colour="#d8d8da", metal=True),
            dict(cyl=[2.4, 1.2], at=[4.3, 0, 0.2], colour="#d8d8da", metal=True),
        ],
        c="photo",
        src="REARCU",
        tol=0.5,
    ),
    look=dict(type="socket", style="iec_c8"),
    material="plastic, bright pins",
    colour="#161617",
    finish="satin black",
    standard="iec-60320-c8",
    refs=[("REARCU", "socket close up: the left half is square, the right half round"), ("M3R", "place")],
    build=["Figure-of-eight opening, left half square; two round pins inside."],
)
P.part(
    "hinge_pocket",
    "Hinge pocket",
    "hinge",
    dict(w=r(52.5), hgt=r(28.45, "from 38.43 to 66.88"), protrude=est(0.4, "a flat raised edge", 0.3)),
    dims=dict(
        inner_w=r(47.51),
        inner_h=r(25.95),
        screw_hole_dia=r(2.5),
        screw_pitch_w=r(32.94),
        screw_pitch_h=r(12.38),
        slot_w=r(11.03),
        depth=est(3.0, "shadow in the close-up", 1),
    ),
    profile=dict(
        kind="solids",
        base="rear wall; the point is the middle of the pocket",
        solids=[
            dict(
                xy=[[-26.25, -14.2], [26.25, -14.2], [26.25, 14.2], [-26.25, 14.2]],
                holes=[[[-23.75, -14.0], [23.75, -14.0], [23.75, 11.7], [-23.75, 11.7]]],
                h=0.4,
            ),
            dict(box=[47.4, 25.7, 1.0], at=[0, -1.2, -2.6]),
            dict(box=[26.0, 25.4, 2.2], at=[0, -1.2, -1.9]),
        ]
        + [dict(box=[8.0, 8.6, 2.25], at=[sx * 16.9, y, -1.9]) for sx in (-1, 1) for y in (-9.6, 2.8)]
        + [dict(cyl=[2.5, 4], at=[sx * 16.47, y, -2.0], cut=True) for sx in (-1, 1) for y in (-10.1, 2.25)]
        + [dict(cyl=[2.5, 0.2], at=[sx * 16.47, y, -1.9], colour="#050505") for sx in (-1, 1) for y in (-10.1, 2.25)],
        c="drw",
        src="M3R+REARCU",
        tol=0.5,
    ),
    look=dict(type="hinge"),
    material="as the case",
    colour="#1a1a1b",
    finish="satin black",
    detail=[
        "A shallow pocket, open to the step above it; four bosses with a screw hole each, slots between them.",
        "Below each pocket two flat grooves 11 mm wide run down over the round edge of the case.",
    ],
    refs=[("REARCU", "left pocket close up"), ("M3R", "outline"), ("REAR", "both pockets")],
    build=["Frame, floor, middle field, four bosses with holes."],
)
P.part(
    "wall_groove",
    "Groove below the hinge pocket",
    "other",
    dict(w=r(11.03), hgt=r(13.47, "from 24.96 to 38.43"), protrude=est(0.2, "shallow", 0.3)),
    profile=dict(kind="solids", solids=[dict(box=[11.03, 7.4, 0.5])], c="drw", src="M3R", tol=0.5),
    look=dict(type="other"),
    material="as the case",
    colour="#121213",
    finish="satin black",
    refs=[("REARCU", "two grooves below the pocket"), ("M3R", "outline")],
    build=[
        "A flat dark strip on the straight part of the wall; in the real case it is a groove about 1 mm deep that runs on over the round edge."
    ],
    unknown=["depth"],
)
P.part(
    "blank_plate",
    "Blank plate",
    "plate",
    dict(w=r(45.91), d=r(20.96), h=est(0.5, "nearly flush", 0.4)),
    dims=dict(corner_r=r(9.0, "both lower corners", 1.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-22.95, -10.48],
                    [22.95, -10.48],
                    [22.95, 1.5],
                    [22.0, 5.8],
                    [19.2, 9.0],
                    [14.0, 10.48],
                    [-14.0, 10.48],
                    [-19.2, 9.0],
                    [-22.0, 5.8],
                    [-22.95, 1.5],
                ],
                h=0.55,
            ),
            dict(
                xy=[
                    [-23.4, -10.48],
                    [23.4, -10.48],
                    [23.4, 1.6],
                    [22.4, 6.0],
                    [19.5, 9.35],
                    [14.1, 10.95],
                    [-14.1, 10.95],
                    [-19.5, 9.35],
                    [-22.4, 6.0],
                    [-23.4, 1.6],
                ],
                h=0.35,
                colour="#040404",
            ),
        ],
        c="drw",
        src="M3R",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#151516",
    finish="smoother and darker than the case",
    detail=["On the USB version this field holds the PHONO/LINE switch and the USB socket."],
    refs=[
        ("REAR", "plate from behind, x 113.8 to 159.7 and 48.2 to 67.8 above the desk when read with the solved camera"),
        ("M3R", "outline"),
        ("UREAR", "the USB version"),
    ],
    build=["Flat plate with round lower corners."],
)
P.part(
    "serial_label",
    "Serial number label",
    "other",
    dict(w=photo(36.5, "REAR", "solved camera", 0.8), d=photo(8.0, "REAR", "solved camera", 1.0), h=est(0.1, "paper", 0.05)),
    look=dict(type="label"),
    material="white paper label",
    colour="#ececec",
    finish="matt",
    detail=["A number in black letters 4 mm high; leave it neutral."],
    refs=[("REAR", "white label at the right end from behind"), ("REARCU", "the wall it sticks on")],
    build=["Thin white plate."],
)
P.part(
    "foot_neck",
    "Foot, neck",
    "foot",
    dict(dia=r(45.91), h=r(2.0, "from 12.18 to 14.18")),
    look=dict(type="foot"),
    material="plastic",
    colour="#101011",
    finish="black",
    refs=[("M3R", "neck"), ("REARCU", "neck between ring and block")],
    build=["Short cylinder."],
)
P.part(
    "foot",
    "Foot ring",
    "foot",
    dict(dia=r(67.87, "the photos give about 65", 1.5), h=r(12.18)),
    dims=dict(edge_dia=r(66.88), groove_z=r(10.4, "fine dark line")),
    profile=dict(
        kind="revolve",
        rz=[
            [0, 0],
            [31.5, 0],
            [33.44, 2.0],
            [33.44, 2.6],
            [33.93, 2.9],
            [33.93, 9.8],
            [33.6, 10.1],
            [33.44, 10.15],
            [33.44, 10.6],
            [33.7, 10.75],
            [33.2, 11.6],
            [31.8, 12.18],
            [0, 12.18],
        ],
        c="drw",
        src="M3R",
        tol=0.4,
    ),
    look=dict(type="foot"),
    material="plastic with a rubber sole (est)",
    colour="#1b1b1c",
    finish="satin black",
    refs=[("M3R", "ring with two bevels"), ("REARCU", "close up"), ("FRONT", "upper bevel and dark groove")],
    build=["Revolve the profile."],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
Z0 = 82.4  # lower edge of the platter
CONE = lambda q: 86.20 - Z0 + (162.13 - q) * math.tan(math.radians(29.92))
ROWS = [
    (152.148, 180, 0.0, 2.5, 2.05),
    (155.475, 133, 0.434, 3.3, 2.85),
    (158.804, 216, 0.0, 2.5, 2.05),
    (162.132, 160, 0.0, 3.3, 2.85),
]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=pub(332, "PAGE"), h=tri(12.5, "from 82.4 to 94.9", 0.4)),
    dims=dict(
        cone_angle_deg=tri(29.92, "fitted on 1,900 dots in three photos", 0.1),
        cone_top_dia=t(301.3),
        top_dia=t(295.0),
        lip_in_dia=t(328.1),
        dot_rows=4,
        dot_rise=est(0.4, "shadow beside the dots", 0.15),
        dot_small_dia_base=t(2.5),
        dot_big_dia_base=t(3.3),
        dot_small_dia_top=photo(2.05, "TOP", "bright area", 0.2),
        dot_big_dia_top=photo(2.85, "TOP", "bright area", 0.2),
        outer_row_top_z=tri(86.55, "fitted on the dots", 0.1),
        round_hole_dia=photo(26.5, "B06", "two holes in the plate", 1.5),
        square_hole_w=photo(43, "B06", "two openings", 3),
        square_hole_d=photo(28, "B06", "two openings", 3),
    ),
    profile=dict(
        kind="solids",
        base="82.4 above the desk",
        solids=[
            dict(
                rz=[
                    [0, 1.5],
                    [150.0, 1.5],
                    [150.0, 0],
                    [165.6, 0],
                    [166.0, 0.3],
                    [166.0, 2.3],
                    [165.4, 2.7],
                    [164.05, 2.7],
                    [150.65, round(CONE(150.65), 2)],
                    [150.65, 10.9],
                    [150.2, 11.2],
                    [147.5, 12.5],
                    [0, 12.5],
                ]
            ),
            dict(
                rz=[
                    [150.7, round(CONE(150.7) - 0.3, 2)],
                    [163.95, round(CONE(163.95) - 0.3, 2)],
                    [163.95, round(CONE(163.95) + 0.02, 2)],
                    [150.7, round(CONE(150.7) + 0.02, 2)],
                ],
                colour="#0f0f10",
            ),
        ],
        dots=[
            dict(r=q, z=round(CONE(q), 3), count=n, first_deg=ph, dia=b, top_dia=tt, rise=0.4, lean_deg=29.92)
            for q, n, ph, b, tt in ROWS
        ],
        c="drw",
        src="M3+HERO+FRONT+REAR",
        tol=0.3,
    ),
    look=dict(type="turntable_platter", dot_color="#dcdcde"),
    material="die-cast aluminium",
    colour="#b9b9bb",
    finish="bright turned lip and shoulder; the cone between them satin black with raised bright dots; the top under the mat is black",
    detail=[
        "Four rows of dots from the spindle outward: 180 small, 133 big, 216 small, 160 big. Small dots stand for 33, big ones for 45; the two inner rows are for 50 Hz mains, the two outer ones for 60 Hz.",
        "In the black plate under the mat are two round holes 77 from the spindle and two openings with bent sides 113 from it (the voltage selector is reached through them).",
        "Below it is bare cast metal with a hub, an inner ring and radial ribs.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45]),
    refs=[
        ("M3", "689 dots from above"),
        ("TOP", "every dot found again"),
        ("HERO", "dots, lip and shoulder close up"),
        ("B06", "plate without the mat"),
        ("B07", "from below"),
    ],
    build=["Revolve the profile.", "Paint the cone black.", "Add the 689 studs from dots."],
    unknown=["the exact step under the mat"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=t(295.0), h=est(1.6, "usual felt; its edge in the photos fits", 0.5)),
    dims=dict(ring_out_dia=t(275.8), ring_in_dia=t(271.4), hole_dia=est(7.4, "fits the spindle", 0.3)),
    look=dict(type="platter"),
    material="felt",
    colour="#232324",
    finish="woven felt, black, light grey ring",
    refs=[("TOP", "mat with its ring"), ("M3", "circles")],
    build=["Flat felt disc."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=photo(7.2, "FRONT", "standard pin of 7.2; the photo agrees", 0.2), h=tri(12.4, "tip at 108.9 above the desk", 0.5)),
    profile=dict(
        kind="revolve",
        base="top of the slip mat",
        rz=[[0, 0], [3.6, 0], [3.6, 7.0], [3.2, 7.6], [1.1, 11.6], [0.6, 12.2], [0, 12.4]],
        c="photo",
        src="FRONT+HERO",
        tol=0.4,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c8c8ca",
    finish="polished",
    refs=[("FRONT", "cone and pin"), ("B08", "close up"), ("UREAR", "from the side")],
    build=["Revolve the profile."],
)

# ---- power, start and speed ----------------------------------------------------------------------------------------------
WINDOW = lambda r0, r1, a0=29.5, a1=114.0: [
    [
        round(q * math.sin(math.radians(a0 + (a1 - a0) * (k if q == r1 else 14 - k) / 14)), 3),
        round(-q * math.cos(math.radians(a0 + (a1 - a0) * (k if q == r1 else 14 - k) / 14)), 3),
    ]
    for q in (r1, r0)
    for k in range(15)
]  # degrees from the rear, clockwise seen from above
P.part(
    "power_sleeve",
    "POWER knob, metal sleeve",
    "knob",
    dict(dia=t(30.9), h=tri(21.6, "rim at 103.5 above the desk", 0.3)),
    dims=dict(
        top_dia=t(29.2),
        inner_dia=t(25.4, tol=0.6),
        opening_dia=t(31.4, "dark gap in the photo"),
        notch_x=tri(16.45, "both ends of the cut on the left side", 0.2),
        notch_z=tri(99.9, "floor of the cut", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[12.75, 0], [15.45, 0], [15.3, 20.9], [14.6, 21.6], [14.1, 21.6], [12.75, 21.2], [12.75, 0]]),
            dict(box=[10, 40, 10], at=[-14.95, 0, 18.0], cut=True),
            dict(xy=WINDOW(11.0, 17.0), h=16.6, at=[0, 0, -1.0], cut=True),
        ],
        c="drw",
        src="M3+FRONT+HERO",
        tol=0.4,
    ),
    look=dict(type="power_switch_knob", style="sleeve"),
    material="aluminium",
    colour="#bcbcbe",
    finish="satin turned",
    detail=[
        "Fixed sleeve. On the left a straight cut 3.6 mm deep lets a finger reach the ribbed cap.",
        "On the side toward the platter an opening from 29.5 to 114 degrees shows the strobe lamp.",
    ],
    refs=[("CORNER", "close up"), ("FRONT", "cut on the left"), ("REAR", "lamp opening"), ("M3", "circles")],
    build=["Turned sleeve.", "Cut the flat at the left and the lamp opening."],
)
P.part(
    "power_cap",
    "POWER knob, cap",
    "knob",
    dict(dia=t(24.8), h=tri(21.6, "face at 103.5", 0.3)),
    dims=dict(face_dia=t(23.6), ribs=est(90, "fine ribs, not counted all round", 15)),
    profile=dict(kind="revolve", rz=[[0, 0], [12.4, 0], [12.4, 20.9], [11.8, 21.6], [0, 21.6]], c="drw", src="M3", tol=0.4),
    look=dict(type="power_switch_knob", style="flat_cap"),
    material="plastic",
    colour="#1b1b1c",
    finish="satin black, ribbed edge, light printing",
    printed=["OFF", "ON", "POWER", "arc with two arrow heads"],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=photo(
            57,
            "CORNER+FRONT+HERO",
            "the printing stands as drawn in the close-up (off) and about 57 degrees further clockwise in two other photos and in the lit maker picture (on)",
            8,
        ),
        positions=["OFF", "ON"],
    ),
    refs=[("CORNER", "face and ribs"), ("M3", "printing")],
    build=["Cylinder with fine ribs and a small bevel."],
)
P.part(
    "strobe_window",
    "Strobe light",
    "lamp",
    dict(w=t(8.0, tol=1), d=t(20.0, tol=2), h=tri(15.6, "top edge of the opening at 97.5", 0.3)),
    dims=dict(cover_r=est(14.6, "just inside the sleeve", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=WINDOW(12.75, 14.6, 30, 113.5), h=15.5, colour="#ff3b30", glow=1.0)],
        c="photo",
        src="REAR+FRONT",
        tol=0.8,
    ),
    look=dict(type="lamp", style="strobe"),
    light=dict(colour="#ff3b30", where="lights the dots when the unit is on"),
    material="clear cover",
    colour="#e8e8e8",
    finish="clear; white when it is off, red when it is on",
    refs=[("REAR", "white window toward the platter"), ("FRONT", "white field beside the sleeve"), ("CORNER", "close up")],
    build=["Bent window in the opening of the sleeve."],
    detail=["Lit red in the maker picture from above and in a user photo; white when it is off."],
)
P.part(
    "start_frame",
    "Frame of the START/STOP key",
    "bezel",
    dict(w=t(43.1), d=t(33.1), h=est(3.0, "depth of the seat", 1)),
    dims=dict(opening_w=t(43.1), opening_d=t(33.1), step_w=t(41.78), step_d=t(31.78), key_hole_w=t(39.53), key_hole_d=t(29.49)),
    profile=dict(
        kind="solids",
        base="2.6 below the top face",
        solids=[
            dict(
                xy=[[-21.4, -16.4], [21.4, -16.4], [21.4, 16.4], [-21.4, 16.4]],
                holes=[[[-20.0, -14.95], [20.0, -14.95], [20.0, 14.95], [-20.0, 14.95]]],
                h=1.9,
            ),
            dict(
                xy=[[-20.89, -15.89], [20.89, -15.89], [20.89, 15.89], [-20.89, 15.89]],
                holes=[[[-20.0, -14.95], [20.0, -14.95], [20.0, 14.95], [-20.0, 14.95]]],
                h=2.6,
            ),
            dict(box=[41, 31, 0.3], colour="#050505"),
        ],
        c="drw",
        src="M3",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#101011",
    finish="satin black",
    detail=["A black frame with a step lies in the opening; its top is level with the top plate."],
    refs=[("CORNER", "frame and gap"), ("M3", "three outlines"), ("B04", "at an angle")],
    build=["Frame with a step round the key."],
    unknown=["depth"],
)
P.part(
    "start_cap",
    "START/STOP key",
    "button",
    dict(
        w=t(39.5, "the photos give 39.0", 0.4),
        d=t(29.5, "the photos give 29.2", 0.3),
        h=tri(2.9, "three corners at 84.65 to 84.96 above the desk", 0.2),
    ),
    dims=dict(side_below_face=est(1.8, "the side goes down into the frame", 0.7)),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -1.8], [0, 2.6], [0.3, 2.9]], w=39.4, d=29.4, r=0.5)],
        c="photo",
        src="FRONT+HERO",
        tol=0.3,
    ),
    look=dict(type="button", style="flat"),
    material="metal",
    colour="#c9c9cb",
    finish="fine satin silver, sharp edges, dark printing",
    printed=["START/STOP"],
    motion=dict(kind="press", travel_mm=est(1.0, "short key travel", 0.5)),
    refs=[("CORNER", "key close up"), ("FRONT", "height"), ("M3", "outline")],
    build=["Flat block, edges broken .3 mm."],
)
P.part(
    "key_frame",
    "Frame of the speed keys",
    "bezel",
    dict(w=t(49.1), d=t(9.6), h=est(2.2, "depth of the seat", 0.8)),
    dims=dict(opening_w=t(49.1), opening_d=t(9.6), step_w=t(47.69), step_d=t(8.19), key_pitch=t(24.0)),
    profile=dict(
        kind="solids",
        base="2.0 below the top face",
        solids=[
            dict(
                xy=[[-24.4, -4.65], [24.4, -4.65], [24.4, 4.65], [-24.4, 4.65]],
                holes=[
                    [[-23.3, -3.5], [-0.7, -3.5], [-0.7, 3.5], [-23.3, 3.5]],
                    [[0.7, -3.5], [23.3, -3.5], [23.3, 3.5], [0.7, 3.5]],
                ],
                h=1.4,
            ),
            dict(
                xy=[[-23.84, -4.09], [23.84, -4.09], [23.84, 4.09], [-23.84, 4.09]],
                holes=[
                    [[-23.3, -3.5], [-0.7, -3.5], [-0.7, 3.5], [-23.3, 3.5]],
                    [[0.7, -3.5], [23.3, -3.5], [23.3, 3.5], [0.7, 3.5]],
                ],
                h=2.0,
            ),
            dict(box=[47.6, 8, 0.3], colour="#050505"),
        ],
        c="drw",
        src="M3",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#101011",
    finish="satin black",
    refs=[("CORNER", "frame"), ("M3", "outlines")],
    build=["Frame with a bar between both keys."],
    unknown=["depth"],
)
P.part(
    "speed_key",
    "Speed key",
    "button",
    dict(w=t(22.18), d=t(6.68), h=tri(1.3, "four corners at 83.15 to 83.42 above the desk", 0.2)),
    dims=dict(
        top_w=t(21.6, "corners in two photos", 0.4),
        top_d=t(6.0, tol=0.5),
        window_w=t(4.0),
        window_d=t(1.5),
        window_x=t(7.25, "middle of the window from the middle of the key"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -1.4], [0, 0.95], [0.3, 1.3]], w=22.0, d=6.55, r=0.3),
            dict(box=[4.0, 1.5, 0.06], at=[7.25, 0, 1.28], colour="#5a5a5c"),
        ],
        c="drw",
        src="M3+HERO+REAR",
        tol=0.3,
    ),
    look=dict(type="button", style="flat", window="bar"),
    light=dict(colour="#ff2a2a", where="bar window at the right end lights for the chosen speed"),
    material="metal",
    colour="#c9c9cb",
    finish="fine satin silver, dark printing",
    motion=dict(kind="press", travel_mm=est(0.8, "short key travel", 0.4)),
    refs=[("CORNER", "both keys close up"), ("M3", "outlines and windows")],
    build=["Flat block with a small window, numbers printed."],
    unknown=["colour of the light: every sharp picture shows the unit switched off"],
)

# ---- target light --------------------------------------------------------------------------------------------------------
pill = lambda q, x=7.0, n=12: [
    [round(x + q * math.cos(a), 3), round(q * math.sin(a), 3)] for a in [math.pi * (i / n - 0.5) for i in range(n + 1)]
] + [[round(-x - q * math.cos(a), 3), round(-q * math.sin(a), 3)] for a in [math.pi * (i / n - 0.5) for i in range(n + 1)]]
ring = lambda x, q, n=36: [
    [round(x + q * math.cos(2 * math.pi * i / n), 3), round(q * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]
P.part(
    "light_pod",
    "Plate of the target light",
    "bezel",
    dict(w=t(28.3), d=t(14.3), h=est(2.0, "usual inlay", 0.8)),
    dims=dict(
        opening_w=t(28.3),
        opening_d=t(14.3),
        opening_corner_r=t(7.15),
        seat_dia=t(9.5),
        lamp_hole_dia=t(11.4, "dark gap round the lamp", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="2.0 below the top face",
        solids=[dict(xy=pill(6.85), holes=[ring(-7, 5.75), ring(7, 4.75)], h=2.0), dict(xy=pill(6.8), h=0.3, colour="#0a0a0b")],
        c="drw",
        src="M3",
        tol=0.3,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#1d1d1e",
    finish="satin black, level with the top plate, fine dark gap round it",
    refs=[("M3", "outline and circles"), ("FRONT", "pill with its gap"), ("ARMCU", "from above")],
    build=["Pill-shaped plate with two round holes."],
    unknown=["depth"],
)
P.part(
    "stylus_light",
    "Target light, pop-up",
    "lamp",
    dict(
        dia=t(11.0, "the photos give 10.4 at the top", 0.4),
        h=tri(14.4, "top at 96.3 above the desk, as it stands in every studio photo", 0.4),
    ),
    dims=dict(flutes=photo(12, "ARMCU", "bright and dark sectors on the turned top", 3)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(rz=[[0, -1.5], [5.4, -1.5], [5.4, 13.7], [5.05, 14.3], [0, 14.4]]),
            dict(box=[3.0, 2.0, 5.0], at=[0, -5.0, 7.6], cut=True),
            dict(box=[2.6, 0.4, 4.4], at=[0, -3.9, 7.9], colour="#ffd9a0", glow=0.8),
        ],
        c="photo",
        src="FRONT+HERO",
        tol=0.5,
    ),
    look=dict(type="target_light"),
    light=dict(
        colour="#ffb75a", where="shines toward the record when it is raised: warm amber spot on the dots in the maker picture"
    ),
    material="aluminium",
    colour="#cfcfd1",
    finish="polished, turned top",
    motion=dict(kind="lift", axis="z", travel_mm=est(14, "it springs up when the small button beside it is pressed", 6)),
    refs=[
        ("FRONT", "raised lamp"),
        ("HERO", "the same"),
        ("UREAR", "lamp opening toward the platter, from behind"),
        ("ARMCU", "top"),
    ],
    build=["Polished cylinder with an opening for the light on the side toward the platter."],
    unknown=["size of the light opening", "height when pushed down"],
)
P.part(
    "light_switch",
    "Button of the target light",
    "button",
    dict(dia=t(5.55), h=tri(4.2, "top at 86.1 above the desk", 0.4)),
    dims=dict(top_dia=t(4.65)),
    profile=dict(
        kind="solids",
        base="top face; it goes down to the floor of its seat",
        solids=[
            dict(rz=[[0, -1.7], [2.775, -1.7], [2.775, 3.7], [2.325, 4.2], [0, 4.2]]),
            dict(rz=[[0, 4.1], [2.3, 4.22], [0, 4.25]], colour="#e4e4e6", metal=True),
        ],
        c="drw",
        src="M3",
        tol=0.4,
    ),
    look=dict(type="button", style="round"),
    material="metal",
    colour="#bdbdbf",
    finish="polished top",
    motion=dict(kind="press", travel_mm=est(1.5, "push button", 1)),
    refs=[("FRONT", "button in its round seat"), ("M3", "circles")],
    build=["Small cylinder with a bright top."],
)

# ---- tempo ---------------------------------------------------------------------------------------------------------------
P.part(
    "tempo_slot",
    "Tempo slot",
    "plate",
    dict(w=t(3.2), d=t(110.6), h=est(0.4, "dark lining below the slit", 0.3)),
    dims=dict(opening_w=t(2.5), opening_d=t(110.0), slot_w=t(2.5), slot_len=t(110.0)),
    profile=dict(kind="solids", solids=[dict(box=[3.2, 110.6, 0.4])], c="drw", src="M3", tol=0.3),
    look=dict(type="plate"),
    material="dust lips (est)",
    colour="#040404",
    finish="black",
    refs=[("M3", "slit"), ("TEMPOCU", "slit close up")],
    build=["Black strip 1.5 mm below the slit."],
    unknown=["what closes the slit from below"],
)
NAR = [
    [-10.0, 0.9],
    [-10.0, 2.3],
    [-8.6, 2.45],
    [-7.2, 2.9],
    [-5.9, 3.7],
    [-4.8, 4.9],
    [-4.05, 6.4],
    [-3.65, 8.0],
    [-3.55, 9.6],
    [-3.3, 9.9],
    [-0.55, 9.95],
    [-0.5, 9.4],
    [0.5, 9.4],
    [0.55, 9.95],
    [3.3, 9.9],
    [3.55, 9.6],
    [3.65, 8.0],
    [4.05, 6.4],
    [4.8, 4.9],
    [5.9, 3.7],
    [7.2, 2.9],
    [8.6, 2.45],
    [10.0, 2.3],
    [10.0, 0.9],
]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t(16.5),
            d=t(20.0),
            h=tri(9.95, "four corners of the ridge at 91.7 to 92.0 above the desk", 0.2),
            color="#c4c4c6",
            finish="chrome",
            line=True,
            line_color="#1a1a1b",
        )
    ),
    dims=dict(
        ridge_d=t(7.0, "the photos give 7.1"),
        foot_top=tri(2.3, "front edge at 84.2 above the desk", 0.3),
        line_d=t(1.0),
        foot_gap=photo(0.9, "FRONT", "dark gap below the cap", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=NAR, d=16.5, turn=90),
            dict(box=[16.3, 1.0, 0.1], at=[0, 0, 9.38], colour="#1a1a1b"),
            dict(box=[1.8, 6, 3], at=[2.75, 0, -1.5], colour="#0b0b0b"),
        ],
        c="photo",
        src="FRONT+HERO+REAR",
        tol=0.4,
    ),
    look=dict(type="pitch_fader"),
    material="plated plastic",
    colour="#c4c4c6",
    finish="satin chrome, a black line in a groove along the ridge",
    refs=[("TEMPOCU", "cap close up"), ("FRONT", "flanks, ridge and line"), ("M3", "plan")],
    build=["Side outline with hollow flanks pulled 16.5 mm wide.", "Black line 1.0 mm in the middle of the ridge."],
)
P.part(
    "zero_light",
    "Zero mark light",
    "led",
    dict(w=t(5.5), d=t(2.5), h=est(0.1, "flush lens", 0.1)),
    look=dict(type="led", style="bar"),
    light=dict(colour="#9fd84a", where="lights at zero"),
    material="plastic",
    colour="#aec47b",
    finish="green, flush",
    refs=[("FRONT", "green bar"), ("M3", "outline"), ("TEMPOCU", "switched off")],
    build=["Flush bar left of the middle of the scale."],
)

# ---- tonearm: directions at rest -----------------------------------------------------------------------------------------
V0 = (-0.0773, 0.9970)
V = (-0.0712, 0.9975, 0)
A = (0.9975, 0.0712, 0)
U = (0.9048, 0.4258, 0)
HS = (-0.5234, 0.8521, 0)  # along the arm to the player, across it, along the gimbal and the bracket, along the headshell
arm = lambda v, u=0.0: (float(PX) + v * V[0] + u * A[0], float(PY) + v * V[1] + u * A[1])
END = arm(170.15, 6.3)
END0 = (float(PX) + 170.15 * V0[0] + 6.3 * V0[1], float(PY) + 170.15 * V0[1] - 6.3 * V0[0])
SH = (
    END0[0] + 0.85 * 0.8521 + 1.6 * HS[0],
    END0[1] + 0.85 * 0.5234 + 1.6 * HS[1],
)  # the shell stands 1.6 further out and .85 to the right of the drawing: mean of eight points in three photos
hs = lambda u, v: (SH[0] + 0.8521 * u + HS[0] * v, SH[1] + 0.5234 * u + HS[1] * v)
YAW = math.degrees(math.atan2(U[1], U[0]))
SHELL = math.degrees(math.atan2(-HS[0], HS[1]))
LEAN = math.degrees(math.atan2(-V[0], V[1]))

P.part(
    "scale_plate",
    "Arm base plate",
    "plate",
    dict(dia=t(115.0), h=photo(2.2, "UREAR", "low cone below the ring, seen from behind", 0.6)),
    dims=dict(inner_dia=t(88.0), cut_radius=t(167.7, "cut off along the opening of the platter")),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -0.5], [57.5, -0.5], [57.4, 0.2], [56.8, 0.4], [50.0, 1.2], [44.5, 2.0], [0, 2.0]]),
            dict(rz=[[57.4, -0.3], [57.9, -0.3], [57.9, 0.06], [57.4, 0.06], [57.4, -0.3]], colour="#050505"),
            dict(cyl=[336.0, 9], at=[-198.92, 80.0, -3], cut=True),
        ],
        c="photo",
        src="M3+UREAR+FRONT",
        tol=0.6,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    detail=[
        "It falls away toward its edge; a fine dark gap runs round it.",
        "Beside the platter it is cut off along the round opening.",
        "No height scale is printed on it.",
    ],
    refs=[("ARMCU", "plate from above"), ("M3", "circle and cut"), ("UREAR", "low cone from behind")],
    build=["Revolve the profile, cut it round the spindle."],
)
GEAR = [
    [round(q * math.sin(math.radians(3 * k + a)), 3), round(-q * math.cos(math.radians(3 * k + a)), 3)]
    for k in range(120)
    for q, a in ((44.05, 0.1), (44.05, 1.6), (43.0, 1.75), (43.0, 2.95))
]
P.part(
    "height_ring",
    "Arm height ring",
    "dial",
    dict(dia=t(88.1), h=tri(10.0, "from 83.9 to 93.9 above the desk", 0.6)),
    dims=dict(
        rib_count=photo(120, "REAR", "pitch over the rear half gives 119.2 +-1; 3 degrees each", 2),
        chamfer_in_dia=t(84.9),
        rib_root_dia=photo(86.0, "ARMCU", "bottom of the grooves", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=GEAR, h=9.6), dict(rz=[[0, 9.6], [43.5, 9.6], [42.45, 10.0], [0, 10.0]])],
        c="drw",
        src="M3+FRONT+HERO",
        tol=0.5,
    ),
    look=dict(type="arm_height_ring", style="ribbed"),
    material="plastic",
    colour="#151516",
    finish="satin black",
    detail=["Upright ribs all round, open at the top edge.", "It carries the whole tonearm and turns to set the height."],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=est(180, "as on sister units; the manual gives no number", 90),
        lifts_arm_mm=est(6, "as on sister units", 2),
    ),
    refs=[("REAR", "ribs from behind"), ("ARMCU", "ribs from above"), ("M3", "circles of 88.1, 87.0 and 84.9")],
    build=["Ribbed outline pulled up, small chamfer on top."],
)
P.part(
    "arm_base",
    "Arm base disc",
    "other",
    dict(dia=t(80.6), h=tri(1.6, "top at 95.5 above the desk", 0.8)),
    dims=dict(slot_x0=t(394.42), slot_x1=t(397.42), slot_y0=t(113.16), slot_y1=t(127.0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [40.3, 0], [40.3, 1.1], [39.8, 1.6], [0, 1.6]]),
            dict(box=[3.0, 13.84, 6], at=[18.0, 25.08, -1], cut=True),
        ],
        c="drw",
        src="M3+HERO",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    refs=[("ARMCU", "disc from above"), ("M3", "circle and lever slot")],
    build=["Flat disc with a slot for the lever."],
)
P.part(
    "turret",
    "Arm bearing seat",
    "other",
    dict(dia=t(35.7), h=est(9.0, "its ring lies as high as the dial housing in the front photo", 1.5)),
    dims=dict(step_dia=t(30.0)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [17.85, 0], [17.85, 8.4], [17.3, 9.0], [15.4, 9.0], [15.0, 7.6], [0, 8.2]],
        c="drw",
        src="M3+FRONT",
        tol=1,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    detail=["A bright edge runs round it; the field inside is a little lower."],
    refs=[("ARMCU", "two rings round the pivot"), ("M3", "circles"), ("HERO", "round seat under the arm")],
    build=["Revolve the profile."],
)
AH = (
    [[-35.0, -10], [0, -10]]
    + [[round(10 * math.sin(math.radians(a)), 3), round(-10 * math.cos(math.radians(a)), 3)] for a in range(10, 180, 10)]
    + [[0, 10], [-35.0, 10]]
)
P.part(
    "antiskate_housing",
    "Anti-skating housing",
    "other",
    dict(w=t(45.0), d=t(20.0), h=tri(8.4, "top at 103.9 above the desk", 0.5)),
    dims=dict(end_radius=t(10.0), mark_x=t(405.67), mark_w=t(2.5), mark_d=t(2.02)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=AH, h=8.4),
            dict(xy=[[-13.5, -1.01], [-11.0, 0], [-13.5, 1.01]], h=0.35, at=[0, 0, 8.4]),
            dict(xy=[[0, -10]] + AH[2:-2] + [[0, 10], [-4, 10], [-4, -10]], h=2.0, at=[0, 0, -1.9]),
        ],
        c="drw",
        src="M3+FRONT",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    detail=["A raised open triangle points at the dial."],
    refs=[("ARMCU", "bar and triangle"), ("M3", "outline"), ("REAR", "round end from behind")],
    build=["Bar with a round end from the bearing seat to the dial."],
)
P.part(
    "antiskate_dial",
    "ANTI-SKATING dial",
    "dial",
    dict(dia=t(19.0), h=tri(4.4, "printed face at 108.3 above the desk", 0.4)),
    dims=dict(top_dia=t(16.6), bevel_dia=t(18.4)),
    profile=dict(
        kind="revolve", rz=[[0, 0], [9.5, 0], [9.4, 3.6], [9.2, 3.9], [8.3, 4.4], [0, 4.4]], c="drw", src="M3+FRONT+HERO", tol=0.4
    ),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#1b1b1c",
    finish="grained black, light printing",
    printed=["ANTI-SKATING", "0 1 2 3 4 5 6 7", "three short marks between two numbers"],
    motion=dict(kind="rotate", axis="z", range_deg=t(180, "from 0 to 7 on its scale", 5)),
    refs=[("ARMCU", "scale"), ("M3", "circles and marks"), ("HERO", "height")],
    build=["Revolve the profile.", "Printing lies on it."],
)
bend = lambda x, z, q, a0, a1, n=8: [
    [
        round(x + q * math.cos(math.radians(a0 + (a1 - a0) * k / n)), 3),
        round(z + q * math.sin(math.radians(a0 + (a1 - a0) * k / n)), 3),
    ]
    for k in range(n + 1)
]
BR = (
    [[-36.0, 0]]
    + bend(-28.4, 37.3, 4.2, 175, 90)
    + [[6.0, 41.5], [6.0, 36.6]]
    + bend(-23.9, 33.6, 3.0, 90, 180, 6)
    + [[-26.9, 11.5]]
    + bend(-24.9, 11.5, 2.0, 180, 270, 5)
    + [[6.0, 9.5], [6.0, 0]]
)
STAD = [[-40.0, -5.9], [0, -5.9]] + bend(0, 0, 5.9, -80, 80, 16) + [[0, 5.9], [-40.0, 5.9]]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(
        w=tri(42.0, "leg to the end over the pivot", 0.6),
        d=t(11.8, "width of the bar"),
        h=tri(41.5, "from 95.5 to 137.0 above the desk", 0.6),
    ),
    dims=dict(
        top_bar_h=tri(4.9, tol=0.4),
        end_radius=t(6.0),
        leg_d_top=t(11.8),
        leg_inner_x=tri(-26.9, "inner side of the leg from the pivot", 0.4),
        lean_of_leg=tri(3.4, tol=0.5),
        corner_radius=photo(4.2, "REAR+ARMCU", "outer upper corner", 0.8),
        turned_deg=t(25.0, "the bar runs to the left and to the rear"),
        edge_radius=est(0.7, "bright lines along the edges", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(pts=BR, d=16, within=dict(xy=STAD, h=60, at=[0, 0, -5]), round=0.6)],
        c="photo",
        src="FRONT+HERO+M3",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#1b1b1c",
    finish="grained satin black, light catches its edges",
    detail=[
        "A C-shaped yoke: a broad leaning leg at the left, a bar over the top that ends in a half circle right over the pivot.",
        "It is fixed to the base and does not turn with the arm.",
    ],
    refs=[
        ("FRONT", "almost from the front"),
        ("HERO", "at an angle"),
        ("REAR", "from behind"),
        ("ARMCU", "grain, from above"),
        ("M3", "plan"),
    ],
    build=["Pull the outline 11.8 mm deep.", "Round the edges, round the end over the pivot."],
)
FRAME = lambda x0, z0, x1, z1, q, n=5: [
    [round(x + q * math.cos(math.radians(a + 90 * k / n)), 3), round(z + q * math.sin(math.radians(a + 90 * k / n)), 3)]
    for x, z, a in ((x1 - q, z1 - q, 0), (x0 + q, z1 - q, 90), (x0 + q, z0 + q, 180), (x1 - q, z0 + q, 270))
    for k in range(n + 1)
]
P.part(
    "gimbal",
    "Gimbal frame",
    "other",
    dict(
        w=t(40.5, "from 22.5 left to 18.0 right of the pivot"), d=t(9.6), h=tri(24.5, "from 106.2 to 130.7 above the desk", 0.6)
    ),
    dims=dict(
        bar_top=tri(4.2, tol=0.4),
        bar_right=tri(5.2, tol=0.5),
        bar_left=tri(4.0, tol=0.6),
        corner_r=tri(4.5, tol=0.8),
        cross_tube_dia=t(9.0),
        screw_dia=t(6.0),
        side_screw_z=tri(118.4, "both side screws", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=FRAME(-22.5, 0, 18.0, 24.5, 4.5), d=9.6, round=0.7),
            dict(pts=FRAME(-18.4, 4.2, 12.6, 20.3, 1.8), d=30, cut=True),
            dict(cyl=[9.0, 30.0], at=[-17.6, 0, 12.3], axis=[1, 0, 0], colour="#c2c2c4", metal=True, bevel=0.5),
            dict(cyl=[6.0, 32.4], at=[-18.8, 0, 12.3], axis=[1, 0, 0], colour="#2a2a2c"),
        ],
        c="photo",
        src="FRONT+HERO+M3",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#19191a",
    finish="grained satin black, bright tube across",
    detail=[
        "A rounded frame that hangs in the bracket on the pivot screw and turns with the arm.",
        "The arm body tilts on a bright cross tube between two side screws.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(65, "from the rest to the end of a record", 10)),
    refs=[("FRONT", "frame, tube and right screw"), ("HERO", "left screw"), ("REAR", "from behind"), ("M3", "plan")],
    build=["Rounded frame with 4 to 5 mm bars.", "Cross tube through it."],
)
P.part(
    "pivot_screw",
    "Pivot screw",
    "screw",
    dict(dia=t(6.0), h=est(0.5, "low nut", 0.2)),
    dims=dict(inner_dia=t(4.0), slot_w=t(0.6, tol=0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.0, 0.5], bevel=0.15),
            dict(cyl=[4.0, 0.7], bevel=0.1),
            dict(box=[8, 0.6, 1], at=[0, 0, 0.3], cut=True),
        ],
        c="drw",
        src="M3",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#cfcfd1",
    finish="bright",
    refs=[("ARMCU", "slotted screw in a bright nut with notches"), ("M3", "circles")],
    build=["Bright ring with a slotted screw in it."],
)

# ---- arm, headshell, cartridge -------------------------------------------------------------------------------------------
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=t(14.0), h=t(51.0, "length along the arm")),
    dims=dict(front_dia=t(11.6), rear_dia=t(8.8), taper_from=t(40.5, "from the rear end")),
    profile=dict(
        kind="revolve",
        base="rear end; runs along the arm",
        rz=[[0, 0], [4.4, 0], [5.3, 1.4], [6.4, 2.0], [7.0, 2.6], [7.0, 40.5], [5.8, 50.5], [5.25, 51.0], [4.6, 51.0], [0, 51.0]],
        c="drw",
        src="M3",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#a9a9ad",
    finish="satin silver metallic",
    refs=[("ARMCU", "from above"), ("M3", "outline"), ("HERO", "taper toward the tube")],
    build=["Revolve the profile and lay it along the arm."],
)


def arc(p, a0, a1, q, n=9):
    out = []
    for i in range(1, n + 1):
        a = a0 + (a1 - a0) * i / n
        m = math.radians((a + a0) / 2)
        L = 2 * q * math.sin(math.radians(abs(a - a0) / 2))
        out.append((p[0] + L * math.sin(m), p[1] + L * math.cos(m)))
    return out


Q0 = [(0.0, 29.0), (0.0, 36.2)]
Q1 = arc(Q0[-1], 0, 15.0, 57.3, 8)
Q2 = [(19.15, 116.7)]
Q3 = arc(Q2[0], 15.0, -27.1, 49.9, 14)
TUBE = [arm(b, a) for a, b in Q0 + Q1 + Q2 + Q3] + [END]
RUN = [0.0]
for a, b in zip(TUBE, TUBE[1:]):
    RUN.append(RUN[-1] + math.dist(a, b))
TUBE = [
    [round(a - float(PX), 3), round(b - float(PY), 3), round((float(ZN) - float(AX)) * (29 + l) / (29 + RUN[-1]), 3)]
    for (a, b), l in zip(TUBE, RUN)
]
P.part(
    "arm_tube",
    "Arm tube",
    "other",
    dict(dia=t(9.0), h=t(9.0)),
    dims=dict(
        bend_1_radius=t(57.3, tol=3),
        bend_1_deg=t(15.0),
        bend_2_radius=t(49.9, tol=1),
        bend_2_deg=t(42.1),
        length=round(sum(math.dist(a, b) for a, b in zip(TUBE, TUBE[1:])), 1),
    ),
    profile=dict(kind="path", dia=9.0, path=TUBE, base="the pivot at the height of the tube axis", c="drw", src="M3", tol=0.3),
    look=dict(type="tonearm"),
    material="metal tube",
    colour="#d4d4d6",
    finish="polished chrome",
    detail=[
        "The S: straight 7 mm, bend to the right (radius 57, 15 degrees), straight 68 mm, bend to the left (radius 50, 42 degrees), straight 20 mm.",
        "On its rest it falls from 118.2 above the desk at the pivot to 114.9 at the lock nut, about 1 degree.",
    ],
    refs=[
        (
            "M3",
            "both edges of the tube; the drawing shows the arm on the record, the photos show it 22.1 degrees further out on its rest",
        ),
        ("ARMCU", "from above"),
        ("HERO", "reflections"),
    ],
    build=["Sweep a 9.0 mm circle along the path."],
)
TOOTH = lambda ro, ri, n, ph=0: [
    [round(q * math.sin(math.radians(ph + 360 / n * (k + a))), 3), round(-q * math.cos(math.radians(ph + 360 / n * (k + a))), 3)]
    for k in range(n)
    for q, a in ((ro, 0.05), (ro, 0.5), (ri, 0.6), (ri, 0.95))
]
P.part(
    "locking_nut",
    "Headshell lock nut",
    "ring",
    dict(dia=t(14.0), h=photo(15.9, "ARMCU", "length along the arm, up to the shell; the drawing shows 14.5", 0.8)),
    dims=dict(
        black_ring_at=photo(14.7, "ARMCU", "fine black ring near the shell", 0.6),
        body_dia=t(13.0),
        knurl_from=t(2.5),
        knurl_to=t(6.5),
        end_ring_dia=t(12.0),
    ),
    profile=dict(
        kind="solids",
        base="end of the tube; runs toward the shell",
        solids=[
            dict(rz=[[0, 0], [6.2, 0], [6.45, 0.3], [6.45, 14.4], [6.25, 14.6], [0, 14.6]]),
            dict(rz=[[0, 14.55], [6.1, 14.55], [6.1, 15.1], [0, 15.1]], colour="#0b0b0c"),
            dict(rz=[[0, 15.05], [6.0, 15.05], [6.0, 15.9], [0, 15.9]]),
        ]
        + [dict(xy=TOOTH(7.0, 6.5, 40, 4.5 * i), h=1.05, at=[0, 0, 2.6 + 1.3 * i], round=0.12) for i in range(3)],
        c="drw",
        src="M3+ARMCU",
        tol=0.5,
    ),
    look=dict(type="locking_nut"),
    material="metal",
    colour="#cfcfd1",
    finish="polished, one band of three rows of diamond knurling",
    motion=dict(kind="rotate", axis="along the arm", range_deg=est(30, "bayonet lock", 15)),
    refs=[("ARMCU", "knurled band and polished sleeve"), ("M3", "outline")],
    build=[
        "Revolve the sleeve, a black ring and a bright end ring.",
        "Three rows of 40 small teeth as knurl (the count is an estimate).",
    ],
)
slot = lambda x, y0, y1, q, n=6: [
    [round(x + q * math.cos(math.pi * i / n), 3), round(y1 - q + q * math.sin(math.pi * i / n), 3)] for i in range(n + 1)
] + [[round(x - q * math.cos(math.pi * i / n), 3), round(y0 + q - q * math.sin(math.pi * i / n), 3)] for i in range(n + 1)]
WALL = [
    [14.45, 0],
    [19.3, 0],
    [20.6, 1.2],
    [22.7, 3.8],
    [24.3, 5.2],
    [26.0, 6.4],
    [28.0, 7.4],
    [30.0, 8.0],
    [36.0, 8.6],
    [43.5, 9.0],
    [43.5, 11.35],
    [14.45, 11.35],
]
LIFT = [
    [6.6, 9.8],
    [9.0, 10.9],
    [10.7, 12.1],
    [13.7, 14.1],
    [16.7, 15.3],
    [19.7, 16.0],
    [23.0, 16.5],
    [25.9, 16.6],
    [26.8, 15.1],
    [27.3, 14.8],
    [28.3, 15.2],
    [28.6, 15.9],
    [28.2, 17.2],
    [27.2, 18.1],
    [25.0, 18.2],
    [23.0, 18.1],
    [18.5, 17.6],
    [14.0, 16.3],
    [10.5, 14.4],
    [8.2, 13.0],
    [6.6, 12.7],
]
SHIELD = [
    [-7.2, 15.0],
    [-6.6, 14.45],
    [6.6, 14.45],
    [7.2, 15.0],
    [7.3, 43.2],
    [7.9, 44.3],
    [8.7, 44.9],
    [9.9, 45.2],
    [10.3, 45.9],
    [10.3, 50.05],
    [-10.15, 50.05],
    [-10.2, 45.9],
    [-9.7, 45.2],
    [-8.6, 44.9],
    [-7.8, 44.3],
    [-7.2, 43.2],
]
FRONT_OUT = [
    [-10.15, 50.0],
    [10.3, 50.0],
    [10.25, 64.2],
    [9.6, 64.9],
    [5.0, 65.5],
    [0, 65.75],
    [-5.0, 65.5],
    [-9.5, 64.9],
    [-10.1, 64.2],
]
fall = lambda v: round(13.0 - 0.1688 * (v - 50.0), 3)  # top of the front part
LAYER = lambda v0, v1, a, b: [[v0, fall(v0) - a], [v1, fall(v1) - a], [v1, fall(v1) - b], [v0, fall(v0) - b]]
hole = lambda y, dd, n=40: [
    [round(dd / 2 * math.cos(2 * math.pi * i / n), 3), round(y + dd / 2 * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(
        w=t(20.5),
        d=t(51.3, "from the nut to the front edge"),
        h=tri(13.0, "from the lower end of the side walls at 107.8 to the top at 120.8", 0.4),
    ),
    dims=dict(
        rear_w=t(14.5),
        top_z=tri(120.8, "four holes and both rear corners in three photos", 0.2),
        front_top_z=tri(118.15, "both front corners", 0.3),
        front_edge_h=tri(1.65, tol=0.3),
        fold_from=photo(50.0, "HERO", "fine crease between the small hole and the screws", 1.5),
        hole_1_dia=t(7.41),
        hole_2_dia=t(6.91),
        hole_3_dia=t(6.4),
        hole_4_dia=t(3.2),
        screw_slot_w=t(4.8),
        screw_slot_through_w=t(2.6),
        screw_slot_len=t(12.3),
        screw_pitch=t(12.7),
        lift_reach=tri(28.6, "from the middle of the shell", 0.3),
        lift_top_z=tri(125.9, tol=0.4),
        lift_tip_z=tri(122.6, tol=0.4),
        lift_w_root=t(4.0, tol=0.6),
        lift_w_tip=photo(1.3, "FRONT", "narrow top face of the lift", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="lower end of the side walls, 107.8 above the desk; the point is the end of the arm tube",
        solids=[
            dict(
                xy=SHIELD,
                holes=[hole(21.25, 7.41), hole(30.75, 6.91), hole(39.55, 6.4), hole(46.3, 3.2, 24)],
                h=1.8,
                at=[0, 0, 11.2],
            ),
            dict(pts=LAYER(49.9, 66.0, 1.65, 0), d=21, turn=90, within=dict(xy=FRONT_OUT, h=20, at=[0, 0, 0])),
        ]
        + [dict(xy=slot(x, 48.3, 60.6, 2.4), h=12, at=[0, 0, 6.0], cut=True) for x in (-6.2, 6.5)]
        + [dict(pts=WALL, d=1.4, turn=90, at=[x, 0, 0]) for x in (-6.5, 6.5)]
        + [
            dict(box=[13.2, 1.4, 11.3], at=[0, 15.15, 0]),
            dict(cyl=[8.4, 4.5], at=[0, 15.6, 6.6], axis=[0, 1, 0], colour="#c9c9cb", metal=True),
        ]
        + [
            dict(
                pts=LIFT,
                d=6,
                at=[0, 39.5, 0],
                within=dict(
                    xy=[
                        [6.6, 42.2],
                        [7.4, 41.3],
                        [9.0, 40.7],
                        [12.0, 40.35],
                        [15.0, 40.15],
                        [28.8, 40.05],
                        [28.8, 38.85],
                        [15.0, 38.75],
                        [12.0, 38.6],
                        [9.0, 38.35],
                        [7.4, 37.9],
                        [6.6, 37.0],
                    ],
                    h=30,
                    at=[0, 0, 0],
                ),
            )
        ],
        c="photo",
        src="FRONT+HERO+REAR+M3",
        tol=0.4,
    ),
    look=dict(type="headshell"),
    material="die-cast metal",
    colour="#1b1b1c",
    finish="satin black, fine light lines along its edges",
    detail=[
        "A flat plate with two side walls behind; the walls go down 13 mm at the nut and run up in a soft curve toward the front.",
        "Three round holes in a row, a small one before the screws, two slots with a stepped seat for the screw heads.",
        "From the fine crease on, the front part bends down by about 9 degrees.",
        "The finger lift is a thin flat band on edge: it grows out of the right side, rises 5 mm and turns down at its tip.",
        "The front edge carries a maker logo: leave it blank.",
    ],
    refs=[
        ("ARMCU", "from above"),
        ("FRONT", "every shape, right side and lift"),
        ("REAR", "left wall and nut side"),
        ("HERO", "crease and front edge"),
        ("M3", "outline, holes and slots"),
    ],
    build=[
        "Plate and walls from their outlines, hollow below.",
        "Holes and slots are open to below; a thin floor with a 2.6 slot carries the screw heads (drawn by the maker, dark in the photos, not in the shape).",
        "Bend the front part down.",
        "Band of the lift from its front outline and its plan.",
    ],
    unknown=["walls inside"],
)
P.part(
    "shell_screw",
    "Cartridge screw",
    "screw",
    dict(dia=t(4.1), h=tri(10.8, "from the end at 109.2 to the head at 120.0", 0.6)),
    dims=dict(
        head_h=est(1.8, "usual cylinder head", 0.4),
        slot_w=photo(0.5, "ARMCU", "slot", 0.2),
        end_dia=photo(2.9, "HERO", "bright end below the plate", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="lower end",
        solids=[
            dict(cyl=[2.5, 9.4], bevel=0.2),
            dict(cyl=[4.1, 1.8], at=[0, 0, 9.0], bevel=0.3),
            dict(box=[6, 0.5, 1], at=[0, 0, 10.1], cut=True),
            dict(cyl=[3.6, 2.2], at=[0, 0, 0], bevel=0.2),
        ],
        c="photo",
        src="FRONT+HERO",
        tol=0.5,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#d2d2d4",
    finish="bright",
    refs=[("ARMCU", "slotted head"), ("HERO", "both ends below the plate"), ("FRONT", "head in its slot")],
    build=["Cylinder head with a slot, thread below."],
)
P.part(
    "cartridge",
    "Cartridge",
    "other",
    dict(
        w=photo(12.6, "M3", "over the two screw ears, half inch pitch", 1.5),
        d=tri(26.0, "from the rear face to the tip of the guard", 1),
        h=tri(18.0, "from 99.3 to 117.3 above the desk", 0.6),
    ),
    dims=dict(
        nose_w=photo(6.3, "HERO", "width of the front", 0.5),
        body_w=photo(6.4, "HERO", "width below the front edge of the shell", 0.6),
        pin_count=4,
    ),
    profile=dict(
        kind="solids",
        base="99.3 above the desk; the point is the end of the arm tube",
        solids=[
            dict(
                pts=[
                    [39.5, 11.7],
                    [39.7, 5.2],
                    [41.5, 2.6],
                    [43.5, 1.9],
                    [57.5, 0.4],
                    [62.6, 0.2],
                    [62.0, 1.6],
                    [58.4, 4.8],
                    [53.0, 9.4],
                    [52.5, 10.4],
                    [52.5, 18.0],
                    [46.0, 18.0],
                    [46.0, 11.7],
                ],
                d=6.4,
                turn=90,
                round=0.3,
            ),
            dict(pts=[[46.0, 17.9], [46.0, 15.5], [57.4, 14.4], [57.4, 16.4], [51.0, 17.6]], d=16.5, turn=90),
        ]
        + [
            dict(pts=[[59.5, 0.3], [65.6, 0], [65.5, 0.7], [62.0, 1.9], [60.5, 3.5]], d=1.6, at=[x, 0, 0], turn=90)
            for x in (-2.0, 2.0)
        ]
        + [dict(path=[[0, 58.0, 2.4], [0, 64.4, 0.3]], dia=0.5, colour="#bcbcbe", metal=True)]
        + [
            dict(cyl=[1.2, 2.0], at=[a, 39.6, b], axis=[0, -1, 0], colour="#c9a24a", metal=True)
            for a in (-2.2, 2.2)
            for b in (7.6, 10.4)
        ],
        c="photo",
        src="FRONT+HERO+REAR",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#0f0f10",
    finish="satin black",
    detail=[
        "The supplied cartridge (Ortofon OM design made for the maker): narrow black body, a wedge-shaped stylus unit in front that ends in a fork over the needle.",
        "The slope of the stylus unit carries a maker mark: leave it blank.",
    ],
    refs=[("FRONT", "wedge and fork"), ("HERO", "from the front left"), ("REAR", "left side and pins")],
    build=[
        "Black body from its side outline, 6.4 mm wide.",
        "Two prongs of the fork, a fine needle holder between them.",
        "Ears for the two screws, four pins at the rear.",
    ],
    unknown=["body under the shell"],
)
WIRE = lambda x, z, e: [
    [x, 36.0, z],
    [x * 1.05, 34.0, z + 1.2],
    [x * 0.9, 31.0, z + 3.0 + e],
    [x * 0.8, 26.0, z + 2.0],
    [x * 0.5, 21.0, 9.6 + 8.5 * 0],
]
P.part(
    "lead_wires",
    "Four lead wires with clips",
    "cable",
    dict(dia=photo(1.2, "FRONT", "red wire", 0.3), h=est(6.0, "inside the shell", 2)),
    dims=dict(clip_dia=photo(2.0, "REAR", "bright clips", 0.4)),
    profile=dict(
        kind="solids",
        base="99.3 above the desk; the point is the end of the arm tube",
        solids=[
            q
            for a, b, c in ((-2.2, 10.4, "#e8e8e8"), (2.2, 10.4, "#2356a8"), (-2.2, 7.6, "#2b8a3e"), (2.2, 7.6, "#c0252b"))
            for q in (
                dict(path=[[a, 39.0, b], [a, 35.6, b]], dia=2.0, colour="#c9c9cb", metal=True),
                dict(path=WIRE(a, b, 1.0), dia=1.2, colour=c),
            )
        ],
        c="photo",
        src="FRONT+REAR",
        tol=1.5,
    ),
    look=dict(type="cable"),
    material="wire, bright clips",
    colour="#c0252b",
    finish="red, white, green and blue",
    refs=[
        ("FRONT", "red loop at the right side, blue and white in the holes"),
        ("REAR", "clips behind the cartridge"),
        ("ARMCU", "clips in the second hole"),
    ],
    build=["Four clips on the pins, four thin wires to the plug."],
    unknown=["exact run of each wire"],
)

# ---- weight --------------------------------------------------------------------------------------------------------------
P.part(
    "rear_shaft",
    "Weight shaft",
    "other",
    dict(dia=t(8.8), h=t(42.0, "length behind the arm body")),
    dims=dict(
        line_w=t(0.6, "dark line along the top"), hole_dia=photo(5.0, "REAR", "hole in the end, against the weight of 29.7", 0.5)
    ),
    profile=dict(
        kind="solids",
        base="rear end of the arm body; runs to the rear",
        solids=[
            dict(rz=[[0, 0], [4.4, 0], [4.4, 41.4], [3.9, 42.0], [0, 42.0]]),
            dict(cyl=[5.0, 6.0], at=[0, 0, 37.0], cut=True),
            dict(cyl=[5.0, 0.2], at=[0, 0, 37.0], colour="#050505"),
        ],
        c="drw",
        src="M3+REAR",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="steel",
    colour="#cfcfd1",
    finish="polished, dark line along the top",
    refs=[("ARMCU", "shaft before and behind the weight"), ("REAR", "hollow end"), ("M3", "outline")],
    build=["Revolve the profile, a hole in the rear end."],
)
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "dial",
    dict(dia=t(30.4), h=t(8.1, "length along the arm")),
    dims=dict(
        face_dia_front=t(14.0, "front of the cone, partly hidden", 2),
        knurl_from=t(4.3),
        knurl_to=t(8.1),
        teeth=photo(90, "ARMCU", "fine upright teeth, counted on a part", 12),
    ),
    profile=dict(
        kind="solids",
        base="front end; runs to the rear",
        solids=[
            dict(rz=[[0, 0], [5.0, 0], [6.5, 0.3], [14.8, 4.0], [14.8, 8.1], [0, 8.1]]),
            dict(xy=TOOTH(15.2, 14.7, 90), h=3.9, at=[0, 0, 4.0]),
        ]
        + [
            dict(
                path=[
                    [
                        round(q * math.sin(math.radians(9 * k)), 3),
                        round(q * math.cos(math.radians(9 * k)), 3),
                        round(0.3 + (q - 6.5) * 0.4458 - 0.02, 3),
                    ]
                    for q in ((8.0, 11.0) if k % 5 == 0 else (8.6, 10.4))
                ],
                dia=0.32 if k % 5 == 0 else 0.24,
                colour="#c9c9ca",
            )
            for k in range(40)
        ],
        c="drw",
        src="M3+HERO+FRONT",
        tol=0.6,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="plastic",
    colour="#141415",
    finish="satin black, light printing on the cone, toothed edge",
    printed=["0", "0.5", "1", "1.5", "2", "2.5", "3", "3.5", "a mark every 0.1, a long one at each number"],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None),
    refs=[("FRONT", "scale 1 to 2.5"), ("HERO", "scale and teeth"), ("ARMCU", "from above"), ("M3", "0 and 0.5")],
    build=[
        "Revolve the profile, fine teeth on the edge.",
        "Print the scale on the cone: 1.5 on top in the photos, numbers every 45 degrees.",
    ],
)
P.part(
    "counterweight",
    "Balance weight",
    "other",
    dict(dia=t(29.7), h=t(19.6, "length along the arm")),
    dims=dict(
        end_ring_dia=t(27.3),
        dish_dia=photo(23.6, "REAR", "flat field inside the rim, against 29.7", 0.8),
        rim_ring_dia=photo(26.2, "REAR", "bright ring on the rear face, against 29.7", 0.6),
        rim_lugs=photo(4, "REAR", "small lugs that join the ring to the edge, 90 degrees apart, two seen clearly", 1),
    ),
    profile=dict(
        kind="solids",
        base="front end; runs to the rear",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [14.0, 0],
                    [14.0, 0.8],
                    [14.85, 1.0],
                    [14.85, 18.3],
                    [14.6, 18.5],
                    [13.1, 18.5],
                    [13.1, 19.4],
                    [12.9, 19.6],
                    [11.8, 19.6],
                    [11.6, 18.3],
                    [6.3, 18.3],
                    [6.0, 17.5],
                    [0, 17.5],
                ]
            )
        ]
        + [
            dict(
                box=[3.4, 2.0, 1.1],
                at=[round(13.4 * math.sin(math.radians(a)), 2), round(13.4 * math.cos(math.radians(a)), 2), 18.4],
                turn=-a,
            )
            for a in (0, 90, 180, 270)
        ],
        c="drw",
        src="M3+REAR",
        tol=0.6,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#c6c6c8",
    finish="polished chrome, rear face satin",
    motion=dict(kind="rotate", axis="along the arm", range_deg=None, travel_mm=est(10, "moves on its thread", 4)),
    refs=[("REAR", "rear face with its rim"), ("HERO", "plain chrome body"), ("ARMCU", "from above"), ("M3", "outline")],
    build=["Revolve the profile; no knurl on the body."],
)

# ---- arm rest, clamp, lifter ---------------------------------------------------------------------------------------------
NOSE = [[10.3, 0], [9.8, 22.0]] + bend(-1.2, 30.2, 9.4, 0, 180, 24) + [[-10.6, 24.0], [-10.6, 0]]
P.part(
    "rest_housing",
    "Arm rest housing",
    "other",
    dict(
        w=t(20.4),
        d=photo(39.6, "ARMCU", "nose from y 111.0 to 150.6", 1),
        h=tri(8.4, "from 93.6 to 102.0; round nose in two photos", 1),
    ),
    dims=dict(
        boss_dia=photo(6.5, "HERO", "round boss under the rest", 1), boss_h=photo(2.6, "HERO", "round boss under the rest", 0.8)
    ),
    profile=dict(
        kind="solids",
        base="93.6 above the desk; the point is x 377.92, y 111.0",
        solids=[
            dict(xy=NOSE, h=8.4),
            dict(rz=[[0, 8.3], [5.0, 8.3], [4.8, 9.2], [0, 9.3]], at=[-1.7, 33.6, 0]),
            dict(cyl=[6.6, 0.8], at=[-1.7, 33.6, 9.2], bevel=0.2, colour="#c4c4c6", metal=True),
            dict(cyl=[4.4, 1.0], at=[-1.7, 33.6, 9.9], bevel=0.4, colour="#c4c4c6", metal=True),
            dict(cyl=[2.4, 2.2], at=[-1.7, 33.6, 10.6], colour="#19191a"),
        ],
        c="photo",
        src="ARMCU+HERO+FRONT",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    refs=[("HERO", "nose with the round boss"), ("ARMCU", "from above"), ("M3", "its upper part")],
    build=["Rounded nose that sticks out over the height ring and carries rest, clamp and lifter."],
)
REST = [
    [-11.4, 7.4],
    [-11.1, 8.2],
    [-10.4, 8.6],
    [-5.6, 8.6],
    [-4.4, 8.0],
    [-1.6, 7.6],
    [0.3, 8.0],
    [1.6, 8.8],
    [2.7, 10.2],
    [3.3, 12.0],
    [3.5, 13.4],
    [3.5, 22.0],
    [3.75, 22.8],
    [4.5, 23.3],
    [5.4, 23.2],
    [6.1, 22.6],
    [6.3, 21.8],
    [6.3, 8.2],
    [5.95, 6.8],
    [4.85, 4.0],
    [3.7, 1.4],
    [3.2, 0],
    [-3.1, 0],
    [-3.75, 2.4],
    [-4.4, 4.4],
    [-5.7, 5.2],
    [-8.4, 5.8],
    [-10.75, 6.2],
    [-11.1, 6.6],
]
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(
        w=photo(17.7, "ARMCU", "from the tip of the left arm to the outside of the prong", 1),
        d=photo(6.6, "ARMCU", "left arm, along the tube", 0.6),
        h=est(23.3, "the prong ends a little above the tube; read in one photo", 1.5),
    ),
    dims=dict(left_arm_top_z=tri(115.0, "corner in two photos", 1), saddle_dia=t(9.0, "the tube lies in it")),
    profile=dict(
        kind="solids",
        base="105.2 above the desk; pull the front outline 6.6 deep",
        solids=[dict(pts=REST, d=6.6, round=0.3)],
        c="photo",
        src="ARMCU+HERO+REAR",
        tol=1.2,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    detail=["One piece: a short flat arm on the left, a saddle for the tube, a prong on the right with a rounded top."],
    refs=[("HERO", "left arm and saddle"), ("ARMCU", "from above"), ("REAR", "left arm from behind")],
    build=["Pull the front outline 6.6 mm deep."],
)
CLAMP = (
    [
        [-9.3, 5.6],
        [-8.8, 6.3],
        [-8.0, 6.1],
        [-5.8, 5.9],
        [-4.0, 6.7],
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
        [4.7, -1.3],
    ]
    + [[round(4.65 * math.sin(math.radians(a)), 3), round(4.65 * math.cos(math.radians(a)), 3)] for a in range(90, -76, -15)]
    + [[-5.4, 2.6], [-7.6, 4.2]]
)
P.part(
    "arm_clamp",
    "Arm clamp",
    "other",
    dict(
        w=photo(18.7, "ARMCU", "plate over the tube", 0.6),
        d=photo(1.8, "ARMCU", "thickness along the tube", 0.4),
        h=est(12.5, "hook over the tube with its hub at the right", 1.5),
    ),
    dims=dict(tab_tip_z=tri(124.3, "left tip in two photos", 0.5)),
    profile=dict(
        kind="solids",
        base="the middle of the tube in the rest",
        solids=[dict(pts=CLAMP, d=1.8, round=0.3)],
        c="photo",
        src="ARMCU+REAR+HERO",
        tol=1,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    motion=dict(kind="swing", axis="along the arm", range_deg=est(100, "swings off the tube to the right", 30)),
    refs=[("REAR", "hook over the tube with its tab"), ("ARMCU", "thin plate across the tube")],
    build=["Flat hook 1.8 mm thick behind the rest: over the tube, a tab at the left, a round hub at the right."],
    unknown=["the hinge"],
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
    dict(
        w=t(45.5, "from x 341.2 to 386.7"),
        d=t(26.8),
        h=tri(7.6, "from 101.0 to 108.6 at its outer edge; the bright screw behind it is just seen over it in one photo", 0.8),
    ),
    dims=dict(
        radius=t(37.4),
        band_w=t(5.0),
        ridge_w=t(2.2),
        rib_top_z=tri(109.6, "bright line in two photos", 1),
        end_right_deg=t(169, "degrees from the rear edge, clockwise", 1),
        end_left_deg=t(248.4, tol=1),
        post_dia=t(5.3),
    ),
    profile=dict(
        kind="solids",
        base="101.0 above the desk; the point is the pivot",
        solids=[
            dict(xy=ARC(37.4, 2.5, 171.5, 244.6), h=7.0),
            dict(xy=ARC(37.4, 2.5, 171.5, 244.6), h=0.6, at=[0, 0, 7.0]),
            dict(xy=ARC(37.4, 1.1, 180.0, 244.6), h=8.6, colour="#2b2b2c"),
            dict(cyl=[5.3, 9.0], at=[-23.4, 23.8, -5.4]),
            dict(xy=ARC(35.2, 2.2, 171.5, 244.6), h=5.7, at=[0, 0, -5.6], colour="#1a1a1b"),
        ],
        c="drw",
        src="M3+HERO+FRONT",
        tol=0.8,
    ),
    look=dict(type="arm_lift"),
    material="glossy plastic with a soft ridge",
    colour="#0c0c0d",
    finish="glossy outside: it mirrors the strobe dots",
    detail=[
        "A curved bar round the pivot with round ends; it runs on under the tube to the right of the rest.",
        "The tube lies on the soft ridge when the arm is lifted.",
    ],
    motion=dict(kind="lift", axis="z", travel_mm=est(8.0, "arm up and down", 3)),
    refs=[("HERO", "glossy bar under the arm"), ("ARMCU", "curved bar and its post"), ("M3", "outline")],
    build=["Curved band with a narrow ridge on top, one post below, a matt body between the bar and the base disc."],
)
P.part(
    "lifter_block",
    "Block with the lifter screw",
    "other",
    dict(w=t(9.0), d=t(10.05), h=est(3.2, "from the housing up to the screw", 1)),
    dims=dict(screw_dia=t(3.6), screw_seat_dia=t(5.0), screw_top_z=photo(106.0, "HERO", "at its drawn place", 0.8)),
    profile=dict(
        kind="solids",
        base="102.0 above the desk; the point is the middle of the screw",
        solids=[
            dict(box=[9.0, 10.05, 3.2], r=1.0, at=[0, 0.52, 0]),
            dict(cyl=[5.0, 3], at=[0, 0, 2.4], cut=True),
            dict(cyl=[3.6, 1.6], at=[0, 0, 2.4], bevel=0.3, colour="#c4c4c6", metal=True),
            dict(box=[2.4, 0.5, 0.1], at=[0, 0, 3.98], colour="#303032"),
            dict(box=[0.5, 2.4, 0.1], at=[0, 0, 3.98], colour="#303032"),
        ],
        c="drw",
        src="M3+HERO",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="plastic, bright screw",
    colour="#19191a",
    finish="satin black",
    refs=[("HERO", "bright cross-head screw beside the clamp"), ("M3", "outline and screw")],
    build=["Small block with a sunk screw."],
)
P.part(
    "lifter_lever",
    "Arm lifter lever",
    "switch",
    dict(dia=t(5.5, "thick end of the handle"), h=tri(27.0, "from 94.0 to 121.0", 1)),
    dims=dict(tip_dia=t(3.0), tip_z=tri(120.6, "round tip in four photos", 0.4), rod_dia=t(2.4, tol=0.3)),
    profile=dict(
        kind="solids",
        base="95.5 above the desk; the point is x 395.92, y 125.0",
        solids=[
            dict(
                path=[[0, 0.5, -1.5], [0.1, 3.0, 6.0], [1.0, 5.0, 10.0], [4.6, 7.2, 13.6]], dia=2.4, colour="#a9a9ab", metal=True
            ),
            dict(
                rz=[[0, 0], [2.2, 0], [2.75, 3.0], [1.6, 15.6], [1.45, 16.6], [0.9, 17.3], [0, 17.5]],
                at=[4.0, 6.9, 13.0],
                axis=[12.5, 6.9, 12.1],
            ),
        ],
        c="photo",
        src="HERO+FRONT+REAR+ARMCU",
        tol=0.8,
    ),
    look=dict(type="cue_lever"),
    material="glossy plastic handle on a bent bright metal rod",
    colour="#141415",
    finish="glossy black",
    motion=dict(kind="swing", axis="x", range_deg=est(50, "from arm down to arm up", 15), positions=["up", "down"]),
    refs=[
        ("ARMCU", "rod and handle from above"),
        ("HERO", "from the left"),
        ("REAR", "from behind"),
        ("M3", "plan, lever turned further to the player"),
    ],
    build=["Bent rod out of the slot, a handle that is thickest near the rod and runs out to a round tip."],
)
P.part(
    "base_cover",
    "Cover plate beside the lever",
    "other",
    dict(w=t(26.3), d=t(22.3), h=est(1.4, "low step in two photos", 0.6)),
    dims=dict(outer_dia=t(81.0), slot_w=t(3.0)),
    profile=dict(
        kind="solids",
        base="95.5 above the desk; the point is the pivot",
        solids=[
            dict(
                xy=[
                    [10.0, 16.15],
                    [36.3, 16.15],
                    [33.43, 21.4],
                    [31.7, 23.9],
                    [27.85, 28.3],
                    [23.4, 32.1],
                    [18.3, 35.2],
                    [12.9, 37.55],
                    [10.0, 38.4],
                ],
                holes=[[[16.5, 18.16], [19.5, 18.16], [19.5, 32.0], [16.5, 32.0]]],
                h=1.4,
            )
        ]
        + [
            dict(xy=q, h=0.35, at=[0, 0, 1.4])
            for q in (
                [[21.0, 19.3], [23.4, 19.3], [22.2, 22.3]],
                [[21.1, 23.3], [23.3, 23.3], [23.3, 23.9], [21.1, 23.9]],
                [[21.0, 26.5], [23.4, 26.5], [22.2, 29.4]],
                [[21.1, 29.2], [23.3, 29.2], [23.3, 29.8], [21.1, 29.8]],
            )
        ],
        c="drw",
        src="M3+ARMCU",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    refs=[("ARMCU", "plate with the lever slot and two raised marks"), ("M3", "outline")],
    detail=[
        "Two raised marks right of the slot: an arrow head with a gap to its bar means arm up, one that touches its bar means arm down."
    ],
    build=["Segment of a disc with the lever slot, the two raised marks beside it."],
)
P.part(
    "audio_cable",
    "Fixed audio cable with two RCA plugs and ground wire",
    "cable",
    dict(
        dia=photo(4.6, "CABLE", "one core against the pin of 3.2", 0.5),
        length=est(1000, "usual length; the maker does not give it", 300),
    ),
    dims=dict(
        plug_len=photo(32.0, "CABLE", "grip", 2),
        plug_dia=photo(13.0, "CABLE", "widest part of the grip", 1),
        barrel_dia=photo(9.4, "CABLE", "gilt barrel", 0.8),
        pin_len=photo(9.0, "CABLE", "gold pin", 1),
        pin_dia=est(3.2, "standard, used as the scale of this close-up", 0.1),
    ),
    profile=dict(
        kind="solids",
        base="desk; the point is where the cable leaves the tray",
        solids=[
            dict(path=[[0, 0, 13], [0, -3, 9], [-3, -14, 5], [-12, -34, 2.6], [-40, -78, 2.4], [-150, -84, 2.4]], dia=4.6),
            dict(path=[[0, 0, 13], [0, 3, 9], [-1, -10, 5], [-8, -30, 2.6], [-38, -66, 2.4], [-150, -66, 2.4]], dia=4.6),
            dict(path=[[0, 1, 13], [1, 0, 9], [-2, -12, 7], [-10, -32, 5.5], [-39, -72, 5.0], [-170, -75, 2.0]], dia=2.4),
        ]
        + [
            q
            for y, col in ((-84.0, "#c8344f"), (-66.0, "#e6e6e6"))
            for q in (
                dict(
                    rz=[[0, 0], [2.9, 0], [3.3, 11], [6.5, 16], [6.5, 26], [5.6, 32], [0, 32]],
                    at=[-148, y, 6.5],
                    axis=[-1, 0, 0],
                    colour=col,
                ),
                dict(cyl=[9.4, 6.0], at=[-180, y, 6.5], axis=[-1, 0, 0], colour="#c9a24a", metal=True),
                dict(cyl=[3.2, 9.0], at=[-186, y, 6.5], axis=[-1, 0, 0], bevel=0.8, colour="#c9a24a", metal=True),
            )
        ],
        c="photo",
        src="CABLE+REAR",
        tol=2,
    ),
    look=dict(type="cable"),
    material="black cable, red and white grips, gilt plugs",
    colour="#141415",
    finish="satin",
    detail=[
        "It is fixed to the unit and comes out below the rear wall.",
        "Red and white grips with ribs, gilt barrels and pins; the thin ground wire ends in a bare tip.",
    ],
    refs=[
        ("CABLE", "coil, both plugs and the bare wire"),
        ("REAR", "where it comes out"),
        ("B11", "the same on another unit, with a fork at the end of the ground wire"),
    ],
    build=["Three round cores; lay them out or coil them."],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
P.place("case", "body", MX, MY, r(24.96))
P.place("top_cover", "cover", MX, MY, r(76.93))
P.place("lower_chassis", "lower", MX, MY, r(12.48), parent="body")
P.place("platter_well", "platter_well", CX, CY, est(77.0, "under the opening", 2), parent="body")
P.place(
    "inlet_box",
    "lower.inlet_box",
    r(102.23),
    est(
        58.0,
        "rear face at y 38: from the high rear photo it is hidden behind the edge of the case, so it stands at least 34 in",
        6,
    ),
    r(8.79),
    parent="lower",
)
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot", f"foot_{n}", a, b, r(0.0), parent="lower")
    P.place("foot_neck", f"foot_{n}.neck", a, b, r(12.18), parent=f"foot_{n}")
for n, a in (("l", 85.26), ("r", 364.74)):
    P.place(
        "hinge_pocket", f"hinge_{n}", r(a), r(WALLY(52.66), "the wall leans in by 4 degrees"), r(52.66), axis=WALLN, parent="body"
    )
    for i, q in enumerate((-17.74, 17.74)):
        P.place(
            "wall_groove",
            f"hinge_{n}.groove_{i + 1}",
            r(a + q),
            est(3.4, "the wall leans in here", 1),
            r(34.6),
            axis=WALLN,
            parent=f"hinge_{n}",
        )
P.place(
    "blank_plate",
    "rear.blank_plate",
    r(137.66),
    r(WALLY(56.4), "the wall leans in by 4 degrees"),
    r(56.4),
    axis=WALLN,
    parent="body",
)
P.place(
    "serial_label",
    "rear.serial_label",
    photo(27.2, "REAR", "solved camera", 0.8),
    r(WALLY(60.0), "the wall leans in by 4 degrees"),
    photo(60.0, "REAR", "solved camera", 0.8),
    axis=WALLN,
    parent="body",
)
P.put("ac_inlet", "rear.ac_in", (r(102.23), r(18.4)), "rear", "Power inlet", face="rear", face_y=40.0, manual_ref="mains socket")
P.place(
    "audio_cable",
    "audio_cable",
    photo(245.0, "REAR", "where it comes out below the rear wall", 15),
    est(40.0, "depth not visible", 15),
    0,
    parent="lower",
)

# ---- placement: deck -----------------------------------------------------------------------------------------------------
lift = lambda z: round(z - 81.93, 2)  # height above the top face
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=Z0,
    rim=dict(
        bottom_r=166.0,
        bottom_h=0.47,
        lip_r=165.4,
        cone_bottom_h=3.17,
        cone_top_r=150.65,
        cone_top_h=lift(Z0 + CONE(150.65)),
        chamfer_top_r=147.5,
        top_h=12.97,
    ),
    strobe=dict(
        rows=[
            dict(r_top_view=q, count=n, dot_mm=b, first_deg=ph, reads=s)
            for (q, n, ph, b, _), s in zip(ROWS, ("33 at 50 Hz", "45 at 50 Hz", "33 at 60 Hz", "45 at 60 Hz"))
        ],
        rise_mm=0.4,
        lit="from the power knob",
    ),
    slipmat=dict(dia=295.0, top_h=14.57, thickness=1.6, ring_r=136.8, ring_w=2.2, color="#232324"),
    manual_ref="platter",
)
P.place("slip_mat", "deck.slip_mat", CX, CY, tri(94.9), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=96.5)
PWX, PWY = t(26.4), t(280.1)
P.put(
    "power_sleeve",
    "deck.power",
    (PWX, PWY),
    "deck",
    "POWER knob",
    face_dia=23.6,
    cap_dia=24.8,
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
    arc=dict(centre=[26.4, 280.1], r=14.6, from_deg=-60.5, to_deg=24.0),
    manual_ref="strobe",
)
P.place("start_frame", "deck.start_frame", t(33.4), t(324.1), H - 2.6)
P.put("start_cap", "deck.start_stop", (t(33.4), t(324.1)), "deck", "START/STOP", cap_text="START/STOP", manual_ref="start/stop")
P.place("key_frame", "deck.key_frame", t(84.4), t(336.0), H - 2.0)
for n, a in ((33, 72.4), (45, 96.4)):
    P.put(
        "speed_key",
        f"deck.speed_{n}",
        (t(a), t(336.0)),
        "deck",
        f"Speed {n}",
        legend=str(n),
        light_color="#ff2a2a",
        manual_ref="speed",
    )
P.place("light_pod", "deck.light_pod", t(266.0), t(334.0), H - 2.0)
P.put(
    "stylus_light",
    "deck.stylus_light",
    (t(259.0), t(334.0)),
    "deck",
    "Target light",
    raised=True,
    h_up=14.4,
    manual_ref="target light",
)
P.put("light_switch", "deck.stylus_light_switch", (t(273.0), t(334.0)), "deck", "Target light button", manual_ref="target light")
P.place("tempo_slot", "pitch.slot", t(415.5), t(253.0), H - 1.9)
P.put(
    "tempo_cap",
    "pitch.fader",
    (t(412.75), t(253.0)),
    "pitch",
    "Tempo slider",
    slot=dict(x=415.5, y0=198.0, y1=308.0, w=2.5),
    travel_mm=100.0,
    range="+-8 %",
    orientation="vertical",
    manual_ref="pitch",
)
P.put("zero_light", "pitch.zero_light", (t(395.5), t(253.0)), "pitch", "Zero light", light_color="#9fd84a")

# ---- placement: tonearm --------------------------------------------------------------------------------------------------
on = lambda q, i, x, y, zz, **k: P.place(q, i, t(round(x, 3)), t(round(y, 3)), tri(round(float(zz), 2)), **k)
B = 95.5
REV = [-q for q in V]
on("scale_plate", "tonearm.scale_plate", PX, PY, 81.93)
on("height_ring", "tonearm.height_ring.ring", PX, PY, 83.93)
on("arm_base", "tonearm.base", PX, PY, 93.9, parent="tonearm.height_ring.ring")
on("turret", "tonearm.turret", PX, PY, B, parent="tonearm.base")
on("antiskate_housing", "tonearm.anti_skating.housing", 417.92, 101.15, B, parent="tonearm.base")
on("antiskate_dial", "tonearm.anti_skating.dial", 417.92, 101.15, 103.9, parent="tonearm.anti_skating.housing")
on("arm_bracket", "tonearm.bracket", PX, PY, B, rot=round(YAW, 2), parent="tonearm.base")
on("gimbal", "tonearm.gimbal", PX, PY, 106.2, rot=round(YAW, 2), parent="tonearm.bracket")
on("pivot_screw", "tonearm.pivot_screw_top", PX, PY, 136.9, rot=30, parent="tonearm.bracket", face="top")
on(
    "pivot_screw",
    "tonearm.pivot_screw_side",
    float(PX) + 17.9 * U[0],
    float(PY) + 17.9 * U[1],
    118.5,
    axis=U,
    rot=40,
    parent="tonearm.gimbal",
)
on(
    "pivot_screw",
    "tonearm.pivot_screw_side_l",
    float(PX) - 22.4 * U[0],
    float(PY) - 22.4 * U[1],
    118.5,
    axis=[-q for q in U],
    rot=20,
    parent="tonearm.gimbal",
)
x, y = arm(-21.0)
on("arm_body", "tonearm.body", x, y, AX, axis=V, parent="tonearm.gimbal")
on("arm_tube", "tonearm.tube", PX, PY, AX, parent="tonearm.body")
on("rear_shaft", "tonearm.rear_shaft", x, y, AX, axis=REV, parent="tonearm.body")
x, y = arm(-36.2)
on("counterweight", "tonearm.counterweight", x, y, AX, axis=REV, parent="tonearm.rear_shaft")
x, y = arm(-27.7)
on("pressure_ring", "tonearm.pressure_ring", x, y, AX, axis=REV, parent="tonearm.counterweight")
on("locking_nut", "tonearm.locking_nut.nut", *END, ZN, axis=HS, parent="tonearm.tube")
on("headshell", "tonearm.headshell.shell", *SH, 107.8, rot=round(SHELL, 2), parent="tonearm.locking_nut.nut")
for n, u in (("l", -6.1), ("r", 6.7)):
    on(
        "shell_screw",
        f"tonearm.shell_screw_{n}",
        *hs(u, 54.4),
        109.2,
        rot=round(SHELL + (35 if n == "l" else 40), 1),
        parent="tonearm.headshell.shell",
        face="top",
    )
on("cartridge", "tonearm.cartridge", *SH, 99.3, rot=round(SHELL, 2), parent="tonearm.headshell.shell")
on("lead_wires", "tonearm.lead_wires", *SH, 99.3, rot=round(SHELL, 2), parent="tonearm.cartridge")
on("rest_housing", "tonearm.rest_housing", PX, 111.0, 93.6, parent="tonearm.base")
on("arm_rest", "tonearm.arm_rest.rest", 377.3, 144.9, 105.2, rot=-3.0, parent="tonearm.rest_housing")
on("arm_clamp", "tonearm.arm_clamp.strap", 375.75, 140.4, 117.1, rot=-4.1, parent="tonearm.arm_rest.rest")
on("lifter_bar", "tonearm.arm_lifter.bar", PX, PY, 101.0, parent="tonearm.base")
on("lifter_block", "tonearm.arm_lifter.block", PX, 124.9, 102.0, parent="tonearm.rest_housing")
on("lifter_lever", "tonearm.lifter_lever.lever", 395.92, 125.0, B, parent="tonearm.base")
on("base_cover", "tonearm.base_cover", PX, PY, B, parent="tonearm.base")

# ---- tonearm as the studio reads it --------------------------------------------------------------------------------------
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="M3", **k)
path = [[round(a + float(PX), 1), round(b + float(PY), 1)] for a, b, _ in TUBE]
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
    h=55.5,
    tonearm=dict(
        kind="S-shaped, gimbal bearing, static balance, detachable headshell",
        pivot=dict(x=377.92, y=95.0),
        effective_length_mm=230.5,
        overhang_mm=16,
        offset_angle_deg=20.8,
        pivot_to_spindle_mm=dict(measured=214.4, published_derived=214.5),
        rest_stylus=dict(x=339.0, y=321.1),
        pivot_to_stylus_line_deg=-9.8,
        headshell_axis_deg=-31.56,
        arm_axis_h_mm=36.27,
        top_h_mm=55.5,
        tube_dia_mm=9.0,
        tube_path_rest_xy=dict(points=[[377.92, 95.0]] + path),
        rear_stub=dict(dir_xy=[0.0712, -0.9975], length_mm=63.0, dia_mm=8.8),
        counterweight=dict(
            centre_behind_pivot_mm=46.0,
            dia_mm=29.7,
            length_mm=19.6,
            end_cap=dict(dish_dia=23.6, hole_dia=8.8),
            pressure_ring=dict(dia_mm=30.4, len_mm=8.1, scale="0 to 3.5 g"),
        ),
        gimbal_yoke=dict(
            len_mm=42.0, w_mm=11.8, bottom_h_mm=13.57, yaw_deg=round(YAW, 1), top_h_mm=55.0, centre_offset_xy=[-13.6, -6.4]
        ),
        turret=dict(dia_mm=35.7, h_mm=22.6),
        base_well=dict(dia_mm=115.0, depth_mm=0, rings_dia_mm=[115.0, 88.1, 84.9, 35.7, 30.0]),
        height_ring=dict(dia_mm=88.1, h_mm=12.0, scale="none printed", range_mm=6),
        headshell=dict(
            root_xy=[round(END[0], 1), round(END[1], 1)],
            plate_len_mm=51.3,
            plate_w_mm=20.5,
            plate_t_mm=1.8,
            nut_dia_mm=14.0,
            nut_len_mm=14.5,
            finger_lift_len_mm=21,
            color="#1b1b1c",
        ),
        arm_rest=dict(x=377.3, y=144.9, h_mm=47.6),
        arm_lift=dict(x=354.8, y=118.2, dia_mm=5.3, h_mm=28.7),
    ),
)
wx, wy = arm(-46.0)
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    (t(round(wx, 1)), t(round(wy, 1))),
    ["tonearm.counterweight"],
    dia=29.7,
    h=51.4,
    part_of="tonearm.arm",
)
wx, wy = arm(-33.0)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    (t(round(wx, 1)), t(round(wy, 1))),
    ["tonearm.pressure_ring"],
    dia=30.4,
    h=51.8,
    part_of="tonearm.arm",
)
wx, wy = hs(0, 40.0)
G(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    (t(round(wx, 1)), t(round(wy, 1))),
    ["tonearm.headshell.shell", "tonearm.shell_screw_l", "tonearm.shell_screw_r", "tonearm.cartridge", "tonearm.lead_wires"],
    w=20.5,
    d=51.3,
    h=38.9,
    rotation_deg=-31.56,
    part_of="tonearm.arm",
)
wx, wy = END[0] + 7 * HS[0], END[1] + 7 * HS[1]
G(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    (t(round(wx, 1)), t(round(wy, 1))),
    ["tonearm.locking_nut.nut"],
    dia=14.0,
    h=43.6,
    part_of="tonearm.arm",
)
G("tonearm.height_ring", "Arm height ring", "arm_height_ring", (PX, PY), ["tonearm.height_ring.ring"], dia=88.1, h=12.0)
G(
    "tonearm.anti_skating",
    "ANTI-SKATING dial",
    "tonearm_dial",
    (t(417.92), t(101.15)),
    ["tonearm.anti_skating.dial", "tonearm.anti_skating.housing"],
    dia=19.0,
    h=26.37,
    base_z=21.97,
    legend="ANTI-SKATING, 0 to 7",
)
G(
    "tonearm.lifter_lever",
    "Lifter lever",
    "cue_lever",
    (t(395.92), t(120.08)),
    ["tonearm.lifter_lever.lever", "tonearm.base_cover"],
    tip=dict(x=412.8, y=138.9),
    w=5.5,
    d=20.0,
    h=40.0,
)
G(
    "tonearm.arm_lifter",
    "Arm lifter",
    "arm_lift",
    (t(354.8), t(118.2)),
    ["tonearm.arm_lifter.bar", "tonearm.arm_lifter.block"],
    dia=5.3,
    h=28.7,
    curve_r_mm=37.4,
)
G(
    "tonearm.arm_rest",
    "Arm rest",
    "arm_rest",
    (t(377.3), t(144.9)),
    ["tonearm.arm_rest.rest", "tonearm.rest_housing"],
    dia=9.0,
    h=47.6,
)
G(
    "tonearm.arm_clamper",
    "Arm clamp",
    "arm_clamp",
    (t(375.5), t(140.4)),
    ["tonearm.arm_clamp.strap"],
    w=18.7,
    d=1.8,
    h=43.5,
    part_of="tonearm.arm_rest",
)

# ---- printing ------------------------------------------------------------------------------------------------------------
GREY, DARK = "#c9c9ca", "#4a4a4c"


def say(s, x0, y0, x1, y1, **k):
    P.print("printed_text", [x0, y0, x1, y1], "M3", text=s, size_mm=round(y1 - y0, 2), color=k.pop("color", GREY), **k)


say("50Hz", 38.44, 293.68, 42.66, 295.47)
say("60Hz", 38.43, 300.67, 42.66, 302.47)
for s, y in (("33", 292.82), ("45", 296.32), ("33", 299.82), ("45", 303.32)):
    say(s, 51.29, y - 0.9, 53.87, y + 0.9)
    q = 0.58 if s == "33" else 1.02
    P.print(
        "printed_dots",
        [round(49.18 - q, 2), round(y - q, 2), round(49.18 + q, 2), round(y + q, 2)],
        "M3",
        points=[[49.18, y]],
        dot_mm=2 * q,
        color=GREY,
    )
for y in (292.82, 299.82):
    P.print(
        "printed_line",
        [44.67, y - 0.15, 47.82, y + 3.65],
        "M3",
        points=[[47.82, y], [44.82, y], [44.82, y + 3.5], [47.82, y + 3.5]],
        line_mm=0.3,
        color=GREY,
    )
say("START/STOP", 23.8, 322.91, 43.0, 325.29, level=2.9, color=DARK)
say("33", 65.23, 334.84, 68.56, 337.16, level=1.3, color=DARK)
say("45", 89.22, 334.87, 92.57, 337.13, level=1.3, color=DARK)
P.brand([313.63, 328.98, 349.59, 334.68], "M3", "maker logo")
say("RP2000MK2", 350.77, 329.55, 382.8, 334.11, note="model name; the first two letters are bold")
say("Professional Direct Drive Turntable System", 314.36, 335.68, 376.18, 339.02, note="cap height 2.4")
for k in range(9):
    y = 203.0 + 12.5 * k
    P.print("printed_line", [404.5, y - 0.3, 410.56, y + 0.3], "M3", points=[[404.5, y], [410.56, y]], line_mm=0.6, color=GREY)
    if k < 8:
        P.print(
            "printed_line",
            [405.7, round(y + 6.1, 2), 410.56, round(y + 6.4, 2)],
            "M3",
            points=[[405.7, y + 6.25], [410.56, y + 6.25]],
            line_mm=0.3,
            color=GREY,
        )
    if k != 4:
        say({0: "-8", 8: "+8"}.get(k, str(abs(8 - 2 * k))), {0: 401.18, 8: 400.58}.get(k, 402.16), y - 1.0, 403.54, y + 1.0)
turned_text = lambda s, q, a0, a1, h, lv, c, **k: P.print(
    "printed_arc_text",
    [round(c[0] - q - h, 2), round(c[1] - q - h, 2), round(c[0] + q + h, 2), round(c[1] + q + h, 2)],
    "M3",
    text=s,
    centre=[float(c[0]), float(c[1])],
    r_mm=q,
    from_deg=a0,
    to_deg=a1,
    size_mm=h,
    level=lv,
    color=k.pop("color", GREY),
    note="letters stand on a circle; degrees from the rear edge, clockwise seen from above",
    **k,
)
PW = (26.4, 280.1)
turned_text("OFF", 8.8, -90, -61, 1.75, 21.6, PW)
turned_text("ON", 8.8, 66, 90, 1.75, 21.6, PW)
turned_text("POWER", 10.4, 210, 151, 1.75, 21.6, PW, reads="from outside")
P.print(
    "printed_line",
    [18.4, 269.4, 34.4, 274.1],
    "M3",
    points=[
        [round(26.4 + 10.5 * math.sin(math.radians(a)), 2), round(280.1 - 10.5 * math.cos(math.radians(a)), 2)]
        for a in range(-50, 51, 5)
    ],
    line_mm=0.35,
    level=21.6,
    color=GREY,
    note="arc with an arrow head at each end and a short mark in its middle, from OFF to ON",
)
P.print(
    "printed_arc",
    [41.1, 37.1, 316.9, 312.9],
    "M3",
    centre=[179.0, 175.0],
    r_outer=137.9,
    arcs=[dict(a0=0, a1=360, w0=2.2, w1=2.2)],
    level=14.57,
    color="#b4b4b5",
    note="ring on the slip mat",
)
P.brand([204.2, 166.6, 311.5, 183.1], "M3", "maker logo on the slip mat", level=14.57)
P.brand(
    [329.0, 308.0, 350.0, 327.0],
    "HERO",
    "maker logo across the front of the headshell and on the slope of the stylus",
    level=38.9,
)
AK = (417.92, 101.15)
rad = lambda q, a, c=AK: [round(c[0] + q * math.sin(math.radians(a)), 2), round(c[1] - q * math.cos(math.radians(a)), 2)]
turned_text("ANTI-SKATING", 6.3, -52, 52, 1.45, 26.37, AK)
for k in range(29):
    a = 270 - 6.43 * k
    b, e = rad(6.25 if k % 4 == 0 else 7.0, a), rad(8.2, a)
    P.print(
        "printed_line",
        [min(b[0], e[0]), min(b[1], e[1]), max(b[0], e[0]) + 0.1, max(b[1], e[1]) + 0.1],
        "M3",
        points=[b, e],
        line_mm=0.4 if k % 4 == 0 else 0.2,
        level=26.37,
        color=GREY,
    )
for k in range(8):
    turned_text(str(k), 4.6, round(270 - 25.7 * k - 6, 1), round(270 - 25.7 * k + 6, 1), 1.3, 26.37, AK, reads="upright at 270")

# ---- pictures and cameras ------------------------------------------------------------------------------------------------
P.camera_file("HERO", "work/cam-1.json", "HERO", None)
P.camera_file("FRONT", "work/cam-2.json", "FRONT", None)
P.camera_file("REAR", "work/cam-3.json", "REAR", "the lens term of this photo is left out here: up to 11 px off in the corners")
P.camera_file(
    "ARMCU",
    "work/cam-7.json",
    "ARMCU",
    "nearly straight down on the tonearm; holds for the tonearm base only (x 310 to 440, y 26 to 196), the lens bends the rest",
)
P.gaps = [
    "No bottom picture: one was looked for at the maker, in shops, tests and used listings and none was found: the plan of the tray, screws, vents, rating label and the y of the feet are estimates.",
    "No straight picture of the left or right side was found; both ends are seen at an angle in the studio photos and look plain.",
    "The published width and the platter do not fit each other in the photos: with a platter of 332 the case measures 448.4 (published and drawn 450) and the printed marks lie at .9965 of their drawn distances. The packet keeps the maker's 450 x 352 and the places of the drawing; near the left and right edge the photos differ by up to 1.6 mm.",
    "The published height of 144 is not explained: the highest point in the photos is the pivot screw at 137.4 with the arm at its lowest setting; with the arm raised by about 6 mm it comes to 143.",
    "Depth of the platter recess, of the frames round the keys, of the light plate and the inlet box are estimates.",
    "The middle of the arm: the tube falls by 3.3 from the pivot to the lock nut in four photos; a straight line would put the weight at 119.1, the photos read it at 117 to 119. The packet lets the arm body and the weight lie level at 118.2 (+-.8), and the rear end of the weight up to 1.5 too far to the right.",
    "The dust cover is an optional extra for this version; it is only seen on the USB version (ULID) and was not measured.",
    "The length of the fixed audio cable is not published.",
    "Pictures hold no part numbers and no exploded view or service manual was found.",
]
P.brief = dict(
    summary="Direct drive turntable in black metallic with a silver START/STOP key, two silver speed keys, a silver power knob with the strobe lamp in it, a pop-up target light and an S-shaped tonearm with a black headshell.",
    start_from="The PLX-500 packet of this kit: the same kind of platter with four rows of dots, the same kind of tonearm base, bracket and gimbal. Every size here was read again on this unit; do not take over a size from there.",
    new_shapes=[
        "Rectangular START/STOP key and speed keys in stepped black frames.",
        "Power knob: silver sleeve with a straight cut at the left and the lamp opening toward the platter, black ribbed cap level with the rim.",
        "Plain chrome weight without knurl, black toothed pressure ring with a printed cone.",
        "Flat black headshell with three round holes, side walls that run up in a curve, a front that bends down, a thin finger lift.",
        "Hinge pockets with four bosses each, blank plate and white label at the rear.",
        "Case with an upright rim and a leaning lower wall that ends in a large round edge.",
    ],
)
P.play = [
    "Lit: strobe lamp red (#ff3b30), the window of the chosen speed key red, target light warm amber (#ffb75a), zero mark green. Seen in the maker picture of the USB version from above (thedjhookup_239856_reloop_tp.jpg) and in a user photo.",
    "POWER cap: the printing is given in the OFF position; turned 57 degrees clockwise it is ON, as in the HERO and FRONT photo.",
    "The platter turns clockwise seen from above.",
    "The arm turns about the gimbal: the stylus is 230.5 from the pivot; at rest the arm body stands 4.1 degrees to the left of straight toward the player.",
    "Bracket and base stay; only gimbal, body, tube, weight and headshell turn.",
    "Turning the height ring lifts base, arm and weight together.",
    "The target light springs up when its button is pressed.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
