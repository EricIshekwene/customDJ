"""Numark Mixdeck Express packet (2011 version). Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-mixdeck-express"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
S, M = P.source, "manual/MixdeckExpress-UserGuide-1.1.pdf"
S(
    "M6",
    M,
    page=6,
    title="User guide v1.1 p.6: top view drawings of the deck and the mixer, joined and registered on the maker's straight picture",
    tag="drw",
    tol=0.2,
)
S("M5f", M, page=5, title="User guide v1.1 p.5: front view drawing", tag="drw", tol=0.2)
S("M5r", M, page=5, title="User guide v1.1 p.5: rear view drawing", tag="drw", tol=0.2)
S("M48", M, page=48, title="User guide v1.1 p.48: technical specifications (size and weight)")
S("M8", M, page=8, title="User guide v1.1 p.8: what the display shows")
S("MT", "manual/384492.pdf", page=48, title="The same user guide as sold by a shop (Thomann): same size and weight")
S(
    "TEASET",
    "bonedo_Teaset_Numark_Mixdeck_Express_14.jpg",
    title="Test review photo: 2011 unit, whole, from the front left, 2911 px",
    tag="photo",
    tol=0.8,
)
S(
    "FRONTP",
    "bonedo_Frontpanel_Numark_Mixdeck_Express_06-2048x1204.jpg",
    title="Test review photo: 2011 unit from the front, high",
)
S("REARP", "bonedo_backpanel_Numark_Mixdeck_Express_20-2048x1205.jpg", title="Test review photo: 2011 unit, rear")
S("POTS", "bonedo_Pots_Numark_Mixdeck_Express_31-2048x1204.jpg", title="Test review photo: mixer knobs, switches, TRACK knob")
S("FADERS", "bonedo_Faders-2048x1204.jpg", title="Test review photo: channel faders, crossfader plate, jog rim")
S(
    "JOGW",
    "googleapis_Jogwheel_Numark_Mixdeck_Express_25-2048x1204.jpg",
    title="Test review photo: right deck, jog wheel, right end",
)
S("MIXS", "googleapis_Mixersektion_Numark_Mixdeck_Express_24-2048x1204.jpg", title="Test review photo: whole mixer")
S(
    "PITCHP",
    "googleapis_Pitch_Numark_Mixdeck_Express_28-2048x1205.jpg",
    title="Test review photo: SOURCE, % and TAP keys very close",
)
S("USBP", "googleapis_USB-Numark_Mixdeck_Express_29-2048x1204.jpg", title="Test review photo: USB socket and source lamps")
S("BOXP", "googleapis_Lieferumfang_Numark_Mixdeck_Express-2048x1204.jpg", title="Test review photo: what is in the box")
S("PROMO", "audiofanzine_numark-mixdeck-express-122038.jpg", title="Maker product photo of the 2011 version, keys lit")
S("U_TOP", "marktplaats_9491bf3c-0d74-44cc-b88f-e111e125fd78.jpg", title="Used unit A from above, switched on")
S("U_DECKL", "marktplaats_6da7eadc-d918-4f30-a085-99ffedc7d117.jpg", title="Used unit A, left deck, switched on")
S("U_MIX", "marktplaats_692fe603-b69d-4992-9681-04ec55e2a3c4.jpg", title="Used unit A, mixer from above")
S("U_DECKR", "marktplaats_4ecea18f-9a24-4c47-8abb-544274a1756b.jpg", title="Used unit A, right deck, keys and display lit")
S("U_REAR1", "marktplaats_e538fa25-50de-4cc9-8652-ccf1cb85f36d.jpg", title="Used unit A, rear: mains inlet, POWER, USB")
S("U_REAR2", "marktplaats_8711b444-1e56-4a1c-9c22-9dfaca7e7b45.jpg", title="Used unit A, rear: line and XLR sockets")
S("U_OFF", "marktplaats_1d33a0ef-8b9c-4bc6-b192-25d72c120b08.jpg", title="Used unit A from above, switched off")
S(
    "UNDER",
    "marktplaats_37ea42ac-bd48-4879-a2f5-4ee09a01f131.jpg",
    title="Used unit A, the whole underside (camera solved on the drawn corners, bays and feet)",
    tag="photo",
    tol=1.0,
)
S("U_FRONT", "marktplaats_be666336-83d3-4bd1-8445-862913e2118a.jpg", title="Used unit A, front with both disc slots")
S("U_REAR3", "marktplaats_21c83f46-a6c2-47e7-8ec6-7fd1c53c1fe0.jpg", title="Used unit B, rear, low")
S("U_HIGH", "marktplaats_e01452ef-84d1-4284-9f47-00040567a58b.jpg", title="Used unit B, high view from behind")
S(
    "ORTHO",
    "numark_MixdeckExpress_ortho-web.jpg",
    title="Maker's straight picture from above, 2016 black version, 1200 px",
    tag="photo",
    tol=0.4,
)
S("REN", "bonedo_MixdeckExpress_2016.jpg", title="Maker render, three-quarter view, 2016 black version, 3000 px")
S(
    "RREAR",
    "numark_MixdeckExpress_black_rear_1200x750_web.jpg",
    title="Maker render, straight rear view, 2016 black version",
    tag="photo",
    tol=0.6,
)
S(
    "D1",
    "numark_mixdeckexpress_detail1_3000x1875_web.jpg",
    title="Maker close-up: front panel and mixer, 2016 black version, 3000 px",
    tag="photo",
    tol=0.4,
)
S(
    "D2",
    "numark_mixdeckexpress_detail2_3000x1875_web.jpg",
    title="Maker close-up: right deck, disc slot and right end, 2016 black version, 3000 px",
    tag="photo",
    tol=0.4,
)
S(
    "D3",
    "numark_mixdeckexpress_detail3_3000x1875_web.jpg",
    title="Maker close-up: left deck and left end, 2016 black version, 3000 px",
    tag="photo",
    tol=0.4,
)
S(
    "SERA",
    "sera_numark-mixdeck-express-top-down-flat-xl.jpg",
    title="Serato hardware page: 2011 version from straight above, early render",
)
S(
    "XFSHOP",
    url="https://www.fullcompass.com/prod/586778-numark-vrs50302005-cue-mix-fader-for-mixdeck-express",
    title="Spare part VRS50302005: CUE MIX fader for the Mixdeck Express",
    kind="page",
)
S(
    "SHOPDIM",
    url="https://homedjstudio.com/numark-mixdeck-express-review/",
    title="Review page that gives 582 x 260 x 102 mm and 6.1 kg, against the maker's own manual",
    kind="page",
)
T, F, R = P.drawing("work/top.json", "M6"), P.drawing("work/front.json", "M5f"), P.drawing("work/rear.json", "M5r")
t_, f_, r_ = (
    lambda v, how=None, tol=0.2: drw(v, "M6", how, tol),
    lambda v, how=None, tol=0.2: drw(v, "M5f", how, tol),
    lambda v, how=None, tol=0.2: drw(v, "M5r", how, tol),
)
u_ = lambda v, how=None, tol=1.0: photo(v, "UNDER", how, tol)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D, H, FOOT, SEAM = (
    t_(532.0, "body"),
    t_(300.05, "body"),
    f_(82.43, "case top line", 0.1),
    f_(2.50, "foot0", 0.1),
    f_(50.76, "seam, upper line", 0.1),
)
CX, CY = 266.0, 150.025
FEET = [(81.01, 42.3, "rear_left"), (451.04, 42.3, "rear_right"), (81.01, 257.7, "front_left"), (451.04, 257.7, "front_right")]
P.identity = dict(
    brand="Numark",
    model="Mixdeck Express",
    maker="Numark (inMusic Brands)",
    category="all-in-one",
    decks=2,
    mixer_channels=3,
    year_released=pub(2011, "M48", "shown at the 2011 NAMM fair; test review of December 2011"),
    status="discontinued",
    naming='Show as "in the style of a 2-deck CD and USB player with mixer"; never as the maker\'s product.',
    colours=[
        "2011: silver mixer plate, silver knobs and caps, bare metal jog centre (described here; every used unit found is this one)",
        "2016: all black with white pointer lines, printed jog centre; same moulds",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t_(10, "body, corner"),
    published=dict(
        width_mm=pub(532, "M48"),
        depth_mm=pub(300, "M48"),
        height_mm=pub(100, "M48", "desk to the top of the knobs"),
        weight_kg=pub(4.4, "M48"),
    ),
    measured=dict(
        overall_height_mm=f_(99.46, "top of the TRACK knob"),
        seam_above_desk_mm=SEAM,
        top_edge_bevel=dict(run_mm=f_(4.09, "case outline, .76 to 4.85"), rise_mm=f_(4.0, "case outline")),
        bottom_edge_bevel=dict(run_mm=f_(7.06, "case outline"), rise_mm=f_(12.36, "case outline")),
        end_grip=dict(note="both ends are cut away below, between the feet; see lower_shell"),
    ),
    feet=dict(
        count=4,
        dia_mm=25.0,
        centres_mm=[[x, y] for x, y, _ in FEET],
        note="x from the front drawing, y from the solved underside photo",
    ),
    engine=dict(
        body_color="#1a1a1c",
        face_color="#141415",
        top_color="#151516",
        legend_color="#e2e2e0",
        legend_dim_color="#a5a7a8",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[0, 206.0], finish="satin black"),
        dict(id="mixer", x=[206.0, 326.0], finish="silver metallic paint, fine grain", color="#a9aaab"),
        dict(id="deck_right", x=[326.0, 532.0], finish="satin black"),
    ],
    seams=[dict(z=50.6, note="joint of the two case halves, all round")],
)
P.materials = [
    dict(
        part="case halves", material="ABS (est)", finish="satin black, finely grained paint", color="#1a1a1c", src="TEASET+JOGW"
    ),
    dict(
        part="mixer plate and crossfader plate",
        material="painted sheet or moulding (est)",
        finish="silver metallic paint with visible sparkle",
        color="#a9aaab",
        src="FADERS+POTS",
    ),
    dict(part="knobs and fader caps", material="ABS (est)", finish="satin silver paint", color="#b9babb", src="POTS"),
    dict(part="jog rim", material="ABS (est)", finish="silver metallic paint", color="#b4b5b7", src="JOGW"),
    dict(part="jog centre", material="aluminium (est)", finish="turned face, bow-tie highlight", color="#c9cacb", src="JOGW"),
    dict(part="jog plate", material="plastic", finish="black, leather-like grain", color="#19191a", src="U_DECKR+D3"),
]
P.specs = dict(
    power="100 to 240 V AC, 50 to 60 Hz, 60 W, built-in supply",
    discs="audio CD, CD-R, MP3 CD",
    pitch_ranges="6, 12, 25, 100 %",
    inputs="2 microphone jacks 6.35 mm, 1 stereo RCA pair (phono or line), 2 USB A",
    outputs="2 XLR balanced, 2 stereo RCA pairs, headphones 6.35 and 3.5 mm, USB B",
    midi="the decks send MIDI over USB; the mixer does not",
)
P.io = [
    dict(panel="top", what="USB A socket, one on each deck", count=2),
    dict(panel="front", what="slot-in CD drive", count=2),
    dict(panel="front", what="MIC in 6.35 mm", count=1),
    dict(panel="front", what="headphones 3.5 mm", count=1),
    dict(panel="front", what="headphones 6.35 mm", count=1),
    dict(panel="rear", what="XLR male, balanced output", count=2),
    dict(panel="rear", what="MASTER, MASTER 2, AUX IN: RCA pairs", count=3),
    dict(panel="rear", what="MIC 2 in 6.35 mm", count=1),
    dict(panel="rear", what="ground terminal", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="mains inlet IEC C14", count=1),
]
P.check("width: drawing", W, 532, "M48", 0.3)
P.check("depth: drawing", D, 300, "M48", 0.3)
P.check("height over the knobs: drawing", f_(99.46), 100, "M48", 1.0)
P.check(
    "MASTER to POWER on the straight rear render against the rear drawing",
    138.30,
    float(R["master_l"].x - R["power"].x),
    "RREAR",
    1.0,
)
P.check("jog plate on the maker's straight picture against the drawing", 124.0, T["L.jog.edge"].w, "ORTHO", 1.5)
P.check(
    "distance of the two screws above the front panel: underside photo against the front drawing",
    84.6,
    F["bayscrew1"].x - F["bayscrew0"].x,
    "UNDER",
    1.5,
)

# ---- the two case halves ---------------------------------------------------------------------------------------------------
xc, yc = lambda x: round(x - CX, 3), lambda y: round(y - CY, 3)
XY = lambda pts: [[xc(x), yc(y)] for x, y in pts]
BAYX = dict(L=103.0, R=429.03)
up_h = H - SEAM
upper = [
    dict(inset=[[0, 0], [0.76, 27.67], [4.85, float(up_h)]], w=532, d=300.05, r=10),
    dict(box=[522.3, 290.35, 4], r=5.15, at=[0, 0, float(up_h) - 2.0], cut=True),
] + [dict(box=[170.21, 32.97, 17], r=8, at=[xc(x), 134.0, 50.455 - float(SEAM)], axis=[0, 1, 0], cut=True) for x in BAYX.values()]
P.part(
    "upper_shell",
    "Upper case half: four walls and the bevelled top edge",
    "chassis",
    dict(w=W, d=D, h=up_h),
    dims=dict(
        corner_r=t_(10, "body"),
        wall_lean_run=f_(0.76, "z 50.76 to 78.43"),
        wall_lean_rise=f_(27.67, "z 50.76 to 78.43"),
        bevel_run=f_(4.09, "z 78.43 to 82.43"),
        bevel_rise=f_(4.0, "z 78.43 to 82.43"),
        face_corner_r=t_(5.15, "face"),
        disc_bay_w=F["L.disc.frame"].w,
        disc_bay_h=F["L.disc.frame"].h,
        disc_bay_corner_r=f_(8.0, "disc.frame"),
        wall_thickness=est(2.5, "usual wall of a moulded case", 0.7),
    ),
    profile=dict(
        kind="solids",
        what="heights from the joint line; the walls lean in by .76 mm, then a 45 degree bevel leads to the top face",
        c="drw",
        src="M5f+M6",
        tol=0.2,
        base="joint line, 50.76 mm above the desk",
        solids=upper,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1a1a1c",
    finish="satin black paint, fine grain; the bevel catches a bright line",
    detail=[
        "One moulding with the black top face: no joint between bevel and face (top_cover is that face).",
        "Vertical corners r 10; the bevel narrows to r 5.2 at the face.",
        "The joint to the lower half is a dark line .3 mm high at z 50.46 to 50.76, all round; in the disc bays it runs into the bay frame.",
        "Maker lettering stands on the middle of the front and the rear wall and on both ends: leave blank.",
    ],
    refs=[
        ("M5f", "outline of the front"),
        ("M6", "outline and bevel from above"),
        ("TEASET", "left end and front corner"),
        ("D2", "front right corner, bevel and joint line, 3000 px"),
        ("JOGW", "right end"),
    ],
    build=[
        "Rounded box from the inset profile, walls leaning in, bevel on top.",
        "Cut the two disc bays through the front wall.",
        "Join the black top face without a visible line.",
    ],
    unknown=["wall thickness and ribs inside"],
)
Z0 = 2.5
low = [dict(inset=[[8.0, 0], [0.94, 12.36], [0, 47.955]], w=532, d=300.05, r=10)] + [
    dict(box=[170.21, 32.97, 17], r=8, at=[xc(x), 134.0, 50.455 - Z0], axis=[0, 1, 0], cut=True) for x in BAYX.values()
]
low += [
    dict(
        side=[[yc(287.9), -1], [yc(287.9), 44.49 - Z0], [yc(301.5), 46.33 - Z0], [yc(301.5), -1]],
        w=160,
        within=dict(xy=XY([(192.62, 301.5), (204.03, 287.9), (328.0, 287.9), (339.4, 301.5)]), h=60, at=[0, 0, -2]),
        cut=True,
    )
]
low += [
    (
        dict(
            box=[40, 40, 9], at=[xc(338.2 if s > 0 else 193.83), yc(291.6), 8.6 - Z0], axis=[-s * 0.578, 0.568, -0.586], cut=True
        )
        if False
        else dict(box=[22, 26, 9], at=[xc(266.02 + s * 73.2), yc(291.4), 8.7 - Z0], axis=[-s * 0.578, 0.568, -0.586], cut=True)
    )
    for s in (1, -1)
]
low += [
    dict(
        pts=[[xc(196.2), 0], [xc(202.6), 6.99], [xc(329.5), 6.99], [xc(335.9), 0], [xc(336.4), -1], [xc(195.7), -1]],
        d=42,
        at=[0, yc(275.2), 0],
        within=dict(box=[139.8, 42, 20], r=3.5, at=[0, yc(275.2), -2]),
        cut=True,
    )
]
low += [
    dict(
        side=[[yc(-1.5), -1], [yc(-1.5), 44.27 - Z0], [yc(17.8), 42.5 - Z0], [yc(17.8), -1]],
        w=370,
        within=dict(xy=XY([(88.28, -1.5), (101.1, 17.8), (430.99, 17.8), (443.83, -1.5)]), h=60, at=[0, 0, -2]),
        cut=True,
    )
]
low += [
    dict(
        inset=[[11.95, 0], [0, 12.1], [0, 32]],
        w=138.2 + 23.9,
        d=93,
        r=3,
        at=[-s * -1 * 0 + s * (CX - 12.05), 0.12, 15.4],
        axis=[s * 0.790, 0, -0.613],
        cut=True,
    )
    for s in (-1, 1)
]
WELLS = [
    (19.8, 33.4, "rear_left"),
    (512.2, 33.4, "rear_right"),
    (162.5, 75.1, "inner_left"),
    (452.4, 84.5, "inner_right"),
    (246.4, 159.1, "middle"),
    (17.1, 253.6, "front_left"),
    (515.0, 253.6, "front_right"),
]
low += [dict(cyl=[10.7, 21], at=[xc(x), yc(y), -1], cut=True) for x, y, _ in WELLS]
VENT = [
    (85.7, 237.5, 244.3),
    (92.7, 237.5, 249.4),
    (99.6, 237.5, 264.4),
    (106.5, 237.5, 264.4),
    (113.5, 237.5, 264.4),
    (120.5, 237.5, 264.4),
]
low += [
    dict(box=[1.7, y1 - y0, 7], r=0.84, at=[xc(x if s < 0 else 532.04 - x), yc((y0 + y1) / 2), -1], cut=True)
    for x, y0, y1 in VENT
    for s in (-1, 1)
]
low += [
    dict(cyl=[5.0, 9], at=[s * (CX - 21.3) + s * 0.5, yc(159.9), 6.0 - Z0 - 0.4], axis=[-s * 0.790, 0, 0.613], cut=True)
    for s in (-1, 1)
]
P.part(
    "lower_shell",
    "Lower case half with the underside, both socket bays and the two hand grips",
    "chassis",
    dict(w=W, d=D, h=f_(47.955, "z 2.5 to 50.455")),
    dims=dict(
        corner_r=t_(10, "body"),
        bottom_flat_w=f_(516.0, "case outline at z 2.5"),
        bottom_flat_d=u_(284.05, "same 8 mm bevel at front and rear as at the ends; checked with the solved photo", 1.2),
        edge_bevel_run=f_(7.06, "case outline"),
        edge_bevel_rise=f_(12.36, "case outline"),
        front_bay=dict(
            w_at_wall=F["bay.edge"].w,
            w_at_back=F["bay.back"].w,
            z_top_at_wall=f_(46.14, "bay.edge"),
            z_top_at_back=f_(44.49, "bay.back"),
            depth=photo(11.0, "D1", "front wall to the panel: jacks and knob marks meet the drawing at y 289.0", 0.4),
        ),
        finger_pocket=dict(
            w=u_(139.7, "at the underside"),
            d=u_(32.6, "rear edge y 254.0 to the bay", 1.5),
            depth=f_(6.99, "z 2.5 to 9.49"),
            corner_r=u_(3.5, None, 0.8),
        ),
        rear_bay=dict(
            w_at_wall=R["bay.edge"].w,
            w_at_back=R["bay.back"].w,
            z_top_at_wall=r_(44.27, "bay.edge"),
            z_top_at_back=r_(42.5, "line above the screws", 0.3),
            depth=u_(16.8, "rear wall to the socket panel", 1.0),
        ),
        hand_grip=dict(
            y0_at_bottom=u_(69.0, "outer corner, both ends alike"),
            y1_at_bottom=u_(231.7, "outer corner, both ends alike"),
            inner_y0=u_(81.0),
            inner_y1=u_(219.25),
            reach_at_bottom=u_(24.0, "from the end of the unit, 24.1 and 24.0"),
            z_top_at_wall=photo(33.3, "D2+REN", "upper edge on the right end wall laid flat through two solved cameras", 0.5),
            end_faces_deg=u_(45, "lean of the two end faces", 3),
            hole_dia=u_(5.0, "small dark hole in the slanting face", 1.2),
            hole_y=u_(159.9),
        ),
        screw_well_dia=u_(10.7, "mean of four", 0.4),
        screw_well_depth=est(20, "black in the photo", 8),
        vent_slot_w=u_(1.7, None, 0.4),
        vent_slot_len=u_(26.9),
        vent_slot_pitch=u_(6.96, "mean of six", 0.15),
        vent_slots=u_(12, "counted", 0),
        wall_thickness=est(2.5, "usual wall of a moulded case", 0.7),
    ),
    profile=dict(
        kind="solids",
        what="heights from the flat underside, 2.5 mm above the desk; x from the middle, y toward the player",
        c="photo",
        src="UNDER+M5f+M5r",
        tol=0.8,
        solids=low,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1a1a1c",
    finish="satin black on the walls, a little rougher below",
    detail=[
        "One moulding: walls and underside have no joint between them.",
        "Each end is cut away between the feet: a slanting face runs from the wall at z 33.3 down to the underside 24 mm further in, its two ends lean 45 degrees. A small round hole sits in that face near the underside at y 160.",
        "Behind the front panel a shallow pocket in the underside makes room for fingers at the microphone knobs.",
        "Below z 14.9 the flanks of the front bay flare out by 5.6 mm on each side.",
        "Two groups of six slots stand beside the front feet; the two outer slots of each group are cut short by the foot.",
        "White print in the middle of the underside: see the prints of face bottom.",
    ],
    refs=[
        ("UNDER", "whole underside"),
        ("M5f", "front bay, pocket, bevels"),
        ("M5r", "rear bay"),
        ("TEASET", "left end with its cut-away"),
        ("JOGW", "right end with its cut-away"),
        ("D2", "cut-away of the right end, 3000 px"),
    ],
    build=[
        "Rounded box from the inset profile.",
        "Cut the disc bays, the front bay, the finger pocket and the rear bay.",
        "Cut the two hand grips with the 45 degree end faces.",
        "Cut seven screw wells and twelve vent slots; close them with black.",
    ],
    unknown=["ribs inside", "depth of the screw wells", "what the small hole in each hand grip is for"],
)
P.part(
    "top_cover",
    "Top face, black (part of the upper case half)",
    "plate",
    dict(w=T["face"].w, d=T["face"].h, h=est(2.0, "usual wall of a moulded cover", 0.7)),
    dims=dict(corner_r=t_(5.15, "face")),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#151516",
    finish="satin black, white and grey print",
    detail=[
        "Same moulding as the upper case half: no joint at the bevel.",
        "Openings: see dims of the pieces that stand in them.",
        "Halftone patches of white dots fill the gaps between PROG, MODE, TIME and the folder key, between the loop keys and between CUE and PLAY (2011 version only; the 2016 version has thin lines there).",
    ],
    refs=[
        ("M6", "outline, openings and print"),
        ("U_OFF", "real unit from above"),
        ("JOGW", "right deck"),
        ("SERA", "2011 version from straight above"),
    ],
    build=["Flat plate, one opening for every control from assembly.json.", "White print from the list of prints."],
    unknown=["true thickness"],
)
P.part(
    "mixer_cover",
    "Mixer cover plate, silver",
    "plate",
    dict(w=T["panel"].w, d=T["panel"].h, h=est(1.5, "edge not visible", 0.7)),
    dims=dict(
        corner_r=t_(5.0, "panel"),
        edge_bevel=t_(0.5, "panel to panel.in"),
        gap_w=est(0.25, "fine dark line round the plate", 0.15),
    ),
    look=dict(type="plate"),
    material="painted sheet or moulding (est)",
    colour="#a9aaab",
    finish="silver metallic paint, fine sparkle, black print",
    detail=[
        "Lies flush in the black top face; its edge shows a fine bright bevel and a dark joint line.",
        "Black print; the 2016 version is black with white print.",
    ],
    refs=[
        ("M6", "outline and openings"),
        ("MIXS", "whole mixer"),
        ("POTS", "upper left corner of the plate close up"),
        ("U_MIX", "from above"),
    ],
    build=["Flat plate with .5 mm bevel, let flush into the top face.", "Openings for knobs, switches, faders and lamps."],
    unknown=["true thickness and material"],
)
XFP = [213.9, 260.1, 318.9, 282.3]
P.part(
    "crossfader_cover",
    "Crossfader cover plate",
    "plate",
    dict(
        w=photo(105.0, "ORTHO", "outer edge", 0.5), d=photo(22.2, "ORTHO", "outer edge", 0.5), h=est(1.5, "edge not visible", 0.7)
    ),
    dims=dict(corner_r=photo(3.0, "ORTHO", None, 0.5), gap_w=photo(0.6, "FADERS+U_MIX", "dark joint line round the plate", 0.3)),
    look=dict(type="plate"),
    material="as the mixer plate",
    colour="#a9aaab",
    finish="silver metallic paint, black print",
    detail=[
        "Flush with the mixer plate, a dark joint line runs round it.",
        "Four black screws with cross recess hold it: two on each side of the slot.",
        "Take it off to change the crossfader (user guide p.6).",
    ],
    refs=[("ORTHO", "place and size"), ("FADERS", "left half close up"), ("U_MIX", "whole plate with four screws")],
    build=["Flat plate with its slot and four countersunk holes."],
    unknown=["true thickness"],
)

# ---- front and rear panels, disc slots -------------------------------------------------------------------------------------
YF, YR = photo(289.0, "D1", "jacks and knob marks meet the front drawing at this depth", 0.4), u_(
    16.8, "inner corners of the rear bay", 1.0
)
P.part(
    "mic_panel",
    "Front panel with microphone knobs and jacks",
    "panel",
    dict(w=F["micpanel"].w, hgt=F["micpanel"].h, protrude=est(1.0, "usual sheet", 0.4)),
    dims=dict(sunk_behind_front_wall=photo(11.0, "D1", "front wall y 300.05 to y 289.0", 0.4), corner_r=f_(0.8, "micpanel", 0.3)),
    look=dict(type="panel"),
    material="painted steel sheet (est)",
    colour="#1c1c1e",
    finish="satin black, fine grain, white print",
    detail=[
        "Lies back in the front bay.",
        "White print: GAIN, BASS, TREBLE, MIC joined by a line; headphone sign with a bracket over both headphone jacks.",
    ],
    refs=[("M5f", "outline and print"), ("D1", "close-up"), ("U_FRONT", "real 2011 unit")],
    build=["Flat sheet, 11 mm behind the front wall."],
    unknown=["thickness"],
)
P.part(
    "rear_panel",
    "Rear panel with all sockets",
    "panel",
    dict(w=R["panel"].w, hgt=R["panel"].h, protrude=est(1.0, "usual steel sheet", 0.4)),
    dims=dict(sunk_behind_rear_wall=u_(16.8, "step of the bay on the underside", 1.0), corner_r=r_(1.0, "panel", 0.4)),
    look=dict(type="panel"),
    material="painted steel sheet (est)",
    colour="#1b1b1d",
    finish="black powder coat, fine grain, white print",
    detail=["Lies back in the rear bay; the case overhangs it from above.", "Reaches down to the underside."],
    refs=[
        ("M5r", "outline, sockets and print"),
        ("U_REAR1", "left half as seen from behind"),
        ("U_REAR2", "XLR half"),
        ("RREAR", "straight rear view"),
    ],
    build=["Flat sheet with the socket openings."],
    unknown=["thickness"],
)
BEZ = [
    dict(inset=[[0.15, 0], [0.15, 15.3], [0.6, 15.75]], w=170.21, d=32.97, r=8),
    dict(inset=[[3.4, 12.0], [0, 15.6], [0, 18]], w=166.8, d=29.45, r=6.6, cut=True),
    dict(box=[130.0, 8.99, 6], r=3.5, at=[0, 0, 10.8], cut=True),
    dict(box=[125.0, 3.99, 10], r=1.0, at=[0, 0, 1.0], cut=True),
]
P.part(
    "disc_bezel",
    "Disc slot frame",
    "panel",
    dict(
        w=F["L.disc.frame"].w,
        hgt=F["L.disc.frame"].h,
        protrude=photo(15.75, "D2", "built depth; the visible floor lies 4 mm behind the wall", 1.0),
    ),
    dims=dict(
        rim_w=f_(1.7, "frame to edge"),
        funnel_edge_w=F["L.disc.edge"].w,
        funnel_edge_h=F["L.disc.edge"].h,
        floor_w=F["L.disc.panel"].w,
        floor_h=F["L.disc.panel"].h,
        floor_depth=photo(4.0, "D2+REN", "the floor meets the drawing at y 296.0", 0.4),
        mouth_w=F["L.disc.mouth"].w,
        mouth_h=F["L.disc.mouth"].h,
        mouth_corner_r=f_(3.5, "disc.mouth"),
        slit_w=F["L.disc.slit"].w,
        slit_h=F["L.disc.slit"].h,
        slit_depth=photo(5.2, "REN", "slit lies about 1.2 mm behind the floor", 0.8),
        corner_r=f_(8.0, "disc.frame"),
    ),
    profile=dict(
        kind="solids",
        what="x across, y down the wall, height out of the wall; base 15.75 mm behind the front wall",
        c="drw",
        src="M5f+D2",
        tol=0.4,
        solids=BEZ,
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour="#0b0b0c",
    finish="gloss black",
    detail=[
        "A shallow funnel leads to a flat floor 4 mm behind the wall; the long rounded mouth sits in the middle of it.",
        "The joint line of the case meets the frame half way up on both sides.",
        "Discs go in 50.45 mm above the desk.",
    ],
    refs=[
        ("M5f", "frame, floor, mouth and slit"),
        ("D2", "right slot with a disc in it, 3000 px"),
        ("U_FRONT", "both slots"),
        ("JOGW", "right slot, 2011 unit"),
    ],
    build=["Rounded frame with a sloping funnel.", "Cut the mouth and the slit; close the slit with the felt lips."],
    unknown=["shape behind the slit"],
)
P.part(
    "felt_lip",
    "Felt lips of the disc slot",
    "strip",
    dict(w=F["L.disc.lip"].w, hgt=f_(3.9, "slit"), protrude=est(0.6, "thin felt", 0.3)),
    dims=dict(gap_h=f_(0.1, "disc.lip", 0.05)),
    profile=dict(
        kind="solids",
        what="an upper and a lower strip with a hairline between them",
        c="drw",
        src="M5f",
        tol=0.2,
        solids=[dict(box=[124.9, 1.6, 0.6], at=[0, 0.85, 0]), dict(box=[124.9, 2.2, 0.6], at=[0, -1.15, 0])],
    ),
    look=dict(type="strip"),
    material="felt",
    colour="#050505",
    finish="matt fibre",
    detail=["Two strips of black felt meet in a line .35 mm above the middle; the disc pushes them apart."],
    refs=[("M5f", "line across the slit"), ("D2", "dark lips above and below the disc"), ("U_FRONT", "both slots")],
    build=["Two flat strips; displace the edge with fibre noise."],
    unknown=["true thickness of the felt"],
)

# ---- feet and screws -------------------------------------------------------------------------------------------------------
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=F["foot0"].w, h=FOOT),
    dims=dict(edge_round=est(0.4, "edge of the sole", 0.2)),
    profile=dict(kind="revolve", rz=[[12.0, 0], [12.5, 0.4], [12.5, 2.5]], base="desk", c="drw", src="M5f", tol=0.2),
    look=dict(type="foot"),
    material="rubber",
    colour="#26272a",
    finish="matt dark grey",
    detail=["Flat round pad, glued on."],
    refs=[("M5f", "width and height"), ("UNDER", "four feet from below")],
    build=["Low disc with a small round edge."],
)
SCR = lambda dia, h: dict(
    kind="solids",
    what="pan head with cross recess, height from its seat",
    c="est",
    src="POTS",
    tol=0.4,
    solids=[
        dict(rz=[[0, 0], [dia / 2, 0], [dia / 2, h * 0.45], [dia * 0.36, h * 0.85], [0, h]]),
        dict(box=[dia * 0.56, dia * 0.13, h], at=[0, 0, h * 0.45], cut=True),
        dict(box=[dia * 0.13, dia * 0.56, h], at=[0, 0, h * 0.45], cut=True),
    ],
)
P.part(
    "case_screw",
    "Case screw, deep in its well",
    "screw",
    dict(dia=est(6.0, "as the other black screws of the unit", 1.0), h=est(2.1, "as the other black screws", 0.5)),
    profile=SCR(6.0, 2.1),
    look=dict(type="screw"),
    material="steel",
    colour="#101011",
    finish="black",
    detail=["Seven screws from below join the two halves."],
    refs=[("UNDER", "seven wells"), ("M5f", "head of the same family above the front panel")],
    build=["Pan head with cross recess at the end of the well."],
    unknown=["thread and length", "how deep the head sits"],
)
P.part(
    "bay_screw",
    "Screw in the ceiling of the front and the rear bay",
    "screw",
    dict(dia=F["bayscrew0"].w, h=F["bayscrew0"].h),
    profile=SCR(6.0, 2.15),
    look=dict(type="screw"),
    material="steel",
    colour="#101011",
    finish="black",
    detail=["The head hangs down from the ceiling of the bay."],
    refs=[
        ("M5f", "two above the front panel"),
        ("M5r", "three above the rear panel"),
        ("UNDER", "both front ones seen from below"),
    ],
    build=["Pan head with cross recess, pointing down."],
    unknown=["thread and length"],
)
P.part(
    "panel_screw",
    "Screw on the rear panel",
    "screw",
    dict(
        dia=photo(5.6, "U_REAR2+U_REAR1", "against the 10.49 mm phono socket beside it", 0.5), h=est(1.9, "low round head", 0.4)
    ),
    profile=SCR(5.6, 1.9),
    look=dict(type="screw"),
    material="steel",
    colour="#141415",
    finish="black",
    detail=["Two at each XLR socket on a slant, two between the phono sockets, two at the mains inlet."],
    refs=[("U_REAR2", "at the XLR and phono sockets"), ("U_REAR1", "at the mains inlet"), ("RREAR", "places")],
    build=["Pan head with cross recess."],
    unknown=["thread and length"],
)
P.part(
    "crossfader_screw",
    "Screw of the crossfader plate",
    "screw",
    dict(dia=photo(5.0, "U_MIX+ORTHO", "against the 3.4 mm slot", 0.5), h=est(0.6, "nearly flush", 0.3)),
    profile=dict(
        kind="solids",
        what="countersunk head, nearly flush",
        c="est",
        src="U_MIX",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [2.5, 0], [2.4, 0.35], [1.6, 0.6], [0, 0.6]]),
            dict(box=[2.8, 0.65, 1], at=[0, 0, 0.2], cut=True),
            dict(box=[0.65, 2.8, 1], at=[0, 0, 0.2], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#2a2a2b",
    finish="black, worn heads show grey",
    refs=[("U_MIX", "four heads from above"), ("FADERS", "two heads close up")],
    build=["Low head with cross recess."],
    unknown=["thread and length"],
)

# ---- controls --------------------------------------------------------------------------------------------------------------
OFF = (
    "Unlit, the edge is translucent blue-grey (about #7d8b99) and the lettering dark grey; the colour comes only from the light."
)


def key(id, name, s, h, style, colour, finish, refs, light=None, legend="#e6e6e4", r=1.0, bevel=0.5, **kw):
    a, b, q, f = T[s + ".hole"], T[s + ".skirt"], T[s], T[s + ".flat"]
    if light:
        kw["detail"] = kw.get("detail", []) + [OFF]
    P.part(
        id,
        name,
        "button",
        dict(w=b.w, d=b.h, h=h),
        dims=dict(
            opening_w=a.w,
            opening_d=a.h,
            opening_corner_r=t_(r + 0.4, s + ".hole", 0.3),
            corner_r=t_(r, s + ".skirt", 0.3),
            edge_w=q.w,
            edge_d=q.h,
            top_w=f.w,
            top_d=f.h,
            top_bevel=t_(bevel, "skirt to flat"),
        ),
        profile=dict(
            kind="inset",
            what="rounded key with bevelled top edge, heights from the top face",
            c="drw",
            src="M6+M5f",
            tol=0.2,
            inset=[[0, 0], [0, float(h) - 0.5], [0.2, float(h) - 0.15], [(float(b.w) - float(f.w)) / 2, float(h)]],
            r=r,
        ),
        look=dict(
            dict(type="button", style=style),
            hole=dict(w=plain(a.w), d=plain(a.h)),
            **({"light": light} if light else {}),
            **kw.pop("look", {}),
        ),
        colour=colour,
        finish=finish,
        material=kw.pop("material", "plastic with a printed top"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        refs=refs,
        build=["Rounded box with a small top bevel.", "Opening in the cover .4 mm wider all round."] + kw.pop("build", []),
        light=dict(colour=light, where="translucent edge and the lettering glow; the printed top stays black") if light else None,
        **kw,
    )


key(
    "key_small",
    "Small black key",
    "L.prog",
    r_(1.53, "top of the PROG row", 0.2),
    "rubber",
    "#121213",
    "satin black, white print",
    [("M6", "plan"), ("PITCHP", "SOURCE and % keys very close"), ("U_DECKR", "in place"), ("D3", "side of the keys, 3000 px")],
    look=dict(cap_color="#121213", legend_color="#e6e6e4"),
)
key(
    "key_bend",
    "PITCH BEND key",
    "L.bend_minus",
    f_(2.03, "left end of the front view", 0.15),
    "rubber",
    "#121213",
    "satin black, white print",
    [("M6", "plan"), ("M5f", "side view, 2.03 mm high"), ("JOGW", "both keys close up"), ("D2", "both keys, 3000 px")],
    look=dict(cap_color="#121213", legend_color="#e6e6e4"),
)
key(
    "key_loop",
    "Loop key (IN, OUT, RELOOP/STUTTER)",
    "L.loop_in",
    r_(1.53, "row behind the jog wheel", 0.3),
    "framed",
    "#0e0e0f",
    "gloss black print on a translucent body",
    [("M6", "plan"), ("JOGW", "unlit"), ("U_DECKR", "lit amber"), ("D3", "lit and unlit side by side")],
    light="#ff9a1e",
    legend="#6c7680",
    look=dict(photo_color="#ff9a1e"),
)
key(
    "key_big",
    "CUE and PLAY/PAUSE key",
    "L.cue",
    f_(1.68, "front view", 0.2),
    "framed",
    "#0e0e0f",
    "gloss black print on a translucent body",
    [("M6", "plan"), ("M5f", "height"), ("JOGW", "unlit"), ("U_DECKR", "CUE amber, PLAY blue")],
    light="#ff9a1e",
    r=1.6,
    legend="#6c7680",
    look=dict(photo_color="#ff9a1e"),
    detail=["CUE lights amber, PLAY/PAUSE lights blue (#2a55ff)."],
)


def round_key(id, name, h, colour, light, refs, **kw):
    if light:
        kw["detail"] = kw.get("detail", []) + [OFF]
    P.part(
        id,
        name,
        "button",
        dict(dia=T["L.tap.skirt"].dia, h=h),
        dims=dict(
            opening_dia=T["L.tap.hole"].dia,
            edge_dia=T["L.tap"].dia,
            top_dia=T["L.tap.flat"].dia,
            top_bevel=t_(0.5, "skirt to flat"),
            **kw.pop("dims", {}),
        ),
        profile=dict(
            kind="revolve",
            rz=[[6.995, 0], [6.995, float(h) - 0.5], [6.8, float(h) - 0.15], [6.31, float(h)], [0, float(h) + 0.02]],
            base="top face",
            c="drw",
            src="M6",
            tol=0.2,
        ),
        look=dict(
            dict(type="button", style="round", hole_dia=plain(T["L.tap.hole"].dia)),
            **({"light": light, "photo_color": light} if light else {"cap_color": colour}),
        ),
        colour=colour,
        material="plastic with a printed top",
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        refs=refs,
        build=["Low disc with a small top bevel in a round opening."],
        light=dict(colour=light, where="translucent edge and the lettering glow") if light else None,
        **kw,
    )


round_key(
    "key_round",
    "Round lit key (REVERSE, BRAKE, SCRATCH, SEARCH)",
    r_(1.53, "front view", 0.3),
    "#0e0e0f",
    "#ff9a1e",
    [("M6", "plan"), ("JOGW", "unlit"), ("POTS", "BRAKE unlit, close up"), ("D3", "lit amber, 3000 px")],
    dims=dict(top_print_dia=T["L.reverse.disc"].dia),
    finish="gloss black disc on a translucent body",
)
round_key(
    "key_round_black",
    "Round black key (TAP, eject)",
    r_(1.53, "front view", 0.3),
    "#121213",
    None,
    [("M6", "plan"), ("PITCHP", "TAP very close"), ("U_MIX", "eject keys"), ("JOGW", "eject key")],
    finish="satin black, white print",
)
HC = photo(2.6, "FADERS+POTS", "against its 8.0 mm width on two close-ups", 0.5)
P.part(
    "key_mixer_cue",
    "Mixer CUE key",
    "button",
    dict(dia=T["cue_ch1"].dia, h=HC),
    dims=dict(
        opening_dia=T["cue_ch1.hole"].dia,
        top_dia=T["cue_ch1.flat"].dia,
        black_centre_dia=photo(4.9, "FADERS+U_MIX", "against the 8.0 mm ring", 0.4),
    ),
    profile=dict(
        kind="solids",
        what="translucent ring with a black, slightly sunk centre",
        c="photo",
        src="FADERS",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [4.0, 0], [4.0, 2.0], [3.5, 2.55], [2.6, 2.6], [2.45, 2.3], [0, 2.3]]),
            dict(cyl=[4.9, 0.12], at=[0, 0, 2.27], colour="#0a0a0b"),
        ],
    ),
    look=dict(type="button", style="round_ring", light="#ffc06a", photo_color="#ffb347"),
    colour="#c9ccd0",
    material="translucent plastic",
    finish="frosted white, black centre",
    light=dict(colour="#ffb347", where="the frosted ring glows, the black centre stays dark"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("M6", "plan"), ("FADERS", "three keys close up"), ("U_MIX", "from above")],
    build=["Low cylinder with a rounded rim.", "Black disc in its middle."],
    unknown=["exact height"],
)
P.part(
    "led",
    "Indicator lamp",
    "led",
    dict(dia=T["L.led.cd"].dia, h=f_(0.35, "left end of the front view", 0.1)),
    dims=dict(opening_dia=T["L.led.cd.hole"].dia),
    profile=dict(
        kind="revolve", rz=[[1.1, 0], [1.1, 0.1], [0.8, 0.27], [0, 0.35]], base="top face", c="drw", src="M6+M5f", tol=0.1
    ),
    look=dict(type="lamp", style="round", color="#ffb020", photo_color="#ffb020"),
    material="clear plastic",
    colour="#6d7f90",
    finish="blue-grey when off",
    light=dict(colour="#ffb020", where="the whole lens"),
    refs=[("M6", "places"), ("USBP", "four source lamps close up"), ("U_DECKR", "CD and pitch lamp lit amber")],
    build=["Low dome in a round hole."],
)
P.part(
    "meter_led",
    "Level meter lamp",
    "led",
    dict(dia=T["meter0.0"].dia, h=f_(0.35, "same lens as the deck lamps", 0.1)),
    dims=dict(opening_dia=T["meter0.0.hole"].dia),
    profile=dict(kind="revolve", rz=[[1.1, 0], [1.1, 0.1], [0.8, 0.27], [0, 0.35]], base="top face", c="drw", src="M6", tol=0.1),
    look=dict(type="lamp", style="round", color="#35d04a"),
    material="clear plastic",
    colour="#6d7f90",
    finish="blue-grey when off",
    light=dict(colour="#35d04a below 0dB, amber at 0dB, red above (est)", where="the whole lens"),
    detail=[
        "Two columns of seven; the third lamp from the top is marked 0dB.",
        "No picture shows them lit: the colours are a guess from the usual scheme.",
    ],
    refs=[("M6", "places"), ("POTS", "both columns close up"), ("U_MIX", "from above")],
    build=["Low dome in a round hole."],
    unknown=["colours when lit"],
)


# mixer knob: body, seven ribs, pointer
def rod(r0, h0, r1, h1, deg, dia):
    a = math.radians(deg)
    return dict(path=[[r0 * math.sin(a), -r0 * math.cos(a), h0], [r1 * math.sin(a), -r1 * math.cos(a), h1]], dia=dia)


MK = [[6.44, 0], [6.35, 2.43], [6.33, 2.54], [5.96, 5.51], [5.28, 14.9], [4.65, 15.79], [4.40, 16.11], [2.64, 16.37], [0, 16.52]]


def around(rz, deg=None):
    return [dict(rz=[[0, rz[0][1]]] + rz)]


P.part(
    "mixer_knob",
    "Mixer knob",
    "knob",
    dict(dia=T["cue_gain"].dia, h=r_(16.52, "top of the dome"), top_dia=T["cue_gain.top"].dia),
    dims=dict(
        opening_dia=T["cue_gain.hole"].dia,
        skirt_h=r_(2.44, "step at the foot"),
        body_dia_bottom=r_(11.92, "at 5.5 mm"),
        body_dia_top=r_(10.56, "at 14.9 mm"),
        rib_count=t_(8, "one every 45 degrees, the pointer is one of them", 0),
        rib_w=r_(0.95, None, 0.15),
        rib_z0=r_(5.9),
        rib_z1=r_(14.9),
        rib_rise=photo(0.35, "POTS", "height of the ribs", 0.15),
        pointer_w=r_(1.0, "x 225.54 to 226.54"),
        pointer_z0=r_(2.54),
        pointer_top=f_(16.87, "rib on the dome"),
    ),
    profile=dict(
        kind="solids",
        what="turned body with seven ribs and a pointer rib; height from the top face; the pointer looks to the rear",
        c="drw",
        src="M5r+M6",
        tol=0.2,
        solids=[dict(rz=[[0, 0]] + MK)]
        + [rod(5.93, 5.9, 5.28, 14.9, 45 * k, 0.95) for k in range(1, 8)]
        + [
            dict(
                path=[
                    [0, -6.28, 2.6],
                    [0, -5.98, 5.5],
                    [0, -5.30, 14.9],
                    [0, -4.62, 15.85],
                    [0, -4.30, 16.12],
                    [0, -2.6, 16.4],
                    [0, 0, 16.55],
                ],
                dia=1.0,
            )
        ],
    ),
    look=dict(
        type="knob", style="knob_pointer ribbed", cap_color="#b9babb", body_color="#b9babb", pointer_color="#c9cacb", ribs=8
    ),
    material="ABS (est)",
    colour="#b9babb",
    finish="satin silver paint; top face spun, bevel bright",
    motion=dict(kind="rotate", axis="z", range_deg=t_(301, "end marks 150.5 degrees to each side", 2)),
    mount="push fit on a 6 mm shaft (est)",
    detail=[
        "Narrow raised ribs every 45 degrees from 5.9 up to 14.9 mm.",
        "The pointer is a raised rib of the same silver: down the whole side, over the edge and along the top to the middle.",
        "2016 version: black with a white pointer.",
    ],
    refs=[
        ("M5r", "side view"),
        ("M6", "plan with ribs and pointer"),
        ("POTS", "twelve knobs close up"),
        ("FADERS", "from the side"),
    ],
    build=["Turn the body.", "Seven ribs and one pointer rib.", "Black round opening .7 mm wider than the foot."],
    unknown=["shaft bore"],
)
P.part(
    "track_knob",
    "TRACK knob (turn and push)",
    "encoder",
    dict(dia=T["L.track.ring"].dia, h=r_(17.03, "top of the dome")),
    dims=dict(
        opening_dia=T["L.track.hole"].dia,
        body_dia=T["L.track"].dia,
        foot_h=r_(1.04, "F673"),
        top_dia=T["L.track.top"].dia,
        rib_count=t_(12, "counted", 0),
        rib_z0=r_(6.4),
        rib_z1=r_(14.5),
        rib_rise=photo(0.4, "POTS", None, 0.2),
    ),
    profile=dict(
        kind="solids",
        what="turned body with twelve ribs, height from the top face",
        c="drw",
        src="M5r+M6",
        tol=0.2,
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [10.0, 0],
                    [10.0, 1.04],
                    [9.12, 9.48],
                    [9.12, 14.52],
                    [8.47, 15.15],
                    [7.87, 15.15],
                    [6.76, 16.09],
                    [5.27, 16.50],
                    [3.6, 16.79],
                    [1.85, 16.97],
                    [0, 17.03],
                ]
            )
        ]
        + [rod(9.28, 6.4, 9.02, 14.6, 15 + 30 * k, 1.0) for k in range(12)],
    ),
    look=dict(type="encoder", style="encoder ribbed", cap_color="#c2c3c4", ribs=12),
    material="ABS (est)",
    colour="#bcbdbe",
    finish="bright satin silver, domed top",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual push encoder travel", 0.4)),
    detail=["Twelve narrow ribs in the upper half, no pointer.", "The foot flares to 20 mm.", "2016 version: gloss black."],
    refs=[("M5r", "side view"), ("M6", "plan with twelve ribs"), ("POTS", "close up"), ("JOGW", "on the right deck")],
    build=["Turn the body.", "Twelve ribs."],
    unknown=["detents per turn"],
)
P.part(
    "mic_knob",
    "Microphone knob on the front panel",
    "knob",
    dict(
        dia=F["mic_gain"].dia,
        h=photo(9.1, "D1", "edge of the face fitted through the solved camera with the axis of the drawing: 9.19, rms .12", 0.4),
        top_dia=photo(7.5, "D1", "fitted circle, r 3.78", 0.3),
    ),
    dims=dict(
        opening_dia=photo(12.0, "D1", "dark line round the foot", 0.5),
        foot_h=photo(0.9, "D1", "dark foot ring", 0.4),
        body_dia_bottom=photo(10.4, "D1", "outline of the body above the foot ring", 0.4),
        body_dia_top=photo(9.8, "D1", "fitted circle, r 4.90 at 8.27", 0.3),
        rim_z=photo(8.25, "D1", "outer edge of the bright bevel, fitted, rms .16", 0.4),
        knurl_count=est(90, "fine knurl, about .35 mm apart in the close-up", 25),
        pointer_w=f_(1.0, "mic knobs", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="turned body, height out of the panel; pointer looks up",
        c="photo",
        src="D1+M5f",
        tol=0.4,
        solids=[
            dict(
                rz=[[0, 0], [5.76, 0], [5.76, 0.9], [5.2, 1.3], [5.05, 4.5], [4.9, 7.8], [4.88, 8.25]] + [[3.76, 9.1], [0, 9.1]]
            ),
            dict(box=[1.0, 3.15, 0.2], at=[0, -2.17, 9.0], colour="#f0f0f0"),
            dict(path=[[0, -3.76, 9.1], [0, -4.8, 8.3]], dia=0.5, colour="#f0f0f0"),
        ],
    ),
    look=dict(type="knob", style="knob_pointer knurled", cap_color="#1a1a1b", body_color="#121213"),
    material="ABS (est)",
    colour="#141415",
    finish="satin black, bevel bright, white pointer on the cap",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "end marks as at the mixer knobs", 10)),
    detail=[
        "Slim knob with a very fine knurl; it ends 2 mm behind the front wall, so the wall protects it.",
        "A wider black ring at the foot.",
        "White pointer from .6 mm above the middle of the cap over the bevel to its edge.",
    ],
    refs=[("M5f", "face with pointer and knurl"), ("D1", "three knobs at an angle, 3000 px"), ("U_FRONT", "2011 unit")],
    build=["Turn the body.", "Fine knurl as a normal map on the side.", "White pointer line on cap and bevel."],
    unknown=["count of the knurl"],
)
P.part(
    "toggle",
    "Input switch lever",
    "switch",
    dict(dia=T["switch_ch1"].dia, h=r_(12.17, "top of the lever")),
    dims=dict(
        opening_w=T["switch_ch1.hole"].w,
        opening_d=T["switch_ch1.hole"].h,
        opening_corner_r=t_(3.0, "switch.hole"),
        top_bevel=r_(0.3, None, 0.1),
        lean_deg=photo(17, "POTS+U_MIX", "to either side of upright", 4),
        base_plate_depth=est(3, "black floor under the slot", 1.5),
    ),
    profile=dict(
        kind="solids",
        what="round lever, drawn leaning to the left position",
        c="drw",
        src="M5r",
        tol=0.3,
        solids=[dict(cyl=[4.8, 14.2], bevel=0.3, at=[0.3, 0, -1.8], axis=[-0.27, 0, 0.963])],
    ),
    look=dict(type="switch", style="toggle lever", cap_color="#c4c5c6"),
    material="metal or silver plastic (est)",
    colour="#bcbdbe",
    finish="satin silver with turned rings on the end",
    motion=dict(kind="flip", axis="x", positions=2, lean_deg=17),
    detail=["Two positions, left and right, in a black oval slot.", "Channels 1 and 2: CD or PC. Channel 3: AUX or MIC 2."],
    refs=[("M6", "slot and lever from above"), ("M5r", "height"), ("POTS", "three levers close up")],
    build=["Round rod with a small bevel, leaning 17 degrees.", "Black oval slot 18 x 6 mm, r 3."],
    unknown=["pivot depth"],
)


# fader caps: the outline seen from the front and from the side, a rib on each end
def cap(wide, narrow, rib, w, d):
    return [dict(pts=[[a, b] for a, b in wide], d=d + 1, within=dict(side=[[a, b] for a, b in narrow], w=w + 1), round=0.45)] + [
        dict(path=[[s * x, 0, z] for x, z in rib], dia=0.95) for s in (1, -1)
    ]


mirror = lambda half: [(-x, z) for x, z in half] + [(x, z) for x, z in reversed(half)]
CHW, CHN = mirror([(10.75, 2.23), (9.80, 14.51), (8.97, 15.79)]), [
    (-5.0, 2.23),
    (-4.53, 14.61),
    (-3.95, 15.62),
    (-2.5, 16.0),
    (0, 16.10),
    (2.5, 16.0),
    (3.95, 15.62),
    (4.53, 14.61),
    (5.0, 2.23),
]
PIW, PIN = mirror([(8.63, 2.19), (8.51, 3.79), (8.16, 8.26), (7.64, 15.02), (6.63, 16.04), (6.0, 16.30)]), [
    (-6.22, 1.99),
    (-6.23, 3.66),
    (-5.99, 4.39),
    (-5.5, 5.2),
    (-5.12, 6.07),
    (-4.88, 6.99),
    (-4.76, 7.98),
    (-4.52, 14.42),
    (-4.0, 15.52),
    (-2.54, 15.89),
    (0, 16.3),
    (2.54, 15.89),
    (4.0, 15.52),
    (4.52, 14.42),
    (4.76, 7.98),
    (4.88, 6.99),
    (5.12, 6.07),
    (5.5, 5.2),
    (5.99, 4.39),
    (6.23, 3.66),
    (6.22, 1.99),
]
turned = lambda L: [{**q, "turn": 90} for q in L]
P.part(
    "channel_cap",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["fader_ch1.cap"].w,
            d=T["fader_ch1.cap"].h,
            h=f_(16.10, "top of the cap"),
            color="#b9babb",
            finish="satin silver",
            line=False,
        )
    ),
    dims=dict(
        base_above_panel=f_(2.23, "gap under the cap"),
        shoulder_w=T["fader_ch1.cap.shoulder"].w,
        shoulder_d=T["fader_ch1.cap.shoulder"].h,
        top_w=T["fader_ch1.cap.top"].w,
        top_d=T["fader_ch1.cap.top"].h,
        end_rib_w=f_(0.95, "x 243.05 to 244.0", 0.1),
        end_rib_z0=f_(7.4),
        end_panel_w=f_(7.0, "sunk field on each end, 240.02 to 247.0"),
        top_line_len=t_(4.8, "from each end", 0.3),
        stem_w=T["fader_ch1.lever"].w,
        stem_d=T["fader_ch1.lever"].h,
    ),
    profile=dict(
        kind="solids",
        what="height from the panel; both outlines from the drawing; long side across the slot",
        c="drw",
        src="M5f+M6",
        tol=0.2,
        solids=cap(CHW, CHN, [(10.42, 7.4), (9.92, 14.4), (9.0, 15.85), (6.0, 16.1)], 21.5, 10.0),
    ),
    look=dict(type="channel_fader", cap_color="#b9babb", line=False),
    material="ABS (est)",
    colour="#b9babb",
    finish="satin silver paint",
    detail=[
        "The two broad faces lean in and are very slightly hollow.",
        "On each end a flat sunk field with a raised rib in the middle; the rib runs over the edge and 4.8 mm along the top.",
        "2016 version: black, the rib and a line across the top are white.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=t_(45.02, "first to last line"), stem="1.2 x 6.0 mm"),
    refs=[("M5f", "front and end view"), ("M6", "plan"), ("FADERS", "four caps close up"), ("U_MIX", "from above")],
    build=["Body shared by the two outlines, edges rounded .45.", "Rib on both ends and on the top."],
    unknown=["depth of the sunk end fields"],
)
P.part(
    "crossfader_cap",
    "Crossfader cap (channel cap turned by 90 degrees)",
    "fader_cap",
    dict(
        cap=dict(
            w=T["xf.cap"].w, d=T["xf.cap"].h, h=f_(16.10, "top of the cap"), color="#b9babb", finish="satin silver", line=False
        )
    ),
    dims=dict(
        base_above_panel=f_(2.51, "gap under the cap"),
        end_rib_w=f_(0.95, "x 243.05 to 244.0", 0.1),
        stem_w=T["xf.lever"].w,
        stem_d=T["xf.lever"].h,
    ),
    profile=dict(
        kind="solids",
        what="as channel_cap, turned by 90 degrees",
        c="drw",
        src="M5f+M6",
        tol=0.2,
        solids=turned(cap(CHW, CHN, [(10.42, 7.4), (9.92, 14.4), (9.0, 15.85), (6.0, 16.1)], 21.5, 10.0)),
    ),
    look=dict(type="crossfader", cap_color="#b9babb", line=False),
    material="ABS (est)",
    colour="#b9babb",
    finish="satin silver paint",
    motion=dict(kind="slide", axis="x", travel_mm=t_(45.0, "first to last line")),
    detail=["Same moulding as the channel cap."],
    same_as="channel_cap",
    refs=[("M5f", "end view"), ("M6", "plan"), ("FADERS", "close up"), ("U_MIX", "from above")],
    build=["Channel cap turned by 90 degrees."],
)
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["L.pitch.cap"].w,
            d=T["L.pitch.cap"].h,
            h=f_(16.30, "top of the cap"),
            color="#b9babb",
            finish="satin silver",
            line=False,
        )
    ),
    dims=dict(
        base_above_panel=f_(2.19, "gap under the cap"),
        shoulder_w=T["L.pitch.cap.shoulder"].w,
        shoulder_d=T["L.pitch.cap.shoulder"].h,
        top_w=T["L.pitch.cap.top"].w,
        top_d=T["L.pitch.cap.top"].h,
        waist_z=f_(8.2, "the flared skirt ends here"),
        end_rib_w=r_(1.0, "x 255.5 to 256.5", 0.1),
        stem_w=f_(1.2, "x 27.41 to 28.61"),
    ),
    profile=dict(
        kind="solids",
        what="height from the panel; both outlines from the drawing (the side one from the CUE MIX cap, the same moulding)",
        c="drw",
        src="M5f+M5r+M6",
        tol=0.2,
        solids=cap(PIW, PIN, [(8.25, 7.0), (7.75, 14.4), (6.75, 16.0), (4.0, 16.35)], 17.3, 12.5),
    ),
    look=dict(type="pitch_fader", cap_color="#b9babb", line=False),
    material="ABS (est)",
    colour="#b9babb",
    finish="satin silver paint",
    detail=[
        "The foot flares out toward the front and the rear; both broad faces are hollow like a saddle.",
        "A raised rib on each end runs over the edge onto the top.",
        "2016 version: black with white ribs.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=t_(100.0, "first to last line")),
    refs=[
        ("M5f", "front view"),
        ("M6", "plan"),
        ("JOGW", "cap close up"),
        ("TEASET", "left cap"),
        ("D3", "black version, 3000 px"),
    ],
    build=["Body shared by the two outlines, edges rounded.", "Rib on both ends."],
    unknown=["depth of the hollow"],
)
P.part(
    "cue_mix_cap",
    "CUE MIX fader cap (pitch cap turned by 90 degrees)",
    "fader_cap",
    dict(
        cap=dict(
            w=T["cuemix.cap"].w,
            d=T["cuemix.cap"].h,
            h=f_(16.30, "top of the cap"),
            color="#b9babb",
            finish="satin silver",
            line=False,
        )
    ),
    dims=dict(base_above_panel=r_(1.99, "gap under the cap"), stem_w=T["cuemix.lever"].w, stem_d=T["cuemix.lever"].h),
    profile=dict(
        kind="solids",
        what="as pitch_cap, turned by 90 degrees",
        c="drw",
        src="M5f+M5r+M6",
        tol=0.2,
        solids=turned(cap(PIW, PIN, [(8.25, 7.0), (7.75, 14.4), (6.75, 16.0), (4.0, 16.35)], 17.3, 12.5)),
    ),
    look=dict(type="crossfader", cap_color="#b9babb", line=False),
    material="ABS (est)",
    colour="#b9babb",
    finish="satin silver paint",
    motion=dict(kind="slide", axis="x", travel_mm=t_(20.0, "first to last line")),
    detail=["Same moulding as the pitch cap."],
    same_as="pitch_cap",
    refs=[
        ("M6", "plan"),
        ("M5r", "seen from behind"),
        ("POTS", "close up"),
        ("U_REAR3", "from behind"),
        ("XFSHOP", "the fader is sold on its own"),
    ],
    build=["Pitch cap turned by 90 degrees."],
)

# jog wheel
JR = [[73.96, 0.55], [64.79, 14.06], [64.3, 14.26], [63.6, 14.28], [62.07, 14.31], [60.48, 14.78]]


def scoop(k):
    a = math.radians(5.625 + 11.25 * k)
    u = lambda r, z: [r * math.sin(a), -r * math.cos(a), z]
    return dict(path=[u(71.55, 5.05), u(69.0, 8.75), u(66.5, 12.45), u(64.35, 15.6)], dia=4.2, cut=True)


P.part(
    "jog_rim",
    "Jog wheel, silver rim with finger grooves",
    "jog",
    dict(dia=T["L.jog"].w, h=f_(14.31, "top of the rim"), top_dia=T["L.jog.edge"].w),
    dims=dict(
        opening_dia=T["L.jog.ring"].w,
        rim_top_dia=f_(129.58, "cone at 14.06 mm"),
        groove_count=t_(32, "counted, one every 11.25 degrees", 0),
        first_groove_deg=t_(5.625, "from the rear edge", 0.3),
        groove_w=t_(4.2, "mean", 0.3),
        groove_r_outer=t_(71.8, "round outer end", 0.4),
        groove_z0=f_(3.0, "round lower end"),
        groove_z1=f_(13.9, "runs out into the top edge"),
        groove_depth=est(1.0, "soft hollow; far edge of the rim shows small dips", 0.5),
        gap_ring_w=t_(0.68, "jog to jog.ring"),
    ),
    profile=dict(
        kind="solids",
        what="ring turned from the front view, 32 round-ended grooves; height from the top face",
        c="drw",
        src="M5f+M6",
        tol=0.2,
        solids=[dict(rz=[[0, 0.3], [73.6, 0.3], [73.96, 0.55], [64.79, 14.06], [64.3, 14.26], [63.6, 14.31], [0, 14.31]])]
        + [scoop(k) for k in range(32)],
    ),
    look=dict(
        type="jog_wheel",
        style="jog scalloped",
        top_finish="black",
        top_color="#19191a",
        rim_color="#b4b5b7",
        hub_color="#c9cacb",
        scallops=32,
    ),
    material="ABS (est)",
    colour="#b4b5b7",
    finish="silver metallic paint, fine sparkle",
    detail=[
        "The side leans in from 147.9 mm at the foot to 129.6 mm at the top edge.",
        "32 grooves with a round lower end; at the top they notch the edge of the rim.",
        "Lit keys mirror in the paint; the wheel itself has no lamps.",
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.4, "the plate works as a touch switch in scratch mode", 0.4)
    ),
    refs=[
        ("M5f", "side view"),
        ("M6", "plan with 32 grooves"),
        ("JOGW", "2011 unit close up"),
        ("FADERS", "grooves very close"),
        ("D3", "3000 px"),
    ],
    build=["Turn the ring.", "Cut 32 round-ended grooves.", "Set the black plate in."],
    unknown=["depth of a groove"],
)
P.part(
    "jog_plate",
    "Jog wheel, black top plate",
    "jog",
    dict(dia=T["L.jog.edge"].w, h=f_(0.47, "rises above the rim"), top_dia=T["L.jog.plate"].w),
    dims=dict(
        edge_bevel_w=t_(1.7, "jog.edge to jog.plate"),
        hub_dish_dia=T["L.hub.ring"].w,
        hub_dish_floor_dia=T["L.hub"].w,
        hub_dish_depth=est(1.2, "dark dished ring round the metal disc", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="flat plate with bevelled edge and a dished ring round the middle; height from the top of the rim",
        c="drw",
        src="M5f+M6",
        tol=0.2,
        solids=[dict(rz=[[21.3, -1.3], [62.07, -1.3], [62.07, 0], [60.37, 0.47], [23.7, 0.47], [21.3, -0.75], [21.3, -1.3]])],
    ),
    look=dict(type="jog_plate"),
    material="plastic",
    colour="#19191a",
    finish="black with a leather-like grain; the edge and the dished ring are smooth and glossy",
    detail=["Plate, dished ring and metal disc turn together."],
    refs=[
        ("M6", "circles of the plate and the middle"),
        ("U_DECKR", "grain and dished ring"),
        ("D3", "grain, 3000 px"),
        ("JOGW", "whole wheel"),
    ],
    build=["Turned plate with bevel.", "Grain as a normal map.", "Smooth cone down to the metal disc."],
    unknown=["depth of the dished ring"],
)
P.part(
    "jog_hub",
    "Jog wheel, metal disc in the middle",
    "jog",
    dict(dia=T["L.hub"].w, h=est(0.6, "thin metal disc", 0.3)),
    dims=dict(edge_bevel=est(0.2, "fine bright edge", 0.1)),
    profile=dict(
        kind="revolve",
        rz=[[20.88, 0], [20.88, 0.4], [20.7, 0.6], [0, 0.6]],
        base="floor of the dished ring",
        c="drw",
        src="M6",
        tol=0.3,
    ),
    look=dict(type="jog_hub", metal=True),
    material="aluminium (est)",
    colour="#c9cacb",
    finish="turned face with fine circular lines: bow-tie highlight",
    detail=[
        "Plain disc without print on the 2011 version.",
        "2016 version: gloss black with a printed sign (a maker mark: leave blank).",
    ],
    refs=[("M6", "size"), ("JOGW", "2011 unit, highlight"), ("U_DECKR", "worn disc from above")],
    build=["Flat disc, anisotropic metal."],
    unknown=["thickness"],
)

# display and USB A
P.part(
    "display_window",
    "Display window: one gloss black panel per deck",
    "lens",
    dict(w=T["L.window"].w, d=T["L.window"].h, h=est(0.1, "flush", 0.1)),
    dims=dict(
        opening_w=T["L.window"].w,
        opening_d=T["L.window"].h,
        opening_corner_r=t_(2.0, "window"),
        clear_w=photo(103.3, "ORTHO", "opening of the inner frame", 0.6),
        clear_d=photo(29.1, "ORTHO", "opening of the inner frame", 0.6),
        clear_centre_dx=photo(0.5, "ORTHO", "to the right of the middle", 0.4),
        clear_centre_dy=photo(0.3, "ORTHO", "toward the player", 0.4),
        lcd_depth=photo(4.0, "D3", "display lies below the window", 1.5),
        edge_line_w=photo(0.35, "D3", "light line round the panel", 0.15),
    ),
    profile=dict(
        kind="solids",
        what="black panel with a clear opening; height from the top face",
        c="photo",
        src="ORTHO+D3",
        tol=0.6,
        solids=[
            dict(
                xy=[[-64.55, -22.5], [64.55, -22.5], [64.55, 22.5], [-64.55, 22.5]],
                holes=[[[-51.15, -14.25], [52.15, -14.25], [52.15, 14.85], [-51.15, 14.85]]],
                h=4.6,
                at=[0, 0, -4.5],
                colour="#0a0b0d",
            ),
            dict(box=[104, 30, 0.4], at=[0.5, 0.3, -4.9], colour="#15171b"),
        ],
    ),
    look=dict(type="window"),
    material="clear plastic, black print behind (est)",
    colour="#0a0b0d",
    finish="gloss",
    detail=[
        "The whole field is one gloss panel, flush, with a fine light edge line.",
        "The clear part shows a sunk frame with bevelled sides, bright on the right and the lower side, and the LCD in it.",
    ],
    refs=[
        ("M6", "outline"),
        ("D3", "left display at an angle, 3000 px"),
        ("USBP", "edge of the panel close up"),
        ("U_DECKR", "lit"),
    ],
    build=["Black panel with a clear opening, clear sheet over it.", "Bevelled inner frame 4 mm deep, LCD at its bottom."],
    unknown=["true depth of the LCD"],
)
P.part(
    "lcd",
    "LCD, white on deep blue",
    "display",
    dict(
        w=photo(98.3, "ORTHO", "lit field", 0.6), d=photo(24.1, "ORTHO", "lit field", 0.6), h=est(0.4, "face of the display", 0.3)
    ),
    look=dict(type="display", style="lcd segment", screen_color="#1236ff", text_color="#e8f0ff"),
    material="glass",
    colour="#1236ff",
    finish="blue backlight; off: grey-blue #8fa3c4",
    light=dict(colour="#1236ff", where="the whole field; segments white"),
    detail=[
        "Top row: TOTAL TRACK, Auto-CUE, REMAIN or ELAPSED, PITCH with a figure on the right.",
        "Second row: a bar of 20 arrow heads (time bar) over the track number and the large time 0:00:00 (minutes, seconds, frames).",
        "Third row: play or pause sign and a framed CUE on the left, a line of text in dot letters in the middle, AUTO BPM on the right.",
        "Bottom left: CD, USB or PC.",
    ],
    refs=[
        ("ORTHO", "all signs readable"),
        ("M8", "what each sign means"),
        ("U_DECKR", "real display, right deck"),
        ("D3", "left display, 3000 px"),
    ],
    build=["Emissive plane with a texture drawn from the list in detail."],
    unknown=["exact dot pitch of the text line"],
)
UA = [
    dict(inset=[[0, 0], [0, 0.15]], w=17.82, d=10.44, r=3.2, colour="#0b0b0c"),
    dict(box=[12.51, 5.13, 2.0], r=0.6, at=[0, 0, -1.9], colour="#b9bcc0", metal=True),
    dict(box=[11.6, 4.3, 3], r=0.4, at=[0, 0, -1.0], cut=True),
    dict(box=[10.51, 1.20, 1.2], at=[0, 0.67, -1.0], colour="#d8d4cc"),
]
P.part(
    "usb_a",
    "USB A socket in the top face",
    "socket",
    dict(w=T["L.usb.recess"].w, d=T["L.usb.recess"].h, h=est(0.15, "mouth level with the top face", 0.15)),
    dims=dict(
        opening_w=T["L.usb.recess"].w,
        opening_d=T["L.usb.recess"].h,
        opening_corner_r=t_(3.2, "usb.recess", 0.4),
        floor_w=T["L.usb.floor"].w,
        floor_d=T["L.usb.floor"].h,
        shell_w=T["L.usb.shell"].w,
        shell_d=T["L.usb.shell"].h,
        tongue_w=T["L.usb.tongue"].w,
        tongue_d=T["L.usb.tongue"].h,
        recess_depth=photo(2.0, "USBP+JOGW", "metal shell lies below the face", 0.7),
    ),
    profile=dict(
        kind="solids",
        what="sloping recess with the metal shell upright in it; height from the top face",
        c="drw",
        src="M6+USBP",
        tol=0.4,
        solids=[
            dict(
                xy=[[-9.6, -5.9], [9.6, -5.9], [9.6, 5.9], [-9.6, 5.9]],
                holes=[[[-6.4, -2.7], [6.4, -2.7], [6.4, 2.7], [-6.4, 2.7]]],
                h=0.6,
                at=[0, 0, -2.6],
                colour="#0b0b0c",
            ),
            dict(box=[12.51, 5.13, 2.3], r=0.6, at=[0, 0, -2.4], colour="#b9bcc0", metal=True),
            dict(box=[11.7, 4.35, 3], r=0.4, at=[0, 0, -1.9], cut=True),
            dict(box=[10.51, 1.20, 1.2], at=[0, 0.67, -1.9], colour="#e4e0d8"),
        ],
    ),
    look=dict(type="socket", style="usb_a"),
    material="steel shell, white tongue",
    colour="#0b0b0c",
    finish="black recess, bright shell",
    standard="USB 2.0 type A, upright",
    detail=["The recess has rounded corners and sloping sides.", "The tongue lies toward the player."],
    refs=[("M6", "recess, shell and tongue"), ("USBP", "close up"), ("TEASET", "left deck")],
    build=["Rounded recess with sloping sides.", "Steel shell and tongue."],
)

# sockets
JACK = lambda od, ind, bore, h, ring: dict(
    kind="solids",
    what="ring round the jack, height out of the panel",
    c="drw",
    src="M5f+M5r",
    tol=0.3,
    solids=[
        dict(
            rz=[
                [bore / 2, -4],
                [od / 2, -4],
                [od / 2, h - 0.5],
                [ind / 2, h],
                [bore / 2 + 0.5, h],
                [bore / 2, h - 0.6],
                [bore / 2, -4],
            ],
            **ring,
        ),
        dict(cyl=[bore, 0.3], at=[0, 0, -3.9], colour="#050505"),
    ],
)
P.part(
    "jack_635_front",
    "Jack 6.35 mm with a bright ring (front)",
    "socket",
    dict(dia=F["mic"].dia, protrude=photo(1.6, "D1", "ring stands out of the panel", 0.6)),
    dims=dict(bore_dia=F["mic.bore"].dia, ring_dia=F["mic.in"].dia),
    profile=JACK(9.49, 9.19, 6.3, 1.6, dict(colour="#d2d3d4", metal=True)),
    look=dict(type="socket", style="jack_635"),
    material="nickel-plated metal",
    colour="#d2d3d4",
    finish="bright ring",
    standard="6.35 mm TRS jack",
    refs=[("M5f", "MIC and headphone jack"), ("D1", "close-up, 3000 px"), ("U_FRONT", "2011 unit")],
    build=["Metal ring with a black bore."],
)
P.part(
    "jack_35",
    "Headphone jack 3.5 mm",
    "socket",
    dict(dia=F["hp35"].dia, protrude=photo(1.2, "D1", "ring stands out of the panel", 0.5)),
    dims=dict(bore_dia=F["hp35.bore"].dia, ring_dia=F["hp35.in"].dia),
    profile=JACK(7.49, 6.99, 3.6, 1.2, dict(colour="#141415")),
    look=dict(type="socket", style="jack_35"),
    material="black plastic",
    colour="#141415",
    finish="satin black",
    standard="3.5 mm TRS jack",
    refs=[("M5f", "front view"), ("D1", "close-up, 3000 px"), ("U_FRONT", "2011 unit")],
    build=["Black ring with a metal-lined bore."],
)
P.part(
    "jack_635_rear",
    "MIC 2 jack 6.35 mm (rear)",
    "socket",
    dict(dia=R["mic2"].dia, protrude=photo(3.0, "U_REAR3+U_REAR1", "against its 10 mm width", 1.0)),
    dims=dict(bore_dia=R["mic2.bore"].dia, ring_dia=R["mic2.in"].dia),
    profile=JACK(9.99, 9.19, 6.29, 3.0, dict(colour="#c4c5c6", metal=True)),
    look=dict(type="socket", style="jack_635"),
    material="nickel-plated metal",
    colour="#c4c5c6",
    finish="bright ring",
    standard="6.35 mm TRS jack",
    refs=[("M5r", "rear view"), ("U_REAR3", "unit B"), ("U_REAR2", "unit A")],
    build=["Metal ring with a black bore."],
    unknown=["exact height of the ring"],
)


def rca(id, name, c, word, refs):
    P.part(
        id,
        name,
        "socket",
        dict(dia=R["master_l"].dia, protrude=photo(9.0, "U_REAR3+U_REAR1", "against its 10.5 mm width", 1.5)),
        dims=dict(
            shell_dia=R["master_l.shell"].dia,
            insert_dia=R["master_l.ins"].dia,
            bore_dia=R["master_l.bore"].dia,
            collar_h=photo(1.5, "U_REAR3", "black collar", 0.7),
        ),
        profile=dict(
            kind="solids",
            what="height out of the panel",
            c="photo",
            src="U_REAR3+M5r",
            tol=1.0,
            solids=[
                dict(cyl=[10.49, 1.5], bevel=0.3, colour="#101011"),
                dict(
                    rz=[[1.75, 0.5], [4.145, 0.5], [4.145, 9.0], [3.645, 9.0], [3.645, 8.4], [1.75, 8.4], [1.75, 0.5]],
                    colour="#c9cacb",
                    metal=True,
                ),
                dict(rz=[[1.75, 1], [3.64, 1], [3.64, 8.7], [1.75, 8.7], [1.75, 1]], colour=c),
            ],
        ),
        look=dict(type="socket", style="rca", color=c),
        material="nickel-plated shell, coloured insert",
        colour=c,
        finish=f"bright shell, {word} insert",
        standard="RCA (phono) socket",
        refs=refs,
        build=["Shell with a coloured insert and a dark bore.", "Black collar at the foot."],
        unknown=["exact length"],
    )


rca(
    "rca_white",
    "RCA socket, white (left)",
    "#e6e6de",
    "white",
    [("M5r", "rear view"), ("U_REAR3", "unit B close up"), ("REARP", "review photo")],
)
rca(
    "rca_red",
    "RCA socket, red (right)",
    "#c01822",
    "red",
    [("M5r", "rear view"), ("U_REAR3", "unit B close up"), ("REARP", "review photo")],
)
P.part(
    "xlr_male",
    "XLR output socket, three pins",
    "socket",
    dict(dia=R["xlr_r"].dia, protrude=photo(1.0, "U_REAR2+RREAR", "round rim nearly level with the panel", 0.6)),
    dims=dict(
        rim_inner_dia=R["xlr_r.in"].dia,
        bore_dia=R["xlr_r.bore"].dia,
        pin_dia=est(2.4, "IEC 61076-2-103 contact", 0.2),
        pin_circle_dia=est(8.0, "usual contact circle", 0.6),
        key_w=r_(1.7, "notch at the top"),
    ),
    profile=dict(
        kind="solids",
        what="rim, dark bore and three pins; height out of the panel",
        c="drw",
        src="M5r+U_REAR2",
        tol=0.5,
        solids=[
            dict(
                rz=[[8.245, -9], [11.095, -9], [11.095, 0.7], [10.9, 1.0], [8.6, 1.0], [8.245, 0.6], [8.245, -9]],
                colour="#151516",
            ),
            dict(cyl=[16.6, 0.5], at=[0, 0, -9], colour="#0a0a0b"),
        ]
        + [
            dict(cyl=[2.4, 8], at=[x, y, -8.8], bevel=0.6, colour="#c9a24a", metal=True)
            for x, y in ((-4.0, 0), (4.0, 0), (0, 4.0))
        ],
    ),
    look=dict(type="socket", style="xlr_male"),
    material="black plastic, gold-plated pins",
    colour="#151516",
    finish="satin black",
    standard="XLR 3-pin male",
    detail=["Mounted from behind, held by two black screws on a slant (upper left and lower right as seen from behind)."],
    refs=[("M5r", "rear view"), ("U_REAR2", "both sockets with pins"), ("REARP", "review photo"), ("RREAR", "screw places")],
    build=["Round rim, dark bore, three pins."],
    unknown=["exact pin places"],
)
P.part(
    "usb_b",
    "USB B socket",
    "socket",
    dict(w=R["usb"].w, hgt=R["usb"].h, protrude=photo(0.8, "U_REAR3+U_REAR1", "steel shell just out of the panel", 0.5)),
    dims=dict(
        face_w=R["usb.face"].w,
        face_h=R["usb.face"].h,
        mouth_w=R["usb.mouth"].w,
        mouth_h=R["usb.mouth"].h,
        tongue_w=R["usb.tongue"].w,
        tongue_h=R["usb.tongue"].h,
    ),
    profile=dict(
        kind="solids",
        what="steel frame with a dark mouth, height out of the panel",
        c="drw",
        src="M5r",
        tol=0.3,
        solids=[
            dict(
                xy=[[-6.325, -5.69], [6.325, -5.69], [6.325, 5.69], [-6.325, 5.69]],
                holes=[[[-4.62, 4.32], [-4.62, -2.6], [-2.9, -4.32], [2.9, -4.32], [4.62, -2.6], [4.62, 4.32]]],
                h=3.8,
                at=[0, 0, -3],
                colour="#c4c5c6",
                metal=True,
            ),
            dict(box=[11, 10, 0.4], at=[0, 0, -3.4], colour="#0a0a0b"),
            dict(box=[5.9, 3.7, 3], at=[0, 0, -3.2], colour="#1a1a1b"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="steel shell",
    colour="#c4c5c6",
    finish="bright steel, black inside",
    standard="USB 2.0 type B",
    refs=[("M5r", "rear view"), ("U_REAR3", "unit B"), ("U_REAR1", "unit A")],
    build=["Steel frame, mouth with two cut corners at the top, black tongue."],
)
P.part(
    "iec_inlet",
    "Mains inlet IEC C14",
    "socket",
    dict(w=R["iec"].w, hgt=R["iec"].h, protrude=photo(1.8, "U_REAR1+U_REAR3", "raised rim", 0.7)),
    dims=dict(
        inner_w=R["iec.in"].w,
        inner_h=R["iec.in"].h,
        mouth_w=R["iec.mouth"].w,
        mouth_h=R["iec.mouth"].h,
        corner_r=r_(5.5, "iec", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="black rim with the six-sided mouth and three blades; height out of the panel",
        c="drw",
        src="M5r",
        tol=0.3,
        solids=[
            dict(inset=[[0, 0], [0, 1.2], [1.0, 1.8]], w=31.71, d=22.98, r=5.5),
            dict(
                xy=[
                    [-12.5, 2.9],
                    [-12.5, -7.0],
                    [-11.0, -8.49],
                    [11.0, -8.49],
                    [12.5, -7.0],
                    [12.5, 2.9],
                    [7.0, 8.49],
                    [-7.0, 8.49],
                ],
                h=30,
                at=[0, 0, -20],
                cut=True,
            ),
            dict(box=[27, 19, 0.5], at=[0, 0, -12], colour="#070708"),
        ]
        + [dict(box=[2.0, 5.5, 11], at=[x, y, -11.8], colour="#c4c5c6", metal=True) for x, y in ((-7.0, 0), (7.0, 0), (0, 2.0))],
    ),
    look=dict(type="socket", style="iec_c14"),
    material="black plastic",
    colour="#0f0f10",
    finish="satin black",
    standard="IEC 60320 C14",
    detail=[
        "The slanting corners of the mouth lie at the bottom; the earth blade is the lower one in the drawing.",
        "One black screw on each side.",
    ],
    refs=[("M5r", "rear view"), ("U_REAR1", "unit A"), ("U_REAR3", "unit B")],
    build=["Rounded rim, six-sided mouth, three blades."],
)
P.part(
    "power_button",
    "POWER push button",
    "button",
    dict(dia=R["power"].dia, h=photo(4.5, "U_REAR3+U_REAR1", "against its 18 mm width", 1.5)),
    dims=dict(
        ring_dia=R["power.ring"].dia,
        cap_dia=R["power.cap"].dia,
        face_dia=R["power.face"].dia,
        ring_h=photo(1.5, "U_REAR1", "black ring", 0.7),
    ),
    profile=dict(
        kind="solids",
        what="black ring and metal cap, height out of the panel",
        c="drw",
        src="M5r+U_REAR1",
        tol=0.8,
        solids=[
            dict(rz=[[0, 0], [8.995, 0], [8.995, 0.9], [8.55, 1.5], [7.6, 1.5], [0, 1.4]], colour="#101011"),
            dict(rz=[[0, 1], [7.295, 1], [7.295, 4.0], [6.645, 4.5], [0, 4.5]], colour="#b4b5b6", metal=True),
        ],
    ),
    look=dict(type="button", style="power", cap_color="#b4b5b6"),
    material="metal or silver plastic (est)",
    colour="#b4b5b6",
    finish="satin silver cap in a black ring, dark on/off sign",
    motion=dict(kind="push", axis="y", travel_mm=est(2.5, "latching mains switch", 1)),
    detail=[
        "Printed on/off sign: open circle 8.7 mm wide with an upright bar.",
        "The maker's 2016 render shows a screw on each side; both 2011 units have none.",
    ],
    refs=[("M5r", "rear view with the sign"), ("U_REAR1", "unit A"), ("U_REAR3", "unit B")],
    build=["Black ring, silver cap with a small bevel.", "Dark sign on the cap."],
    unknown=["whether the cap lights up"],
)
P.part(
    "ground_terminal",
    "Ground terminal, thumb nut",
    "terminal",
    dict(dia=R["gnd"].dia, protrude=photo(9.0, "U_REAR1+U_REAR3", "against its 8.1 mm width", 2.0)),
    dims=dict(
        hole_dia=R["gnd.hole"].dia,
        knurl_count=r_(36, "counted on half the edge", 6),
        collar_dia=photo(9.5, "U_REAR2", "serrated washer under the nut", 1.0),
    ),
    profile=dict(
        kind="solids",
        what="height out of the panel",
        c="photo",
        src="U_REAR1+M5r",
        tol=1.0,
        solids=[
            dict(cyl=[9.4, 1.2], colour="#8f9091", metal=True),
            dict(rz=[[1.35, 1.2], [4.05, 1.2], [4.05, 8.6], [3.7, 9.0], [1.35, 9.0], [1.35, 1.2]], colour="#b8b9ba", metal=True),
            dict(cyl=[2.7, 8.4], at=[0, 0, 0.4], colour="#6a6a6b", metal=True),
        ],
    ),
    look=dict(type="terminal", style="thumb_nut"),
    material="nickel-plated metal",
    colour="#b8b9ba",
    finish="bright, knurled side",
    standard="M3 or M4 thumb nut (est)",
    refs=[("M5r", "rear view, knurl"), ("U_REAR1", "unit A, sticks out"), ("U_REAR3", "unit B")],
    build=["Knurled cylinder on a screw stud.", "Toothed washer behind it."],
    unknown=["thread"],
)
P.part(
    "slide_switch",
    "Slide switch (STEREO/MONO, LINE/PHONO)",
    "switch",
    dict(w=R["sw_mono"].w, hgt=R["sw_mono"].h, protrude=photo(1.6, "U_REAR3", "slider just out of the panel", 0.7)),
    dims=dict(slider_w=R["sw_mono.slider"].w, slider_h=R["sw_mono.slider"].h, travel=r_(3.5, "free length of the slot", 0.5)),
    profile=dict(
        kind="solids",
        what="slot with the slider in its upper place; height out of the panel",
        c="drw",
        src="M5r",
        tol=0.3,
        solids=[
            dict(box=[5.0, 8.49, 0.15], colour="#050505"),
            dict(box=[4.0, 3.99, 1.6], at=[0, -1.77, 0], bevel=0.3, colour="#1c1c1d"),
        ],
    ),
    look=dict(type="switch", style="slide"),
    material="black plastic",
    colour="#1c1c1d",
    finish="satin black, ribbed slider",
    motion=dict(kind="slide", axis="z", positions=2),
    refs=[("M5r", "rear view"), ("U_REAR2", "both switches"), ("U_REAR3", "unit B")],
    build=["Dark slot, small ribbed slider in the upper half."],
    unknown=["ribs on the slider"],
)

# ---- placement: case --------------------------------------------------------------------------------------------------------
P.place("lower_shell", "case.lower", CX, CY, FOOT)
P.place("upper_shell", "case.upper", CX, CY, SEAM, parent="case.lower")
P.place("top_cover", "top.cover", CX, CY, H - 2.0, parent="case.upper", note="same moulding as the upper case half")
P.place(
    "mixer_cover",
    "mixer.cover",
    T["panel"].x,
    T["panel"].y,
    H - 1.42,
    parent="top.cover",
    note="flush; drawn .08 mm higher so that it shows",
)
P.place(
    "crossfader_cover",
    "mixer.crossfader_cover",
    photo(266.4, "ORTHO", "middle", 0.3),
    photo(271.2, "ORTHO", "middle", 0.3),
    H - 1.34,
    parent="mixer.cover",
    note="flush; drawn .16 mm higher so that it shows",
)
P.place("mic_panel", "front.panel", F["micpanel"].x, YF - 1.0, F["micpanel"].z, face="front", parent="case.lower")
P.place("rear_panel", "rear.panel", R["panel"].x, YR + 1.0, R["panel"].z, face="rear", parent="case.lower")
for s, x in BAYX.items():
    P.place(
        "disc_bezel",
        f"{s}.disc_bezel",
        F[s + ".disc.frame"].x,
        photo(284.0, "D2", "back of the frame", 1),
        F[s + ".disc.frame"].z,
        face="front",
        parent="case.lower",
    )
    P.place(
        "felt_lip",
        f"{s}.felt_lip",
        F[s + ".disc.slit"].x,
        photo(293.9, "REN", "slit plane", 0.8),
        F[s + ".disc.slit"].z,
        face="front",
        parent=f"{s}.disc_bezel",
    )
for x, y, n in FEET:
    P.place("foot", f"foot.{n}", f_(x, "foot"), u_(y, "foot centres, front pair and rear pair", 1.5), 0, parent="case.lower")
for x, y, n in WELLS:
    P.place(
        "case_screw", f"bottom.screw_{n}", u_(x), u_(y), est(20.0, "head deep in the well", 8), face="bottom", parent="case.lower"
    )
for i in (0, 1):
    P.place(
        "bay_screw",
        f"front.bay_screw_{i + 1}",
        F[f"bayscrew{i}"].x,
        u_(295.3, "both heads", 1.0),
        f_(45.4, "ceiling of the bay", 0.4),
        face="bottom",
        parent="case.lower",
    )
for i in (0, 1, 2):
    P.place(
        "bay_screw",
        f"rear.bay_screw_{i + 1}",
        R[f"bayscrew{i}"].x,
        est(8.0, "middle of the ceiling: not visible from behind", 4),
        r_(43.4, "ceiling of the bay", 0.5),
        face="bottom",
        parent="case.lower",
    )
rr_ = lambda v, tol=0.6: photo(v, "RREAR", "straight rear render laid on the drawing", tol)
for n, x, z in (
    ("xlr_right_upper", 394.4, 34.0),
    ("xlr_right_lower", 412.9, 13.3),
    ("xlr_left_upper", 366.0, 33.9),
    ("xlr_left_lower", 384.4, 13.3),
    ("master", 332.7, 26.4),
    ("aux", 295.9, 26.3),
    ("iec_left", 176.4, 22.9),
    ("iec_right", 136.5, 22.8),
):
    P.place("panel_screw", f"rear.screw_{n}", rr_(x), YR, rr_(z), face="rear", parent="rear.panel")
for i, x in enumerate((219.4, 233.5, 299.5, 313.4)):
    P.place(
        "crossfader_screw",
        f"mixer.crossfader_screw_{i + 1}",
        photo(x, "ORTHO", "middle of the head", 0.4),
        photo(271.2, "ORTHO", "middle of the head", 0.4),
        H + 0.12,
        parent="mixer.crossfader_cover",
        face="top",
    )
for s in "LR":
    j = T[s + ".jog"]
    P.place("jog_plate", s + ".jog_plate", j.x, j.y, H + 14.31, parent=s + ".jog")
    P.place("jog_hub", s + ".jog_hub", j.x, j.y, H + 13.75, parent=s + ".jog")
    P.place("display_window", s + ".display_window", T[s + ".window"].x, T[s + ".window"].y, H + 0, parent="top.cover")

# ---- placement: controls ------------------------------------------------------------------------------------------------------
NAMES = dict(L="Left deck", R="Right deck")
for s in "LR":
    g, dx, usb = NAMES[s], (0 if s == "L" else 290.02), ("USB A" if s == "L" else "USB B")
    P.put("jog_rim", s + ".jog", T[s + ".jog"], g, "Jog wheel", manual_ref="deck 8")
    P.put(
        "lcd",
        s + ".display",
        (photo(121.35 + dx, "ORTHO", "middle of the lit field", 0.4), photo(41.85, "ORTHO", "middle of the lit field", 0.4)),
        g,
        "Display",
        h_seat=-4.4,
    )
    P.put("usb_a", s + ".usb", T[s + ".usb.recess"], g, f"{usb} socket", label=usb, manual_ref="deck 2")
    P.put("track_knob", s + ".track", T[s + ".track"], g, "TRACK knob", label="TRACK", manual_ref="deck 4")
    for k, w, n in (("prog", "PROG", 18), ("mode", "MODE", 19), ("time", "TIME", 20), ("source", "SOURCE", 3)):
        P.put("key_small", f"{s}.{k}", T[f"{s}.{k}"], g, w, cap_text=w, manual_ref=f"deck {n}")
    P.put("key_small", s + ".folder", T[s + ".folder"], g, "Back (folder)", cap_icon="folder", manual_ref="deck 5")
    P.put("key_small", s + ".range", T[s + ".range"], g, "Pitch range", cap_text="%", label="RANGE", manual_ref="deck 14")
    for k, w in (("loop_in", "IN"), ("loop_out", "OUT"), ("reloop", "RELOOP STUTTER")):
        P.put(
            "key_loop",
            f"{s}.{k}",
            T[f"{s}.{k}"],
            g,
            {"IN": "Loop in", "OUT": "Loop out"}.get(w, "Reloop / stutter"),
            cap_text=w,
            manual_ref="deck 17",
        )
    P.put("key_big", s + ".cue", T[s + ".cue"], g, "CUE", cap_text="CUE", manual_ref="deck 7")
    P.put("key_big", s + ".play", T[s + ".play"], g, "Play / pause", cap_icon="play_pause", light="#2a55ff", manual_ref="deck 6")
    for k, n in (("reverse", 11), ("brake", 12), ("scratch", 9), ("search", 10)):
        P.put("key_round", f"{s}.{k}", T[f"{s}.{k}"], g, k.capitalize(), cap_text=k.upper(), manual_ref=f"deck {n}")
    P.put("key_round_black", s + ".tap", T[s + ".tap"], g, "TAP", cap_text="TAP", manual_ref="deck 13")
    P.put("key_round_black", s + ".eject", T[s + ".eject"], g, "Eject", cap_icon="eject", manual_ref="deck 1")
    P.put("key_bend", s + ".bend_minus", T[s + ".bend_minus"], g, "Pitch bend -", cap_text="-", manual_ref="deck 16")
    P.put("key_bend", s + ".bend_plus", T[s + ".bend_plus"], g, "Pitch bend +", cap_text="+", manual_ref="deck 16")
    q = T[s + ".pitch.slot"]
    P.put(
        "pitch_cap",
        s + ".pitch",
        (q.x, t_(182.93, "middle line")),
        g,
        "Pitch fader",
        slot=dict(x=q.x, y0=q.y0, y1=q.y1, w=q.w),
        scale=dict(y0=132.93, y1=232.93, lines=19),
        manual_ref="deck 15",
    )
    for k, w in (
        ("cd", "CD"),
        ("usba", "USB A"),
        ("usbb", "USB B"),
        ("midi", "MIDI PC"),
        ("6", "6%"),
        ("12", "12%"),
        ("25", "25%"),
    ):
        P.put("led", f"{s}.led_{k}", T[f"{s}.led.{k}"], g, f"{w} lamp", label=w)
    P.put("led", s + ".led_pitch", T[s + ".led.pitch"], g, "Pitch zero lamp")
CH = (("ch1", "CH1", "Channel 1"), ("ch3", "CH3", "Channel 3"), ("ch2", "CH2", "Channel 2"))
P.put("mixer_knob", "cue_gain", T["cue_gain"], "Mixer", "CUE GAIN", label="CUE GAIN", manual_ref="mixer 11")
P.put("mixer_knob", "master", T["master"], "Mixer", "MASTER", label="MASTER", manual_ref="mixer 1")
q = T["cuemix.slot"]
P.put(
    "cue_mix_cap",
    "cue_mix",
    (t_(265.98, "middle line"), q.y),
    "Mixer",
    "CUE MIX",
    slot=dict(y=q.y, x0=q.x0, x1=q.x1, w=q.h),
    orientation="horizontal",
    label="CUE MIX",
    manual_ref="mixer 10",
)
for c, w, g in CH:
    for k, n in (("gain", 2), ("treble", 3), ("mid", 4), ("bass", 5)):
        P.put("mixer_knob", f"{k}_{c}", T[f"{k}_{c}"], g, k.upper(), label=k.upper(), manual_ref=f"mixer {n}")
    P.put("toggle", f"switch_{c}", T[f"switch_{c}"], g, "Input switch", manual_ref="mixer 6")
    P.put("key_mixer_cue", f"cue_{c}", T[f"cue_{c}"], g, "CUE", label="CUE", manual_ref="mixer 7")
    q = T[f"fader_{c}.slot"]
    P.put(
        "channel_cap",
        f"fader_{c}",
        (q.x, t_(218.39, "middle of the scale")),
        g,
        "Channel fader",
        slot=dict(x=q.x, y0=q.y0, y1=q.y1, w=q.w),
        scale=dict(y0=195.88, y1=240.90, lines=10),
        label=w,
        manual_ref="mixer 8",
    )
q = T["xf.slot"]
P.put(
    "crossfader_cap",
    "crossfader",
    (q.x, q.y),
    "Mixer",
    "Crossfader",
    slot=dict(y=q.y, x0=q.x0, x1=q.x1, w=q.h),
    orientation="horizontal",
    manual_ref="mixer 9",
)
for m, side in ((0, "left"), (1, "right")):
    for i in range(7):
        P.put(
            "meter_led",
            f"meter_{side}_{i + 1}",
            T[f"meter{m}.{i}"],
            "Mixer",
            f"Master level {side}, lamp {i + 1} from the top",
            manual_ref="mixer 12",
        )
fr = dict(face="front", face_y=289.0)
rr = dict(face="rear", face_y=16.8)
for k, w, n in (("mic_gain", "GAIN", 13), ("mic_bass", "BASS", 14), ("mic_treble", "TREBLE", 15)):
    P.put("mic_knob", f"front.{k}", F[k], "Front", f"Microphone {w.lower()}", label=w, manual_ref=f"panel {n}", **fr)
P.put("jack_635_front", "front.mic", F["mic"], "Front", "Microphone input", label="MIC", manual_ref="panel 12", **fr)
P.put("jack_35", "front.headphones_35", F["hp35"], "Front", "Headphones 3.5 mm", manual_ref="panel 11", **fr)
P.put("jack_635_front", "front.headphones_635", F["hp635"], "Front", "Headphones 6.35 mm", manual_ref="panel 11", **fr)
P.put("xlr_male", "rear.xlr_right", R["xlr_r"], "Rear", "Balanced output right", label="RIGHT", manual_ref="panel 4", **rr)
P.put("xlr_male", "rear.xlr_left", R["xlr_l"], "Rear", "Balanced output left", label="LEFT", manual_ref="panel 4", **rr)
P.put(
    "slide_switch", "rear.stereo_mono", R["sw_mono"], "Rear", "Stereo / mono switch", label="STEREO", manual_ref="panel 10", **rr
)
P.put("slide_switch", "rear.line_phono", R["sw_line"], "Rear", "Line / phono switch", label="LINE", manual_ref="panel 7", **rr)
for k, w, n in (("master", "MASTER", 5), ("master2", "MASTER 2", 5), ("aux", "AUX IN", 6)):
    P.put("rca_white", f"rear.{k}_left", R[k + "_l"], "Rear", f"{w} left", label="L", manual_ref=f"panel {n}", **rr)
    P.put("rca_red", f"rear.{k}_right", R[k + "_r"], "Rear", f"{w} right", label="R", manual_ref=f"panel {n}", **rr)
P.put("ground_terminal", "rear.ground", R["gnd"], "Rear", "Ground terminal", label="GND", manual_ref="panel 8", **rr)
P.put("jack_635_rear", "rear.mic2", R["mic2"], "Rear", "Microphone 2 input", label="MIC 2", manual_ref="panel 9", **rr)
P.put("usb_b", "rear.usb", R["usb"], "Rear", "USB to the computer", label="USB", manual_ref="panel 3", **rr)
P.put("power_button", "rear.power", R["power"], "Rear", "Power", label="POWER", manual_ref="panel 1", **rr)
P.put("iec_inlet", "rear.mains", R["iec"], "Rear", "Mains inlet", manual_ref="panel 2", **rr)

# ---- print: decks (white and light grey on black) ----------------------------------------------------------------------------
WH, BK = "#e2e2e0", "#1c1c1d"
tx = lambda s, x0, y0, x1, y1, c=WH, **k: P.text(s, [round(x0, 2), y0, round(x1, 2), y1], src=k.pop("src", "M6"), color=c, **k)


def line(pts, w, c=WH, face="top", src="M6", **k):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_line" if len(pts) == 2 else "printed_path",
        [min(xs), min(ys), max(xs), max(ys)],
        src,
        face=face,
        points=[[round(a, 2), round(b, 2)] for a, b in pts],
        line_mm=w,
        color=c,
        **k,
    )


for s in "LR":
    dx = 0 if s == "L" else 290.02
    mx = (lambda a, b: (a, b)) if s == "L" else (lambda a, b: (532.04 - b, 532.04 - a))
    m1 = (lambda a: a) if s == "L" else (lambda a: 532.04 - a)
    for w, a, y0, b, y1 in (
        (("USB A" if s == "L" else "USB B"), 27.4, 31.9, 34.6, 34.2),
        ("CD", 27.6, 39.5, 30.9, 41.8),
        ("USB A", 27.8, 45.5, 35.2, 47.8),
        ("USB B", 27.8, 51.5, 35.5, 53.8),
        ("MIDI PC", 27.6, 57.5, 37.9, 59.8),
        ("6%", 27.6, 82.0, 32.1, 84.4),
        ("12%", 27.8, 88.0, 33.6, 90.5),
        ("25%", 27.6, 94.0, 33.9, 96.4),
        ("100%", 10.6, 88.2, 18.1, 90.6),
        ("RANGE", 23.2, 112.5, 31.8, 114.9),
        ("-%", 11.9, 132.0, 15.9, 134.0),
        ("+%", 11.9, 232.0, 15.8, 233.9),
        ("PITCH BEND", 20.1, 259.3, 35.8, 261.8),
    ):
        x0, x1 = mx(a, b)
        tx(w, x0, y0, x1, y1)
    line([(m1(a), b) for a, b in ((22.7, 83.1), (20.4, 83.1), (19.5, 84.0), (19.5, 94.2), (20.4, 95.1), (22.7, 95.1))], 0.35)
    P.print(
        "printed_lines",
        [*mx(16.84, 38.94)][:1] + [132.57] + [*mx(16.84, 38.94)][1:] + [233.28],
        "M6",
        points=[
            [round(q, 2), y, round(q2, 2), y]
            for y in (132.93, 182.93, 232.93)
            for a, b in ((16.84, 26.2), (29.85, 38.94))
            for q, q2 in [mx(a, b)]
        ],
        line_mm=0.7,
        color=WH,
    )
    P.print(
        "printed_lines",
        [*mx(18.2, 37.6)][:1] + [138.4] + [*mx(18.2, 37.6)][1:] + [227.5],
        "M6",
        points=[
            [round(q, 2), round(132.93 + 100 / 18 * i, 2), round(q2, 2), round(132.93 + 100 / 18 * i, 2)]
            for i in range(1, 18)
            if i != 9
            for a, b in ((18.2, 26.2), (29.85, 37.6))
            for q, q2 in [mx(a, b)]
        ],
        line_mm=0.25,
        color=WH,
    )
    for w, a, y0, b, y1 in (
        ("SEAMLESS LOOP", 111.0, 103.9, 132.8, 106.5),
        ("TRACK", 174.3, 71.3, 183.0, 73.6),
        ("PUSH TO", 174.4, 99.5, 183.4, 101.1),
        ("ENTER", 175.4, 101.5, 182.5, 103.1),
        ("ID3 TAG", 116.3, 83.8, 126.4, 86.3),
    ):
        tx(w, a + dx, y0, b + dx, y1)
    P.print("printed_fill", [108.6 + dx, 84.1, 112.1 + dx, 85.6], "M6", color=WH, note="flat bar: sign of the MODE side")
    line([(112.8 + dx, 84.9), (115.4 + dx, 84.9)], 0.3)
    line([(127.0 + dx, 84.9), (129.8 + dx, 84.9)], 0.3)
    P.print("printed_dots", [130.4 + dx, 83.8, 132.6 + dx, 86.0], "M6", points=[[131.5 + dx, 84.9]], dot_mm=2.2, color=WH)
    for sgn, x0 in ((1, 168.6), (-1, 188.8)):
        X = lambda v: round(x0 + sgn * v + dx, 2)
        P.print(
            "printed_icon",
            [min(X(0), X(4.0)), 71.0, max(X(0), X(4.0)), 73.5],
            "M6",
            icon="previous track" if sgn > 0 else "next track",
            color=WH,
            outlines=[
                [[X(0), 71.0], [X(0.55), 71.0], [X(0.55), 73.5], [X(0), 73.5]],
                [[X(0.7), 72.25], [X(2.3), 71.0], [X(2.3), 73.5]],
                [[X(2.4), 72.25], [X(4.0), 71.0], [X(4.0), 73.5]],
            ],
        )
    c = T[s + ".track"]
    P.print(
        "printed_arc",
        [c.x - 12.6, c.y - 12.6, c.x + 12.6, c.y - 4],
        "M6",
        centre=[c.x, c.y],
        r_outer=12.6,
        arcs=[dict(a0=-68, a1=68, w0=0, w1=0.4)],
        color=WH,
    )
    for sgn in (-1, 1):
        P.print(
            "printed_icon",
            sorted([float(c.x) + sgn * 10.9, float(c.x) + sgn * 12.7])[:1]
            + [80.9]
            + sorted([float(c.x) + sgn * 10.9, float(c.x) + sgn * 12.7])[1:]
            + [83.6],
            "M6",
            icon="arrow head",
            color=WH,
            outline=[[round(float(c.x) + sgn * a, 2), b] for a, b in ((12.7, 80.9), (10.6, 81.7), (11.5, 83.6))],
        )
    line(
        [(a + dx, b) for a, b in ((152.3, 77.7), (158.8, 77.7), (159.8, 78.5), (162.8, 86.8), (163.7, 87.6), (168.0, 87.6))], 0.35
    )
    for a, b, y0, y1 in (
        (f"{s}.prog", f"{s}.mode", 75.1, 80.1),
        (f"{s}.mode", f"{s}.time", 75.1, 80.1),
        (f"{s}.time", f"{s}.folder", 75.1, 80.1),
        (f"{s}.loop_in", f"{s}.loop_out", 95.5, 100.4),
        (f"{s}.loop_out", f"{s}.reloop", 95.5, 100.4),
        (f"{s}.cue", f"{s}.play", 273.4, 282.3),
    ):
        x0, x1 = float(T[a + ".hole"].x1) + 0.35, float(T[b + ".hole"].x0) - 0.35
        step = 1.0
        n, m = int((x1 - x0) / step), int((y1 - y0) / (step / 2))
        P.print(
            "printed_dots",
            [x0, y0, x1, y1],
            "M6",
            points=[
                [round(x0 + 0.5 + step * i + (step / 2 if j % 2 else 0), 2), round(y0 + step / 2 * j + 0.25, 2)]
                for j in range(m)
                for i in range(n)
                if x0 + 0.5 + step * i + (step / 2 if j % 2 else 0) < x1 - 0.2
            ],
            dot_mm=0.5,
            color="#c9cac9",
            note="halftone patch: rows of small dots, every second row set off by half a step",
        )
    x0, x1 = mx(196.0, 202.1)
    P.brand(
        [x0, 10.9, x1, 111.9],
        "M6",
        f'maker lettering and product name along the {"left" if s == "L" else "right"} edge of the mixer plate, white, reading {"upward" if s == "L" else "downward"}',
    )
    # words on the keys
    kt = lambda w, id, a, y0, b, y1, c=WH: P.text(w, [round(a, 2), y0, round(b, 2), y1], src="M6", color=c, on=f"{s}.{id}")
    kt("SOURCE", "source", *[v for v in (mx(23.0, 32.0)[0], 68.6, mx(23.0, 32.0)[1], 71.1)])
    kt("%", "range", mx(25.7, 29.4)[0], 105.0, mx(25.7, 29.4)[1], 108.3)
    kt("PROG", "prog", 91.1 + dx, 76.4, 97.8 + dx, 78.9)
    kt("MODE", "mode", 109.1 + dx, 76.4, 115.9 + dx, 78.9)
    kt("TIME", "time", 126.6 + dx, 76.4, 132.5 + dx, 78.9)
    kt("TAP", "tap", 62.6 + dx, 86.0, 69.6 + dx, 89.5)

# ---- print: mixer (black on silver) -----------------------------------------------------------------------------------------
mt = lambda w, a, y0, b, y1, **k: tx(w, a, y0, b, y1, BK, **k)
mt("CUE GAIN", 219.7, 42.5, 232.1, 45.0)
mt("MASTER", 300.1, 43.3, 312.0, 46.0)
mt("CUE MIX", 259.1, 44.3, 272.6, 47.1)
mt("CUE", 254.2, 42.0, 257.8, 43.5)
mt("MASTER", 271.7, 41.7, 280.3, 43.6)
P.print(
    "printed_lines",
    [255.6, 32.8, 276.4, 41.4],
    "M6",
    points=[[x, 32.8, x, 41.4] for x in (255.98, 265.98, 275.98)],
    line_mm=0.65,
    color=BK,
)
for x0, x1, src in ((215.3, 237.2, "M6"), (255.3, 277.2, "POTS+U_MIX"), (294.9, 316.9, "M6")):
    line([(x0, 48.3), (x1, 48.3)], 0.8, BK, src=src)
mt("CD", 217.3, 58.2, 220.6, 60.2)
mt("PC", 231.1, 58.2, 234.5, 60.3)
mt("AUX", 256.3, 58.0, 261.4, 60.1)
mt("MIC2", 269.4, 58.1, 276.0, 60.3)
mt("CD", 297.4, 58.2, 300.6, 60.3)
mt("PC", 311.1, 58.2, 314.5, 60.3)
for kx, ky, lo, hi in [(226.02, 31.21, "MIN", "MAX"), (306.02, 31.21, "MIN", "MAX")]:
    mt(lo, kx - 9.1, 40.3, kx - 5.6, 41.8)
    mt(hi, kx + 5.9, 40.3, kx + 9.9, 41.8)
for kx in (226.02, 266.02, 306.02):
    mt("MIN", kx - 9.2, 83.2, kx - 5.6, 84.7)
    mt("MAX", kx + 5.9, 83.2, kx + 9.9, 84.7)
    mt("GAIN", kx - 3.1, 83.4, kx + 2.9, 85.8)
    mt("TREBLE", kx - 4.9, 109.6, kx + 4.7, 112.1)
    mt("MID", kx - 2.5, 133.7, kx + 2.4, 136.4)
    mt("BASS", kx - 3.5, 158.2, kx + 3.4, 160.8)
    mt("CUE", kx - 2.7, 176.4, kx + 2.5, 178.8)
    for y in (108.7, 133.7, 158.0):
        mt("-28dB", kx - 11.0, y, kx - 5.6, y + 1.7)
        mt("+10dB", kx + 5.7, y, kx + 11.7, y + 1.7)
mt("CH1", 223.6, 184.3, 228.3, 186.7)
mt("CH3", 263.2, 184.4, 268.5, 186.8)
mt("CH2", 302.9, 184.4, 308.3, 186.8)
mt("0dB", 239.4, 105.0, 242.8, 106.7)
mt("0dB", 289.2, 105.0, 292.5, 106.7)
mt("MASTER", 242.3, 136.7, 249.5, 138.4)
mt("LEFT", 244.0, 138.9, 247.8, 140.5)
mt("MASTER", 282.3, 136.7, 289.5, 138.4)
mt("RIGHT", 283.3, 138.9, 288.6, 140.5)
for n in ["cue_gain", "master"] + [f"{k}_{c}" for c in ("ch1", "ch3", "ch2") for k in ("gain", "treble", "mid", "bass")]:
    c = T[n]
    box = [c.x - 10.5, c.y - 10.5, c.x + 10.5, c.y + 10.5]
    P.print(
        "printed_ticks",
        box,
        "M6",
        centre=[c.x, c.y],
        r0=7.2,
        r1=9.45,
        marks=[[sg * a, 0.3] for a in (22.5, 45, 67.5, 90, 112.5, 134, 139.3, 144.5) for sg in (1, -1)],
        color=BK,
    )
    P.print(
        "printed_ticks", box, "M6", centre=[c.x, c.y], r0=7.2, r1=10.4, marks=[[0, 0.65], [150.7, 0.8], [-150.7, 0.8]], color=BK
    )
for x in (226.02, 266.02, 306.02):
    P.print(
        "printed_lines",
        [x - 12.6, 195.48, x + 12.4, 241.3],
        "M6",
        points=[
            [round(a, 2), y, round(b, 2), y]
            for y in (195.88, 205.88, 240.90)
            for a, b in ((x - 12.6, x - 2.0), (x + 2.0, x + 12.4))
        ],
        line_mm=0.8,
        color=BK,
    )
    P.print(
        "printed_lines",
        [x - 12.4, 200.7, x + 12.3, 236.0],
        "M6",
        points=[
            [round(a, 2), y, round(b, 2), y]
            for y in (200.89, 210.89, 215.89, 220.89, 225.89, 230.89, 235.89)
            for a, b in ((x - 12.4, x - 2.0), (x + 2.0, x + 12.3))
        ],
        line_mm=0.25,
        color=BK,
    )
ph = lambda v, how=None, tol=0.6: photo(v, "U_MIX", how, tol)
P.print(
    "printed_lines",
    [243.0, 261.2, 289.0, 281.4],
    "M6+U_MIX",
    points=[q for x in (243.27, 265.87, 288.26) for q in ([x, 261.2, x, 269.3], [x, 273.3, x, 281.4])],
    line_mm=0.7,
    color=BK,
    on="mixer.crossfader_cover",
    note="x from the drawing, lengths from the photo: on the real plate all lines end inside its edge",
)
P.print(
    "printed_lines",
    [247.6, 263.0, 283.9, 279.6],
    "M6+U_MIX",
    points=[
        q
        for x, h in (
            (247.74, 8.35),
            (252.2, 7.15),
            (256.73, 6.1),
            (261.2, 5.1),
            (270.2, 5.1),
            (274.73, 6.1),
            (279.2, 7.15),
            (283.74, 8.35),
        )
        for q in ([x, round(271.3 - h, 2), x, 269.3], [x, 273.3, x, round(271.3 + h, 2)])
    ],
    line_mm=0.25,
    color=BK,
    on="mixer.crossfader_cover",
)

# ---- print: front, rear, ends, underside ----------------------------------------------------------------------------------------
fx = lambda w, a, z0, b, z1, **k: P.text(w, [a, z0, b, z1], src="M5f", face="front", color=WH, **k)
for w, a, z0, b, z1 in (
    ("GAIN", 213.1, 35.9, 218.7, 37.9),
    ("BASS", 232.9, 35.9, 238.9, 37.9),
    ("TREBLE", 251.8, 35.9, 260.1, 37.9),
    ("MIC", 277.4, 32.6, 281.4, 34.8),
    ("MIN", 208.6, 17.5, 211.2, 18.9),
    ("MAX", 221.1, 17.5, 223.9, 18.9),
    ("-15dB", 227.0, 17.5, 231.4, 18.9),
    ("+15dB", 241.1, 17.5, 245.7, 18.9),
    ("-15dB", 247.0, 17.5, 251.4, 18.9),
    ("+15dB", 261.1, 17.5, 265.8, 18.9),
):
    fx(w, a, z0, b, z1)
fl = lambda pts, w=0.3: line(pts, w, WH, "front", "M5f")
fl([(219.7, 37.0), (232.0, 37.0)])
fl([(240.0, 37.0), (250.8, 37.0)])
fl([(261.3, 37.0), (279.2, 37.0), (279.5, 36.7), (279.5, 36.0)])
fl([(299.02, 31.3), (299.02, 35.2), (304.3, 35.2)])
fl([(311.2, 35.2), (316.52, 35.2), (316.52, 32.2)])
P.print("printed_icon", [305.3, 32.9, 310.2, 37.6], "M5f", face="front", icon="headphones", color=WH)
for k in ("mic_gain", "mic_bass", "mic_treble"):
    c = F[k]
    box = [c.x - 9.0, c.z - 9.0, c.x + 9.0, c.z + 9.0]
    P.print(
        "printed_ticks",
        box,
        "D1+M5f",
        face="front",
        centre=[c.x, c.z],
        r0=6.4,
        r1=8.0,
        marks=[[sg * a, 0.3] for a in (22.5, 45, 67.5, 90, 112.5, 134, 139.3, 144.5) for sg in (1, -1)],
        color=WH,
    )
    P.print(
        "printed_ticks",
        box,
        "D1+M5f",
        face="front",
        centre=[c.x, c.z],
        r0=6.4,
        r1=8.9,
        marks=[[0, 0.7], [150.7, 0.8], [-150.7, 0.8]],
        color=WH,
    )
P.brand([213.5, 54.0, 299.5, 73.0], "M5f", "maker lettering on the front wall, white, about 86 x 19 mm", face="front")
bx = lambda w, x0, z0, x1, z1, src="M5r": P.text(w, [x0, z0, x1, z1], src=src, face="rear", color=WH)
for w, a, z0, b, z1 in (
    ("RIGHT", 400.4, 7.8, 406.6, 9.7),
    ("LEFT", 372.7, 7.8, 377.2, 9.7),
    ("BALANCED OUTPUT", 376.7, 4.2, 401.8, 6.6),
    ("STEREO", 352.8, 23.4, 360.1, 25.3),
    ("MONO", 353.7, 10.8, 359.4, 12.7),
    ("MASTER", 336.0, 8.6, 346.9, 10.8),
    ("MASTER 2", 316.7, 8.6, 330.1, 10.8),
    ("AUX IN", 300.4, 8.6, 309.2, 10.8),
    ("L", 348.1, 31.9, 349.0, 33.6),
    ("L", 330.1, 31.9, 331.0, 33.6),
    ("L", 311.1, 31.9, 312.0, 33.6),
    ("R", 347.8, 17.9, 349.1, 19.7),
    ("R", 329.8, 17.9, 331.2, 19.7),
    ("R", 310.8, 17.9, 312.2, 19.7),
    ("LINE", 283.6, 23.4, 287.6, 25.2),
    ("PHONO", 282.0, 10.6, 289.0, 12.6),
    ("MIC 2", 266.0, 8.4, 273.6, 10.8),
    ("GND", 260.7, 32.1, 264.7, 33.9),
    ("USB", 243.2, 24.4, 248.2, 26.6),
    ("POWER", 198.2, 32.8, 207.7, 35.1),
):
    bx(w, a, z0, b, z1)
bx("AC IN 100V-240V", 145.8, 6.9, 166.1, 8.9, "U_REAR1")
bx("50-60Hz 60W", 147.9, 4.2, 164.1, 6.1, "U_REAR1")
for x in (341.55, 323.55, 304.55):
    P.print(
        "printed_fill",
        [x - 1.15, 24.1, x + 1.15, 27.5],
        "M5r",
        face="rear",
        color=WH,
        note="white link between the L and the R socket",
    )
P.print(
    "printed_icon",
    [254.9, 31.1, 259.1, 35.4],
    "M5r",
    face="rear",
    icon="earth",
    color=WH,
    outlines=[
        [[256.85, 32.8], [257.15, 32.8], [257.15, 35.4], [256.85, 35.4]],
        [[254.9, 32.5], [259.1, 32.5], [259.1, 32.8], [254.9, 32.8]],
        [[255.6, 31.8], [258.4, 31.8], [258.4, 32.1], [255.6, 32.1]],
        [[256.2, 31.1], [257.8, 31.1], [257.8, 31.4], [256.2, 31.4]],
    ],
)
P.brand([200.0, 54.4, 332.0, 76.5], "M5r", "maker lettering on the rear wall, white", face="rear")
P.brand([104.0, 57.0, 190.0, 73.0], "D2+JOGW", "maker lettering on the right end wall, white", face="right")
P.brand([104.0, 57.0, 190.0, 73.0], "TEASET+D3", "maker lettering on the left end wall, white", face="left")
# the kit has no print list for the underside: the print is a flat piece of its own, the stickers too
UW = [
    ("CAUTION", 275.5, 95.5, 294.5, 98.6),
    ("RISK OF ELECTRIC SHOCK / DO NOT OPEN", 271.0, 100.2, 297.0, 103.8),
    ("WARNING / AVIS: shock hazard, English and French, eight lines", 253.0, 104.5, 314.5, 122.8),
    ("THE APPARATUS SHALL NOT BE EXPOSED TO DRIPPING OR SPLASHING ... (two lines)", 189.9, 125.3, 314.2, 131.2),
    ("THIS DIGITAL APPARATUS DOES NOT EXCEED THE CLASS B LIMITS ... (two lines)", 189.9, 133.4, 314.2, 139.6),
    ("THIS DEVICE COMPLIES WITH PART 15 OF THE FCC RULES ... (three lines)", 189.9, 141.8, 314.2, 150.9),
    ("CLASS 1 LASER PRODUCT", 285.3, 156.0, 311.6, 158.2),
    ("MADE IN TAIWAN", 229.8, 118.6, 249.5, 121.0),
]
UF = [
    ("caution frame", 252.0, 94.4, 315.5, 123.5),
    ("frame, liquids", 188.9, 124.5, 315.0, 131.9),
    ("frame, radio noise", 188.9, 132.7, 315.0, 140.3),
    ("frame, FCC part 15", 188.9, 141.0, 315.0, 151.6),
    ("laser frame", 282.4, 153.1, 314.5, 161.1),
]
UX, UY = 252.2, 110.8


def ring(x0, y0, x1, y1, t=0.35):
    R4 = lambda e: [
        [round(UX - q, 2), round(v - UY, 2)] for q, v in ((x1 - e, y0 + e), (x0 + e, y0 + e), (x0 + e, y1 - e), (x1 - e, y1 - e))
    ]
    return dict(xy=R4(0), holes=[R4(t)], h=0.03)


P.part(
    "underside_print",
    "White print on the underside",
    "label",
    dict(w=u_(126.6), d=u_(100.6), h=est(0.03, "ink", 0.02)),
    profile=dict(
        kind="solids",
        what="only the frames; seen from below with the rear edge up, x to the right and y down from the middle of the field",
        c="photo",
        src="UNDER",
        tol=1.0,
        solids=[ring(*q[1:]) for q in UF],
    ),
    look=dict(type="label"),
    material="screen print",
    colour="#d5d6d4",
    finish="matt white",
    printed=[f"{w}: x {x0} to {x1}, y {y0} to {y1}" for w, x0, y0, x1, y1 in UW]
    + [f"{w}, line .3 mm: x {x0} to {x1}, y {y0} to {y1}" for w, x0, y0, x1, y1 in UF]
    + [
        "maker lettering and product name, two lines, x 205.5 to 304.5, y 60.5 to 91.0: leave blank",
        "four approval marks in a row (FCC, C-Tick with a number, CE, crossed-out bin), x 189.4 to 250.2, y 105.0 to 115.5",
        "electric shock and attention triangles left and right of the word CAUTION",
    ],
    detail=["The words read with the rear edge up; places are those of the unit (x from the left end, y from the rear edge)."],
    refs=[("UNDER", "whole print, readable")],
    build=["Decal with the frames and words of the list."],
    unknown=["exact letter shapes"],
)
P.part(
    "date_sticker",
    "White date sticker",
    "label",
    dict(w=u_(30.0), d=u_(7.1), h=est(0.1, "paper sticker", 0.05)),
    dims=dict(corner_r=est(1.0, "read by eye", 0.5)),
    look=dict(type="label"),
    material="paper or film (est)",
    colour="#e9e9e4",
    finish="matt white, black print",
    printed=["month and year in capitals, one line 4 mm high"],
    refs=[("UNDER", "sticker under the laser frame")],
    build=["Thin rectangle with one line of text."],
)
P.part(
    "serial_sticker",
    "White barcode sticker",
    "label",
    dict(w=u_(70.0), d=u_(14.6), h=est(0.1, "paper sticker", 0.05)),
    dims=dict(corner_r=est(1.0, "read by eye", 0.5)),
    look=dict(type="label"),
    material="paper or film (est)",
    colour="#ecebe4",
    finish="matt white, black print",
    printed=["bar code across the upper two thirds", "one line with the serial number: use made-up characters"],
    refs=[("UNDER", "sticker beside the middle screw well")],
    build=["Thin rectangle with a bar code and one line of text."],
)
P.place("underside_print", "bottom.print", UX, UY, FOOT, rot=180, face="bottom", parent="case.lower")
P.place("date_sticker", "bottom.date_sticker", u_(299.5), u_(166.0), FOOT, rot=180, face="bottom", parent="case.lower")
P.place("serial_sticker", "bottom.serial_sticker", u_(279.4), u_(179.1), FOOT, rot=180, face="bottom", parent="case.lower")

# ---- cameras, gaps, brief ----------------------------------------------------------------------------------------------------------
P.camera_file("REN", "work/cam-angle.json")
P.camera_file("D1", "work/cam-detail1.json")
P.camera_file("D2", "work/cam-detail2.json")
P.camera_file("D3", "work/cam-detail3.json")
P.gaps = [
    "No picture straight onto either end wall: the outline comes from the front drawing, the hand grip from the underside photo and two solved views of the right end; the left end is its mirror image (checked on the review photo from the front left).",
    "No picture of the inside and no service manual: wall thicknesses are estimates.",
    "Colours of the level lamps when lit are not shown in any picture.",
    "How far the rear sockets stand out is read from two unsolved photos, about 1 to 2 mm.",
    "The 2016 all-black version uses the same moulds; only colours and print differ (see identity.colours and the notes of the pieces).",
]
P.brief = dict(
    summary="Two slot-in CD and USB players with a three-channel mixer in one case, 532 x 300 x 100 mm: satin black case, silver mixer plate, silver jog rims.",
    start_from="The case halves, then the black top face with its openings, then the silver mixer plate; the controls after that. Other Numark players look alike but share no part with it as far as the pictures show.",
    new_shapes=[
        "Silver jog rim with 32 round-ended finger grooves, black grained plate and a bare metal disc in the middle.",
        "Case with cut-away hand grips at both ends, a socket bay behind and a control bay in front.",
        "Gloss black disc bays with a shallow funnel and felt lips.",
        "Saddle-shaped pitch cap, straight channel cap, both with a rib on each end.",
        "Ribbed mixer knob with a raised pointer rib that runs from the foot over the edge to the middle.",
    ],
)
P.play = [
    "SOURCE: CD, USB A, USB B or MIDI PC for each deck; the lamp beside the word shows which.",
    "TRACK knob: turn to choose, push to enter; the folder key goes back.",
    "CUE, PLAY/PAUSE: transport. REVERSE, BRAKE: effects of the playback. SCRATCH, SEARCH: what the jog wheel does.",
    "IN, OUT, RELOOP/STUTTER: seamless loop.",
    "% key: pitch range 6, 12, 25 or 100 percent. TAP: tempo by hand.",
    "PITCH BEND - and +: nudge.",
    "Channels 1 and 2 are the two decks (CD or PC), channel 3 is AUX or MIC 2.",
    "GAIN, TREBLE, MID, BASS, CUE and fader per channel; the crossfader blends channels 1 and 2.",
    "CUE GAIN and CUE MIX: headphones. MASTER: output level.",
    "Front: GAIN, BASS and TREBLE of the microphone, microphone jack, two headphone jacks.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
