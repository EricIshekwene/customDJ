"""DDJ-SB3 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet(
    "pioneer-dj-ddj-sb3",
    raw=os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), "pioneer-dj-ddj-sb3"),
    kit=KIT,
)
M, Q = "manual/DDJ-SB3_DRI1533A_manual.pdf", "manual/DDJ-SB3_DRH1498A_quickstart_manual.pdf"
P.source("M6", M, page=6, title="Operating instructions p.6: top view drawing", tag="drw", tol=0.4)
P.source("M9f", M, page=9, title="Operating instructions p.9: front view drawing", tag="drw", tol=0.2)
P.source("M9r", M, page=9, title="Operating instructions p.9: rear view drawing", tag="drw", tol=0.2)
P.source("M7", M, page=7, title="Operating instructions p.7: what the deck controls do")
P.source("M8", M, page=8, title="Operating instructions p.8: what the mixer controls do")
P.source("Q10", Q, page=10, title="Quick start guide p.10: specifications")
P.source("HERO", "BD509848-E891-41DB-ADE4-FBA6B29BAD76.png", title="Maker render, three-quarter view, 3510 px")
P.source("FRONT", "6DC2DD4B-F740-4C02-B8F1-51D9688E8C43.png", title="Maker render, high front view, 3509 px")
P.source("REAR", "0DB14DA0-5BA8-426B-9953-C54EDA835CDF.png", title="Maker render, rear view, 3500 px")
P.source("JOG", "F90D263F-92A1-4745-93F1-07BD9E03DF91.jpg", title="Maker close-up, jog from above")
P.source("JOGEDGE", "1526F523-D643-4412-8463-F67AAAAF857A.jpg", title="Maker close-up, jog edge and pad keys")
P.source("MIC", "0CAF515C-31BC-474E-8DBD-F3125D27F2B6.jpg", title="Maker close-up, MIC input at the rear")
P.source("MIX", "F55A44BD-E349-4A45-B3C9-5F43C1049FCD.jpg", title="Maker close-up, mixer at an angle")
P.source("ANGLE", "A99535FE-E8F3-44A7-86F4-363066D5A6D8.jpg", title="Maker picture, three-quarter view on a wall")
P.source("FLAT", "m_pioneer-sb3-top-down-flat-v2-xl.jpg", title="Serato hardware page, straight-on top view, 1800 px")
P.source("TOPANGLE", "m_pioneer-sb3-top-down-angle-v2-xl.jpg", title="Serato hardware page, three-quarter view, 1800 px")
P.source(
    "KNOBSHOP",
    url="https://www.bax-shop.co.uk/dj-gear-replacement-parts/pioneer-spareparts-daa1324-rotary-knob-for-ddj-200-ddj-400-ddj-sb3-ddj-rb-ddj-sb2",
    title="Spare part DAA1324 rotary knob: fits DDJ-SB3",
    kind="page",
)
P.source("UNDER", "ebayimg_s-l1600_e55bf8.jpg", title="Used unit, the whole underside straight on, 1600 px")
P.source("ENDL", "yimg_i-img1200x801-17905895685115ycwasx16802.jpg", title="Used unit, left end at desk level")
P.source("ENDR", "yimg_i-img1200x801-179058956849685b9ce616802.jpg", title="Used unit, right end at desk level")
P.source(
    "SB2X",
    "service/DDJ-SB2.pdf",
    page=2,
    title="DDJ-SB2 service manual pages 27 to 29: exploded view and parts list (predecessor, built the same way)",
    tag="drw",
    tol=5,
)
P.source("FOOTSHOP", "bigcommerce_foot-rubber-11__68547.1556868808.jpg", title="Spare part VEB1349, rubber foot of the DDJ-SB2")
P.source("SCREWSHOP", "bigcommerce_screw-48__34059.1556868456.jpg", title="Spare part BPZ30P100FTB, case screw of the DDJ-SB2")
P.source("REARU", "yimg_i-img1200x801-17905895289624uivne5269.jpg", title="Used unit, rear, 1200 px")
P.source(
    "SB2SM",
    url="https://pliki.elektroda.pl/1015002,pioneer_ddj-sb2_rrv4626_dj_controller.html",
    title="DDJ-SB2 service manual RRV4626 (predecessor): exploded view and parts list",
    kind="page",
)
T, F, R = P.drawing("work/top.json", "M6"), P.drawing("work/front.json", "M9f"), P.drawing("work/rear.json", "M9r")

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(482.6, "Q10"), T["F7"].h
H = F["F144"].z1
FOOT = F["F145"].h
DX = float(T["F3779"].x - T["F3404"].x)
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-SB3",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2018, "M6", "manual (c) 2018"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black DDJ-SB3", "silver DDJ-SB3-S", "black and gold DDJ-SB3-N"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(1.0, "M6", "F7.r"),
    published=dict(
        width_mm=pub(482.6, "Q10"),
        depth_mm=pub(272.4, "Q10", "includes the rear jacks and the mic knob"),
        height_mm=pub(58.5, "Q10", "desk to knob pointer"),
        weight_kg=pub(2.1, "Q10"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=F["F11"].z1,
        end_chamfer=dict(
            run_mm=drw(29.5, "M9f", "F144"),
            rise_mm=drw(16.9, "M9f", "F144"),
            note="both ends are cut away below: straight from (29.5, 1.28) to (0, 18.15), corner radii about 3 mm",
        ),
    ),
    feet=dict(
        count=5,
        dia_mm=10,
        square_mm=9.8,
        centres_mm=[[47.1, 17.2], [435.6, 17.2], [241.3, 133.8], [47.1, 250.5], [435.6, 250.5]],
        note="square rubber feet, one in each corner and one in the middle; read off a straight photo of the underside",
    ),
    engine=dict(
        body_color="#141415",
        face_color="#161617",
        top_color="#1b1b1d",
        legend_color="#d9d9d9",
        legend_dim_color="#a9a9a9",
        top_roughness=0.42,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[0, 185.7], finish="dark brushed print"),
        dict(id="mixer", x=[185.7, 296.9], finish="smooth gloss black", color="#0b0b0c"),
        dict(id="deck_right", x=[296.9, 482.6], finish="dark brushed print"),
    ],
    seams=[dict(x=185.7), dict(x=296.9)],
)
P.materials = [
    dict(
        part="top cover",
        material="ABS (est)",
        finish="decks: dark brushed-metal print, hairlines run left to right; mixer: smooth gloss black",
        color="#1b1b1d",
        src="FLAT",
    ),
    dict(part="bottom case", material="ABS (est)", finish="fine matt texture", color="#161617", src="REAR"),
    dict(
        part="jog plate", material="printed metal-look plate", finish="spun metal, circular hairlines", color="#8d8d8d", src="JOG"
    ),
]
P.specs = dict(
    power="USB bus, DC 5 V 500 mA",
    audio="24 bit / 44.1 kHz",
    weight_kg=2.1,
    jog="touch top",
    pads="16, not velocity sensitive (est)",
    software="Serato DJ Lite",
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MASTER out, RCA pair", count=1),
    dict(panel="rear", what="MIC in, 6.35 mm TS jack", count=1),
    dict(panel="front", what="PHONES, 3.5 mm stereo mini jack", count=1),
]
P.check("body depth plus rear parts", T["F7"].h - T["F0"].y0, 272.4, "Q10", 0.5)
P.check("case height without feet: drawing against the straight rear render", 37.73, 38.23, "REAR", 1.5)
P.check(
    "foot height: drawing against the straight rear render (1.89 there; with it the unit would be 59.35 high, published 58.5, so the drawing is kept)",
    1.29,
    1.89,
    "REAR",
    50,
)
P.check("overall height", R["F0"].z1 if "F0" in R.F else 58.36, 58.5, "Q10", 0.5)
P.check("body depth on the Serato straight-on picture", 267.61, 267.33, "FLAT", 0.5)

# ---- chassis pieces ------------------------------------------------------------------------------------------------------
UP = drw(4.3, "M9f", "F149 top edge to the top face")
PL = lambda i: [[p[0], round(p[1], 2)] for p in F[i].pts]
UX, UY = photo(2.86, "UNDER", "joint line of the bottom plate, from the outer edge, both ends", 0.4), photo(
    2.59, "UNDER", "joint line of the bottom plate, from the outer edge, front and rear", 0.4
)
P.part(
    "bottom_case",
    "Case shell: four walls with the rim",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        bottom_opening_w=W - UX * 2,
        bottom_opening_d=D - UY * 2,
        pocket_w=W - T["F8"].x0 * 2,
        pocket_d=D - T["F8"].x0 * 2,
        pocket_depth=est(2.0, "as deep as the cover is thick", 0.7),
        rim_edge_r=est(0.8, "read by eye on the three-quarter render", 0.4),
        end_chamfer_run=drw(29.5, "M9f", "F144"),
        end_chamfer_rise=drw(16.9, "M9f", "F144"),
        wall_panel_inset_top=UP,
        wall_panel_inset_bottom=drw(4.25, "M9f", "F149"),
        wall_panel_inset_ends=drw(4.24, "M9f", "F149"),
        wall_panel_step_width=drw(1.36, "M9f", "F149 to F151"),
        wall_panel_step_depth=photo(
            0.3,
            "HERO+FRONT",
            "the step looks 1.5 mm wide at the far end and 1.0 at the near end, 1.0 at both from the middle",
            0.15,
        ),
    ),
    profile=dict(
        kind="outline_xz",
        what="front elevation of the body, extruded along the depth",
        pts=simplify(PL("F144"), 0.05),
        c="drw",
        src="M9f",
        tol=0.2,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#161617",
    finish="fine matt texture on the walls, smooth panel sunk into the front and rear wall",
    detail=[
        "Front and rear walls carry a flat panel that follows the body outline 4.2 to 4.3 mm in from the edge; a 1.36 mm wide step runs round it.",
        "Both lower ends are cut away at 30 degrees, so the body seems to float at the sides.",
        "It is open below: the bottom plate is a piece of its own, let in between the walls; a dark joint runs round it 2.6 to 2.9 mm inside the outer edge.",
    ],
    refs=[
        ("M9f", "front outline"),
        ("REAR", "wall panel, step and cut-away ends"),
        ("HERO", "front wall and right end"),
        ("UNDER", "joint line between the walls and the bottom plate"),
        ("ENDL", "left end wall"),
    ],
    build=[
        "Extrude the front outline along the full depth.",
        "Cut the pocket for the top cover (pocket_w, pocket_d, pocket_depth) and round the rim edge.",
        "Bevel the vertical edges 1 mm.",
        "Cut the panel step into the front and rear walls.",
        "Open it from below (bottom_opening_w, bottom_opening_d) for the bottom plate.",
    ],
    unknown=["how thick the walls are behind their lower edge", "draft of the front and rear walls"],
)
PLX, PLY = photo(3.0, "FLAT", "from the case edge to the plate, the same on all four sides", 0.25), photo(
    3.0, "FLAT", "from the case edge to the plate, the same on all four sides", 0.25
)
P.part(
    "top_cover",
    "Top cover",
    "plate",
    dict(w=W - PLX * 2, d=D - PLY * 2, h=est(2.0, "usual wall of a moulded cover", 0.7)),
    dims=dict(
        mixer_panel_x0=drw(185.7, "M6", "seam line"),
        mixer_panel_x1=drw(296.9, "M6", "seam line"),
        case_rim_w=T["F8"].x0,
        gap_w=photo(0.8, "FLAT", "dark gap between the case rim and the plate", 0.2),
        bevel_run=est(0.8, "read by eye on the three-quarter render", 0.4),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#1b1b1d decks, #0b0b0c mixer",
    finish="decks brushed print, mixer gloss",
    detail=[
        "Two fine seams at x 185.7 and 296.9 split the plate into deck, mixer, deck.",
        "It is let into the case: the case shows a 2.1 mm wide rim all round, then a dark gap 0.8 mm wide, then the plate.",
    ],
    refs=[
        ("M6", "outline, seams and every opening"),
        ("FLAT", "brushed decks and gloss mixer"),
        ("HERO", "plate, gap and case rim at the right end"),
    ],
    build=[
        "Flat plate with a small top bevel (bevel_run).",
        "Cut one opening for every control from assembly.json.",
        "Brushed texture runs along x.",
    ],
    unknown=["true thickness"],
)
# underside, read off the straight photo: camera solved on the joint line all round and the drawn feet (work/cam-below.json, 0.3 mm)
WELLS = [
    (446.4, 15.8),
    (298.3, 15.8),
    (33.0, 16.2),
    (220.4, 82.8),
    (107.5, 83.8),
    (304.3, 132.2),
    (181.4, 132.2),
    (447.7, 138.3),
    (35.3, 132.3),
    (448.0, 249.2),
    (375.6, 259.0),
    (293.9, 248.4),
    (176.4, 255.4),
    (107.4, 258.9),
    (33.2, 250.4),
]
RUN, RISE, LEAN = 29.5, 16.87, (0.4964, 0.8681)  # the cut-away end: run and rise, and which way it faces
up = lambda e: RISE * (RUN - e) / RUN  # height of the sloping end above the flat underside, e mm in from the end
PA, PB, TH = float(W) / 2 - 2.86, float(W) / 2 - RUN, 2.5
plate = [
    [-PA, up(2.86)],
    [-PB, 0],
    [PB, 0],
    [PA, up(2.86)],
    [PA, up(2.86) + 2.88],
    [PB - 0.66, TH],
    [-PB + 0.66, TH],
    [-PA, up(2.86) + 2.88],
]
grip = lambda q: [
    dict(
        box=[97.1, 30.1, 12],
        r=3.8,
        at=[q * (float(W) / 2 - 13.05) - q * -LEAN[0] * 2, 0.4, up(13.05) - LEAN[1] * 2],
        axis=[-q * LEAN[0], 0, LEAN[1]],
        cut=True,
    )
]
floor = lambda q: [
    dict(
        pts=[
            [q * PA, up(2.86) + 3.2],
            [q * (float(W) / 2 - 26.6), up(26.6) + 3.2],
            [q * (float(W) / 2 - 26.6), up(26.6) + 5.2],
            [q * PA, up(2.86) + 5.2],
        ],
        d=100,
        at=[0, 0.4, 0],
    )
]
groove = lambda q: [
    dict(
        box=[68.7, 1.5, 6],
        at=[q * (float(W) / 2 - e) + q * LEAN[0] * 4.5, 0.2, up(e) + 3.2 - LEAN[1] * 4.5],
        axis=[-q * LEAN[0], 0, LEAN[1]],
        cut=True,
    )
    for e in (8.1, 14.1, 19.9)
]
P.part(
    "bottom_plate",
    "Bottom plate with the sloping ends and two hand grips",
    "panel",
    dict(w=W - UX * 2, d=D - UY * 2, h=drw(16.9, "M9f", "F144 slope") + est(1.2, "thickness", 0.5)),
    dims=dict(
        flat_w=W - drw(29.5, "M9f", "F144") * 2,
        thickness=est(2.5, "usual wall of a moulded chassis", 0.7),
        screw_well_dia=photo(7.8, "UNDER", "mean of 15", 0.2),
        screw_well_depth=est(9.5, "black in every photo", 4),
        foot_frame_w=photo(10.6, "REAR", "raised frame round each foot", 0.3),
        grip_y0=photo(85.7, "UNDER", "rear edge, the same at both ends", 0.5),
        grip_y1=photo(182.8, "UNDER", "front edge, the same at both ends", 0.5),
        grip_reach=photo(26.2, "UNDER", "inner edge, from the end of the unit", 0.5),
        grip_corner_r=photo(3.8, "UNDER", "inner corners", 0.6),
        grip_depth=photo(3.2, "UNDER", "the joint line runs 3.18 and 3.21 mm higher inside the grips", 0.6),
        groove_from_end=[photo(e, "UNDER", "mean of both ends", 0.5) for e in (8.1, 14.1, 19.9)],
        groove_y0=photo(99.7, "UNDER", "rear end of the grooves", 0.4),
        groove_y1=photo(168.4, "UNDER", "front end of the grooves", 0.4),
        groove_w=photo(1.5, "UNDER", "width of the dark lines", 0.4),
        groove_depth=est(1.5, "dark, depth not visible", 0.7),
    ),
    profile=dict(
        what="flat plate whose ends rise at 30 degrees, screw wells, grips; heights from the flat underside",
        c="photo",
        src="UNDER",
        tol=0.4,
        solids=[dict(pts=plate, d=float(D) - 2 * 2.59)]
        + [dict(cyl=[9.6, 10.5], at=[x - float(W) / 2, y - float(D) / 2, 0.5]) for x, y in WELLS]
        + [dict(cyl=[7.8, 10.5], at=[x - float(W) / 2, y - float(D) / 2, -1], cut=True) for x, y in WELLS]
        + grip(1)
        + grip(-1)
        + floor(1)
        + floor(-1)
        + groove(1)
        + groove(-1),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#161617",
    finish="fine matt texture",
    detail=[
        "15 round screw wells, 7.8 mm wide and so deep that no screw head is seen.",
        "Each sloping end has a hand grip: a field 97 mm long and 3.2 mm deep with three grooves along the depth of the unit.",
        "White print behind the middle line, right of the centre as seen from below: rating plate with the maker lettering at x 210 to 272, y 30 to 105; address, approval marks and serial label at x 68 to 200, y 30 to 105. Leave the maker lettering blank.",
        "Vents: none.",
    ],
    refs=[
        ("UNDER", "whole underside"),
        ("SB2X", "piece 36, chassis DNK6471 of the predecessor: the same kind of plate with sloping ends, feet and screws"),
    ],
    build=[
        "Prism from the outline, along the depth.",
        "Cut the 15 wells and close them with a black floor.",
        "Cut the two grips, set their floor 3.2 mm deeper and cut the three grooves.",
        "Set the feet in their frames.",
    ],
    unknown=["ribs on the inside", "depth of the wells"],
)
P.part(
    "foot",
    "Rubber foot, square",
    "foot",
    dict(w=drw(9.8, "M9f", "F145.w", 0.2), d=photo(9.8, "UNDER", "as deep as it is wide", 0.4), h=FOOT),
    dims=dict(
        hollow_dia=photo(3.9, "FOOTSHOP", "round hollow in the middle of the sole, 0.4 of the width", 0.5),
        corner_r=est(0.4, "sharp corners", 0.2),
        top_bevel=est(0.5, "edge of the sole", 0.2),
    ),
    profile=dict(
        what="square block, heights from the desk up; the sole has a round hollow",
        c="photo",
        src="FOOTSHOP",
        tol=0.4,
        solids=[
            dict(inset=[[0.5, 0], [0, 0.5], [0, float(FOOT)]], w=9.8, d=9.8, r=0.4),
            dict(cyl=[3.9, 1.0], at=[0, 0, -0.5], cut=True),
        ],
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0d",
    finish="matt",
    detail=[
        "Square, with a round hollow in the middle of the sole.",
        "It stands in a raised frame 10.6 mm wide.",
        "The middle foot ends 0.4 mm higher than the outer ones on the rear render.",
    ],
    refs=[
        ("M9f", "three feet across, 9.8 mm wide"),
        ("REAR", "feet from behind"),
        ("UNDER", "five square feet"),
        ("FOOTSHOP", "the foot on its own"),
    ],
    build=["Square block with a small bevel round the sole.", "Round hollow in the sole."],
    unknown=["depth of the hollow"],
)
P.part(
    "case_screw",
    "Case screw, 3 x 10 mm, tapping",
    "screw",
    dict(dia=photo(6.4, "SCREWSHOP", "head 2.1 to 2.3 times as wide as the 3 mm thread", 0.4), h=est(2.0, "low round head", 0.4)),
    look=dict(type="screw"),
    dims=dict(thread_dia=drw(3.0, "SB2X", "BPZ30P100: 3 mm", 0.1), length=drw(10.0, "SB2X", "BPZ30P100: 10 mm", 0.3)),
    material="steel",
    colour="#121213",
    finish="black",
    refs=[
        ("SCREWSHOP", "the screw on its own"),
        ("SB2X", "piece 45, screw BPZ30P100FTB, from below"),
        ("UNDER", "15 screw wells"),
    ],
    build=["Pan head with a cross recess, deep in its well."],
    unknown=["how deep the head sits"],
)
P.part(
    "side_badge",
    "Raised lettering block on each end",
    "label",
    dict(w=photo(85.8, "HERO", "right end laid flat through the solved camera", 0.5), hgt=F["F148"].h, protrude=F["F148"].w),
    look=dict(type="label"),
    material="moulded into the case",
    colour="#161617",
    finish="as the case",
    refs=[("M9f", "stands 0.8 mm proud, z 21.0 to 33.0"), ("ENDR", "right end"), ("ENDL", "left end, the same lettering")],
    build=["Leave as a blank zone: it is maker lettering."],
)

# ---- control pieces ------------------------------------------------------------------------------------------------------
KN = F.revolve("F4", axis=102.85, base=H)
LV = R["F6"].z1 - R["F6"].z0
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(dia=F["F4"].w - 3.2, skirt_dia=F["F4"].w, h=F["F4"].z1 - H, top_dia=drw(9.1, "M9f", "F4 flat top")),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#101012", body_color="#0c0c0d", ribs=12),
    dims=dict(
        collar_dia=F["F104"].w,
        collar_h=F["F104"].z1 - H,
        knob_underside_above_panel=F["F4"].z0 - H,
        skirt_h=drw(1.0, "M9f", "F4 lower step"),
        body_dia_bottom=drw(11.95, "M9f", "F4 at 4.3 mm"),
        body_dia_top=drw(10.4, "M9f", "F4 at 18 mm"),
        body_top_above_panel=F["F4"].z1 - H,
        pointer_w=F["F11"].w,
        pointer_rises_above_cap=F["F11"].z1 - F["F4"].z1,
        pointer_len=T["F1035"].y1 - T["F1035"].y0 + (T["F1036"].h),
        flute_pitch_deg=drw(30, "M6", "F1067 to F1082", 1),
        flute_bottom_radius=drw(5.98, "M6", "F1148"),
        cap_flat_radius=drw(4.33, "M6", "F1067"),
    ),
    profile=dict(kind="revolve", rz=KN, base="top face; the skirt starts 1.3 mm above it", c="drw", src="M9f", tol=0.2),
    material="plastic",
    colour="#0c0c0d",
    finish="satin black, top face spun, white pointer",
    maker_part="DAA1324",
    detail=[
        "12 shallow flutes from 4.3 mm up to the top chamfer.",
        "White pointer rib 1.2 mm wide runs from the centre of the top, over the edge and down the side.",
        "A fixed black collar 14.1 mm wide and 1.5 mm high stands on the panel under the knob.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M6", "end marks at 210 and 150 degrees", 3)),
    mount="push fit on a 6 mm shaft (est)",
    refs=[
        ("M9f", "side profile, F4 and F11"),
        ("M6", "plan with flutes and pointer"),
        ("MIX", "nine knobs close up"),
        ("KNOBSHOP", "the spare part itself"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 12 round flutes at 30 degree steps.",
        "Add the pointer rib.",
        "Place the collar under it.",
    ],
    unknown=["shaft bore"],
)
P.part(
    "browse_knob",
    "Browse encoder knob",
    "encoder",
    dict(dia=R["F103"].w, h=R["F103"].z1 - H, ring_dia=T["F2638"].w),
    look=dict(type="encoder", style="encoder_small fluted", cap_color="#101012", ribs=12),
    dims=dict(
        top_dia=drw(10.4, "M9r", "F103 below the chamfer"),
        chamfer=drw(0.56, "M9r", "F103"),
        base_ring_dia=drw(14.2, "M9r", "F114 to F107"),
        base_ring_h=R["F114"].z1 - H,
    ),
    profile=dict(kind="revolve", rz=R.revolve("F103", axis=241.39, base=H), base="top face", c="drw", src="M9r", tol=0.2),
    material="plastic",
    colour="#0c0c0d",
    finish="satin black, spun top, no pointer",
    detail=["12 flutes.", "Sits in a 17.2 mm recessed ring."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[("M9r", "side profile, F103"), ("M6", "plan"), ("HERO", "knob and its ring")],
    build=["Revolve the profile.", "Cut 12 flutes.", "Add the recess ring."],
    unknown=["detents per turn", "depth of the ring"],
)

OFF = "Off, the edge is neutral light grey (about #a6a6a6), the lettering dark grey; the colour comes only from the light."


def key(id, name, outer, inner, top, style, colour, finish, refs, light=None, crown=0.45, src_h="M9r", **kw):
    if light:
        kw["detail"] = kw.get("detail", []) + [OFF]
    a, b = T[outer], T[inner]
    P.part(
        id,
        name,
        kw.pop("kind", "button"),
        dict(dict(w=b.w, d=b.h, h=top, corner_r=b.r if "corner_r" in b.d else est(0.6, "drawn small")), **kw.pop("size", {})),
        dims=dict(
            opening_w=a.w,
            opening_d=a.h,
            opening_corner_r=drw(1.15, "M6", f"{outer}.r"),
            top_bevel=drw(crown, src_h, "corner of the elevation"),
        ),
        look=dict(
            dict(type="button", style=style),
            hole=dict(w=plain(a.w), d=plain(a.h)),
            **({"light": light} if light else {}),
            **kw.pop("look", {}),
        ),
        colour=colour,
        finish=finish,
        material=kw.pop("material", "translucent plastic with a printed top"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        refs=refs,
        build=["Rounded box with a small top bevel.", "Cut the opening in the cover 0.6 to 0.9 mm larger all round."]
        + kw.pop("build", []),
        light=dict(colour=light, where="edge band and lettering glow; the printed top stays dark") if light else None,
        **kw,
    )


KH, KF = R["F13"].z1 - H, F["F14"].z1 - H
low = lambda h, tol=0.3: photo(
    h, "HERO", "the top edge matched at this height on the solved three-quarter render", tol
)  # keys that the elevations do not show
key(
    "key_fx",
    "Framed key (FX 1-3, KEY LOCK)",
    "F2741",
    "F2742",
    KH,
    "framed",
    "red edge, black top",
    "gloss print",
    [("M6", "plan"), ("M9r", "height, F13 F35 F38"), ("HERO", "red body and dark top")],
    "#f0283c",
)
key(
    "key_master",
    "Framed key (headphones MASTER)",
    "F2369",
    "F2370",
    low(0.8, 0.3),
    "framed",
    "amber edge, black top",
    "gloss print",
    [("M6", "plan"), ("MIX", "amber key")],
    "#f59a1c",
)
key(
    "key_cue_small",
    "Small square key (headphones CUE 1, 2)",
    "F2363",
    "F2364",
    low(0.8, 0.3),
    "framed",
    "amber edge, black top",
    "gloss print",
    [("M6", "plan"), ("MIX", "amber keys")],
    "#f59a1c",
)
key(
    "key_mode",
    "Pad mode key",
    "F627",
    "F628",
    KF,
    "framed",
    "red edge, black top",
    "gloss print",
    [("M6", "plan"), ("JOGEDGE", "three mode keys straight on"), ("HERO", "side of the key")],
    "#f0283c",
)
key(
    "key_vinyl",
    "VINYL key",
    "F645",
    "F646",
    KF,
    "framed",
    "red edge, black top",
    "gloss print",
    [("M6", "plan"), ("HERO", "key at the right deck")],
    "#f0283c",
)
key(
    "key_autoloop",
    "AUTO LOOP key",
    "F643",
    "F644",
    KF,
    "framed",
    "red edge, black top",
    "gloss print",
    [("M6", "plan"), ("M9f", "height, F14"), ("HERO", "key at the right deck")],
    "#f0283c",
)
key(
    "key_loop",
    "Loop 1/2X and 2X key",
    "F3015",
    "F3016",
    low(0.3),
    "rubber",
    "#101011",
    "satin black, unlit",
    [("M6", "plan"), ("HERO", "two black keys in their wells")],
    None,
    material="black plastic",
    look=dict(cap_color="#101011"),
)
key(
    "key_load",
    "LOAD key",
    "F2639",
    "F2640",
    low(0.3),
    "rubber",
    "#101011",
    "satin black, unlit, sloped edges",
    [("M6", "plan"), ("HERO", "key above TRIM")],
    None,
    material="black plastic",
    look=dict(cap_color="#101011"),
)
key(
    "key_shift",
    "SHIFT key",
    "F622",
    "F623",
    low(0.6, 0.4),
    "rubber",
    "#101011",
    "satin black, unlit",
    [("M6", "plan"), ("HERO", "raised key in a wide well")],
    None,
    material="black plastic",
    look=dict(cap_color="#101011"),
    size=dict(w=photo(6.6, "FLAT", "width of the black key", 0.3), d=photo(6.4, "FLAT", "depth of the black key", 0.3)),
    build=[
        "The drawn 7.8 mm square is the inner edge of the well; the key itself is smaller and tapers to a 6.2 mm top that is hollowed front to back."
    ],
    unknown=["depth of the well"],
)
key(
    "pad",
    "Performance pad",
    "F629",
    "F630",
    F["F51"].z1 - H,
    "framed pad_rgb",
    "red edge, black top",
    "soft matt top, red translucent sides",
    [("M6", "plan"), ("M9f", "height, F51"), ("JOGEDGE", "three pads straight on"), ("HERO", "side of the pads")],
    "#f0283c",
    crown=0.55,
    kind="pad",
    look=dict(type="performance_pad", photo_color="#f0283c"),
    material="translucent rubber with a printed top (est)",
)


def round_key(id, name, dia, hole, h, colour, light, style, refs, dims=None, **kw):
    if light:
        kw["detail"] = kw.get("detail", []) + [OFF]
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(opening_dia=hole, **(dims or {})),
        look=dict(
            dict(type="button", style=style, hole_dia=plain(hole)), **({"light": light} if light else {}), **kw.pop("look", {})
        ),
        colour=colour,
        material=kw.pop("material", "translucent plastic with a printed top"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        refs=refs,
        light=dict(colour=light, where=kw.pop("where", "edge band and lettering")) if light else None,
        **kw,
    )


round_key(
    "key_deck",
    "DECK 3 / DECK 4 key",
    photo(10.3, "HERO", "width of the amber body on the solved picture", 0.3),
    T["F610"].w,
    low(0.9, 0.4),
    "amber ring, black top",
    "#f59a1c",
    "round_icon",
    [("M6", "plan with its plate"), ("HERO", "key on its framed plate")],
    dims=dict(top_print_dia=T["F612"].w),
    finish="gloss print",
    build=["Low cylinder in a round opening.", "Printed frame 16.0 x 20.8 mm round it."],
)
round_key(
    "key_sync",
    "SYNC key",
    photo(10.4, "FLAT", "width of the red body on the straight-on picture", 0.3),
    T["F609"].w,
    low(1.0, 0.4),
    "red edge, black top",
    "#f0283c",
    "round_icon",
    [("M6", "plan"), ("HERO", "red key in a dished ring"), ("FLAT", "from above")],
    dims=dict(
        top_dia=photo(9.7, "HERO", "upper rim; the side leans in", 0.3),
        top_print_dia=photo(8.1, "FLAT", "dark disc", 0.3),
        ring_inner_dia=T["F611"].w,
    ),
    finish="gloss print",
    build=["Low cylinder in a dished ring 14.3 mm wide."],
)
round_key(
    "key_transport",
    "CUE and PLAY/PAUSE key",
    F["F15"].w,
    T["F3006"].w,
    F["F15"].z1 - H,
    "#1b1b1c",
    None,
    "transport metal_bezel",
    [("M6", "plan, three circles"), ("M9f", "height and width, F15"), ("HERO", "both keys close up")],
    dims=dict(face_dia=T["F3007"].w, bezel_dia=T["F3005"].w, ring_outer_dia=T["F3006"].w, top_bevel=drw(0.86, "M9f", "F15")),
    finish="spun black metal look, slightly dished",
    material="plastic with a spun metal-look face",
    detail=[
        "A bright 0.5 mm ring lies in the panel at 26.3 mm.",
        "Between that ring and the key the floor is black and dips down.",
        "Only the lettering lights: amber CUE, green PLAY/PAUSE.",
    ],
    build=["Low cylinder with a 0.9 mm bevel and a shallow dish.", "Ring groove round it.", "Emissive lettering."],
    unknown=["depth of the ring groove", "depth of the dish"],
)

J = F["F13"]
JR = F.revolve("F13", axis=94.23, base=H, cut=True)
P.part(
    "jog_rim",
    "Jog wheel, scalloped rim",
    "jog",
    dict(dia=T["F3405"].w, top_dia=T["F3407"].w, h=J.z1 - H, recess_dia=T["F3404"].w, hub_dia=T["F3057"].w),
    look=dict(
        type="jog_wheel",
        style="jog_compact scalloped metal",
        top_finish="metal",
        top_color="#9a9a9a",
        rim_color="#a8a8a8",
        hub_color="#050505",
        scallops=21,
        scallop_len_mm=14.0,
    ),
    dims=dict(
        opening_dia=T["F3404"].w,
        rim_top_edge_dia=T["F3406"].w,
        scallop_count=drw(21, "M6", "F3383 to F3403", 0),
        scallop_pitch_deg=drw(17.14, "M6", "360 / 21", 0.1),
        first_scallop_deg=drw(0, "M6", "F3398, measured from +x toward the player", 0.5),
        scallop_inner_radius=drw(60.1, "M6", "mean of 21"),
        scallop_outer_radius=drw(65.6, "M6", "mean of 21"),
        scallop_width_bottom=F["F30"].w,
        scallop_width_top=F["F31"].w,
        scallop_z0=F["F30"].z0 - H,
        scallop_z1=F["F30"].z1 - H,
        gap_under_rim=est(1.6, "dark line under the rim on the render", 0.6),
    ),
    profile=dict(kind="revolve", rz=JR, base="top face", c="drw", src="M9f", tol=0.2),
    material="plastic",
    colour="#a8a8a8",
    finish="fine silver paint",
    detail=[
        "Side wall leans in from 131.2 mm at the bottom to 117.6 mm at the top edge.",
        "21 finger scoops; each is wide at the bottom, narrows to a soft arch at the top.",
        "It stands in a 141.9 mm bevelled gloss ring.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.4, "touch top moves slightly", 0.4)),
    maker_part=None,
    refs=[
        ("M9f", "side view with scoops"),
        ("M6", "plan with 21 scoops"),
        ("JOG", "from above"),
        ("JOGEDGE", "rim edge"),
        ("HERO", "rim at an angle"),
    ],
    build=["Revolve the profile.", "Cut 21 scoops.", "Drop the plate into the top.", "Bevelled ring round it in the cover."],
    unknown=["depth of the ring round the jog", "exact depth of a scoop"],
)
P.part(
    "jog_plate",
    "Jog wheel, top plate",
    "jog",
    dict(dia=T["F3407"].w, h=est(0.4, "thin sheet let into the rim", 0.3)),
    dims=dict(
        hub_print_dia=T["F3057"].w,
        hub_ring_outer=T["F3058"].w,
        hub_ring_inner=T["F3056"].w,
        tick_ring_radius=drw(13, "M6", "120 ticks"),
        tick_count=drw(120, "M6", "shapes counted", 0),
        bar_ring_inner_radius=drw(17.5, "M6", "36 bars"),
        bar_ring_outer_radius=drw(24.6, "M6", "36 bars"),
        bar_count=drw(36, "M6", "shapes counted", 0),
        arc_ring_radii_inner=drw(7, "M6", "12 arcs"),
        arc_ring_radii_outer=drw(10, "M6", "12 arcs"),
    ),
    look=dict(type="jog_plate"),
    material="metal-look sheet",
    colour="#8d8d8d",
    finish="spun, bright fan highlights; black print in the middle",
    refs=[("M6", "centre print"), ("JOG", "plate from above"), ("HERO", "plate at an angle")],
    build=[
        "Flat disc with a radial anisotropic finish.",
        "Black disc 59.1 mm with a fine silver ring, 36 split bars, 120 ticks and two rings of 12 arcs.",
    ],
    unknown=["thickness"],
)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F3812"].w, d=T["F3812"].h, h=F["F0"].z1 - H, color="#121213", finish="satin", line=True, line_color="#e8e8e8"
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=F["F0"].z0 - H,
        top_w=drw(14.7, "M9f", "F0 top edge"),
        top_corner_r=drw(1.0, "M9f", "F0"),
        front_lip_h=F["F1"].z0 - H,
        saddle_line_low=F["F2"].z0 - H,
        saddle_line_high=F["F3"].z0 - H,
        ridge_y0=T["F3814"].y0 - T["F3812"].y0,
        ridge_y1=T["F3815"].y0 - T["F3812"].y0,
        line_w=photo(13.4, "FLAT", "white line from end to end", 0.2),
        line_d=T["F3821"].h,
        line_h=photo(0.45, "HERO", "the white line is a raised rib", 0.15),
    ),
    profile=dict(
        kind="outline_xz",
        what="cap seen from the front, x from its centre, z above the panel",
        pts=simplify([[round(p[0] - 165.81, 2), round(p[1] - float(H), 2)] for p in F["F0"].pts], 0.05),
        c="drw",
        src="M9f",
        tol=0.2,
    ),
    material="plastic",
    colour="#121213",
    finish="satin black, white line across the ridge",
    detail=["Saddle shape: a ridge 6.9 mm wide in the middle, both sides scooped down to thin lips."],
    motion=dict(kind="slide", axis="y", travel_mm=drw(45.1, "M6", "F355 to F379 scale")),
    refs=[
        ("M6", "plan"),
        ("M9f", "front profile, F0"),
        ("HERO", "cap in its slot"),
        ("SB2SM", "predecessor lists slider knobs DAC2684 and DAC2685"),
    ],
    build=[
        "Extrude the saddle side outline across the width.",
        "Taper the ends to the front outline.",
        "Round the edges 0.5 mm.",
        "White line on the ridge.",
    ],
    unknown=["side outline of the saddle in mm: only the line heights are drawn"],
)
FC = F["F121"]
P.part(
    "fader_cap",
    "Channel and crossfader cap",
    "fader_cap",
    dict(cap=dict(w=T["F3794"].w, d=T["F3794"].h, h=FC.z1 - H, color="#0e0e0f", finish="satin", line=True, line_color="#f0f0f0")),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=FC.z0 - H,
        base_w=FC.w,
        top_w=drw(18.2, "M9f", "F121 top"),
        top_corner_r=drw(1.7, "M9f", "F121"),
        side_base_d=F["F179"].w,
        side_top_d=drw(4.97, "M9f", "F179 top"),
        side_h=F["F179"].z1 - H,
        line_w=drw(1.61, "M6", "F3801 to F3802"),
    ),
    profile=dict(
        kind="two outlines",
        wide=simplify([[round(p[0] - 208.79, 2), round(p[1] - float(H), 2)] for p in FC.pts], 0.05),
        narrow=simplify([[round(p[0] - 241.35, 2), round(p[1] - float(H), 2)] for p in F["F179"].pts], 0.05),
        c="drw",
        src="M9f",
        tol=0.2,
    ),
    material="plastic",
    colour="#0e0e0f",
    finish="satin black, white line over the top and down both faces",
    detail=["Wedge: 8.9 mm deep at the base, 5.0 mm at the top.", "The white line sits in a 1.6 mm groove."],
    motion=dict(kind="slide", travel_mm=drw(39.05, "M6", "F332 to F334 scale")),
    refs=[
        ("M9f", "wide and narrow profile, F121 and F179"),
        ("M6", "plan"),
        ("MIX", "three caps close up"),
        ("HERO", "caps at an angle"),
    ],
    build=[
        "Loft from the base rectangle to the top rectangle.",
        "Bevel the long top edges.",
        "Cut the 1.6 mm groove and fill it white.",
    ],
    same_as=None,
    unknown=["stem under the cap"],
)
P.part(
    "meter_lens",
    "Channel level window",
    "lens",
    dict(w=T["F30"].w, d=T["F30"].h, h=F["F96"].z0 * 0 + drw(1.55, "M9f", "F96 step beside the knob")),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        opening_w=est(21.5, "the window sits in an opening of the cover; its edge hides the size", 1),
        opening_d=est(47.5, "the window sits in an opening of the cover; its edge hides the size", 1),
        leds_below_window_top=photo(
            2.1, "HERO+FRONT+TOPANGLE", "the lit bars sit 0.5 to 0.8 mm below the top cover on four solved pictures", 0.4
        ),
        corner_r=drw(1.8, "M6", "F30.r"),
        led_w=T["F660"].w,
        led_d=T["F660"].h,
        led_pitch=T["F660"].y - T["F662"].y,
        column_gap=T["F665"].x - T["F664"].x,
    ),
    light=dict(colour="red, amber, amber, green, green from the rear", count=10),
    material="smoked acrylic",
    colour="#020202",
    finish="gloss",
    refs=[("M6", "window and ten segments"), ("MIX", "lit window"), ("HERO", "window edge")],
    build=["Rounded slab 1.55 mm high with a 0.4 mm bevel.", "Ten emissive bars behind the face."],
)

# ---- sockets and rear parts ----------------------------------------------------------------------------------------------
P.part(
    "rca_pair",
    "RCA socket",
    "socket",
    dict(dia=R["F199"].w, protrude=abs(T["F2"].y0)),
    look=dict(type="socket", style="rca_white"),
    dims=dict(
        recess_dia=R["F198"].w,
        bush_dia=R["F199"].w,
        barrel_dia=T["F2"].w,
        insert_dia=R["F200"].w,
        pin_hole_dia=R["F202"].w,
        pitch=R["F198"].x - R["F203"].x,
        bush_protrude=T["F5"].y0 * -1,
    ),
    material="nickel barrel, plastic insert",
    colour="red R, white L",
    finish="nickel",
    standard="rca-panel-jack",
    refs=[("M9r", "four circles"), ("M6", "stands 4.2 mm out of the rear wall"), ("REAR", "red and white inserts")],
    detail=[
        "Round dished recess in the wall, 14.1 mm wide; the two recesses touch.",
        "Black plastic bush 10 mm wide, in it the metal barrel 8.3 mm wide, in that the coloured ring, then the dark pin hole.",
    ],
    build=[
        "Dish the wall 14.1 mm wide.",
        "Black bush, metal barrel 4.2 mm out of the wall, coloured ring insert.",
        "Both sockets and the screw sit on one black part.",
    ],
    unknown=["depth of the dished recess"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=R["F207"].w, hgt=R["F207"].h, recess=est(1.5, "socket sits just inside the wall", 1)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        plate_w=R["F201"].w,
        plate_h=drw(11.52, "M9r", "F201 below the tab"),
        tab_w=drw(5.5, "M9r", "F201 arch"),
        tab_top_z=R["F201"].z1,
        tongue_w=R["F208"].w,
        tongue_h=R["F208"].h,
    ),
    material="steel shell, black tongue",
    colour="#8a8a8a",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("M9r", "plate, shell, tongue and the round tab above"), ("REAR", "plate and shell close up")],
    detail=[
        "A brushed metal plate 12.4 x 11.5 mm lies flush in the wall round the shell; its round tab goes 5 mm further up and holds a screw."
    ],
    build=[
        "Use the shared USB-B socket.",
        "Flat metal plate round it with the round tab on top.",
        "Screw usb_screw through the tab.",
    ],
)
P.part(
    "mic_jack",
    "6.35 mm microphone jack",
    "socket",
    dict(dia=R["F195"].w, protrude=T["F1"].h),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(nut_dia=R["F195"].w, bush_dia=R["F196"].w, hole_dia=R["F197"].w),
    material="gold-coloured bush",
    colour="#d8a93a bush, #0b0b0b ring",
    finish="bright metal",
    standard="jack-6.35-panel",
    refs=[("M9r", "three circles"), ("MIC", "gold bush close up"), ("REAR", "position")],
    build=["Black round nut, gold bush, dark hole."],
)
P.part(
    "mic_knob",
    "MIC LEVEL knob",
    "knob",
    dict(dia=R["F182"].w, protrude=abs(T["F0"].y0)),
    look=dict(type="knob", style="smooth", body_color="#0c0c0d"),
    dims=dict(
        cap_dia=R["F194"].w,
        plan_w=T["F0"].w,
        notch_w=photo(0.35, "REAR", "pointer notch", 0.1),
        notch_len=photo(1.4, "REAR", "pointer notch", 0.2),
    ),
    material="plastic",
    colour="#0c0c0d ring, #242425 cap",
    finish="satin black; the pointer is a dark notch in the rim of the cap, not a white line",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "end marks as on the top knobs", 10)),
    refs=[("M9r", "two circles"), ("MIC", "knob close up"), ("M6", "stands 5.2 mm out")],
    build=[
        "Black ring 7.9 mm wide with a 5.6 mm cap, together 5.2 mm out of the wall.",
        "Cut the pointer notch at the top of the cap rim.",
    ],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=R["F209"].w, hgt=R["F209"].h, recess=est(4, "usual depth of the standard slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("M9r", "slot"), ("REAR", "slot under the lock mark")],
    build=["Rounded slot cut into the wall."],
)
P.part(
    "phones_jack",
    "3.5 mm headphone jack",
    "socket",
    dict(
        dia=photo(7.1, "FRONT", "foot of the bush, front wall laid flat", 0.2),
        recess_dia=F["F193"].w,
        hole_dia=F["F195"].w,
        protrude=photo(0.7, "HERO+FRONT", "the end of the bush is shifted 0.9 mm sideways in one view and not in the other", 0.2),
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(
        end_dia=photo(6.2, "FRONT", "end face of the bush", 0.2),
        ring_dia=F["F194"].w,
        foot_above_wall=photo(-0.3, "HERO+FRONT", "it stands on the sunk wall panel", 0.15),
    ),
    material="black plastic bush",
    colour="#101010",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("M9f", "three circles"), ("FRONT", "jack under the headphone mark")],
    build=[
        "Hole of recess_dia in the wall panel.",
        "Bush in it: dia at its foot, end_dia at its end, one straight taper; it stands 1.0 mm out of the panel.",
        "Hole as wide as hole_dia in its end.",
    ],
)

P.part(
    "usb_screw",
    "Screw of the USB socket",
    "screw",
    dict(dia=photo(5.0, "REAR", "head width on the straight rear render", 0.15), h=est(1.8, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(2.5, "REAR", "cross recess", 0.2)),
    material="steel",
    colour="#1a1a1b",
    finish="black, slightly glossy",
    refs=[("REAR", "black cross-head screw in the tab above the socket"), ("M9r", "the round tab it sits in, F201")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
P.part(
    "rca_screw",
    "Screw of the RCA block",
    "screw",
    dict(dia=photo(6.6, "REAR", "head width on the straight rear render", 0.2), h=est(2.2, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(3.6, "REAR", "cross recess", 0.3)),
    material="steel",
    colour="#1a1a1b",
    finish="black, slightly glossy",
    refs=[("REAR", "black cross-head screw between the two sockets"), ("REARU", "the same screw on a used unit")],
    build=["Pan head with a cross recess, standing in a round clearance hole 0.2 mm wider."],
    unknown=["thread length"],
)
# ---- placement: chassis --------------------------------------------------------------------------------------------------
P.place("bottom_case", "body", float(W) / 2, float(D) / 2, 0)
P.place("top_cover", "cover", float(W) / 2, float(D) / 2, H - 2.0)
P.place("bottom_plate", "bottom", float(W) / 2, float(D) / 2, FOOT, parent="body")
for n, f, y in (
    ("lrear", "F145", 17.2),
    ("rrear", "F147", 17.2),
    ("middle", "F146", 133.8),
    ("lfront", "F145", 250.5),
    ("rfront", "F147", 250.5),
):
    P.place("foot", f"foot_{n}", F[f].x, photo(y, "UNDER", "centre of the foot", 0.3), 0, parent="bottom")
for i, (x, y) in enumerate(WELLS):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        photo(x, "UNDER", "centre of the well", 0.4),
        photo(y, "UNDER", "centre of the well", 0.4),
        est(10.8, "on the floor of the well", 4),
        parent="bottom",
        face="bottom",
    )
P.put(
    "side_badge",
    "left.badge",
    (photo(137.0, "ENDL", "as far from the left edge of the view as on the right end", 1.0), F["F148"].z),
    "case",
    "Raised lettering, left end",
    face="left",
)
P.put(
    "side_badge",
    "right.badge",
    (photo(130.6, "HERO", "right end laid flat through the solved camera", 0.5), F["F152"].z),
    "case",
    "Raised lettering, right end",
    face="right",
)

# ---- placement: decks (the right deck repeats the left at +294.12 mm; measured on both jogs) ----------------------------------
for s, dx, n in (("deck_left", 0.0, 3), ("deck_right", DX, 4)):
    at = lambda f: (T[f].x + dx, T[f].y)
    fx = "FX1" if dx == 0 else "FX2"
    m = lambda x: dict(manual_ref=f"deck {x}")
    for i, f in enumerate(("F2742", "F2745", "F2747")):
        P.put(
            "key_fx",
            f"{s}.fx{i + 1}",
            at(f),
            s,
            f"{fx} effect {i + 1}",
            cap_text=str(i + 1),
            sublabel=("SELECT", "◄ BEAT", "BEAT ►")[i],
            manual_ref=f"effect {i + 1}",
        )
    P.put(
        "knob",
        f"{s}.fx_level",
        at("F2872"),
        s,
        f"{fx} level",
        label="LEVEL",
        scale=dict(arc=True, arc_r_mm=9.7, color="#d9222f"),
        manual_ref="effect 4",
    )
    P.put("key_fx", f"{s}.key_lock", at("F2749"), s, "Key lock", cap_text="—", label="KEY LOCK", sublabel="TEMPO RANGE", **m("h"))
    P.put("key_deck", f"{s}.deck", at("F612"), s, f"Deck {n}", cap_text=str(n), sublabel="DECK", **m("g"))
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        at("F3812"),
        s,
        "Tempo slider",
        label=None,
        sublabel="TEMPO",
        slot=dict(x=T["F624"].x + dx, y0=T["F624"].y0, y1=T["F621"].y1, w=T["F624"].w),
        scale=dict(x0=155.0 + dx, x1=176.4 + dx, y0=15.82, y1=60.88, ticks=11, major_every=5),
        **m("1"),
    )
    P.put("jog_rim", f"{s}.jog", at("F3405"), s, "Jog wheel", **m("2"))
    P.place("jog_plate", f"{s}.jog_plate", T["F3407"].x + dx, T["F3407"].y, J.z1 - 0.4, parent=f"{s}.jog")
    P.put("key_shift", f"{s}.shift", at("F623"), s, "Shift", label="SHIFT", **m("f"))
    P.put("key_sync", f"{s}.sync", at("F611"), s, "Sync", cap_text="SYNC", sublabel="OFF", **m("e"))
    P.put("key_transport", f"{s}.cue", at("F3006"), s, "Cue", cap_text="CUE", light="#f59a1c", **m("d"))
    P.put(
        "key_transport",
        f"{s}.play",
        at("F3009"),
        s,
        "Play / pause",
        cap_icon="play_pause",
        light="#7be31a",
        sublabel="PLAY/PAUSE",
        **m("c"),
    )
    for f, i, a, b, q in (
        ("F628", "hot_cue", "HOT CUE", "BEAT JUMP", 3),
        ("F634", "fx_fade", "FX FADE", "ROLL", 4),
        ("F3841", "pad_scratch", "PAD SCRATCH", "SLICER", 5),
        ("F3843", "sampler", "SAMPLER", "TRANS", 6),
    ):
        P.put("key_mode", f"{s}.mode_{i}", at(f), s, f"{a.title()} mode", cap_text=a, sublabel=b, **m(q))
    for i, f in enumerate(("F630", "F636", "F640", "F648", "F632", "F638", "F642", "F650")):
        P.put("pad", f"{s}.pad{i + 1}", at(f), s, f"Pad {i + 1}", label={4: "|◄", 5: "◄◄", 6: "►►", 7: "CENSOR"}.get(i), **m("b"))
    P.put("key_vinyl", f"{s}.vinyl", at("F646"), s, "Vinyl mode", cap_text="VINYL", sublabel="SLIP", **m(7))
    P.put(
        "key_autoloop",
        f"{s}.auto_loop",
        at("F644"),
        s,
        "Auto loop",
        cap_text="AUTO LOOP",
        sublabel="RELOOP/EXIT",
        group_label="LOOP",
        **m(8),
    )
    P.put("key_loop", f"{s}.loop_half", at("F3016"), s, "Loop half", label="1/2X", sublabel="IN", **m("a"))
    P.put("key_loop", f"{s}.loop_double", at("F3018"), s, "Loop double", label="2X", sublabel="OUT", **m(9))
# ---- placement: mixer ----------------------------------------------------------------------------------------------------
for c, ids, load in (
    (1, ("F1151", "F1421", "F1691", "F1961", "F2233"), "F2640"),
    (2, ("F1286", "F1556", "F1826", "F2096", "F2359"), "F2642"),
):
    P.put("key_load", f"mixer.load_{c}", T[load], "mixer", f"Load, deck {c}", label="LOAD", manual_ref="browser 1")
    for f, i, q in zip(ids, ("trim", "hi", "mid", "low", "filter"), (1, 2, 2, 2, 3)):
        P.put(
            "knob",
            f"mixer.{i}_{c}",
            T[f],
            "mixer",
            f"{i.upper()}, channel {c}",
            label=i.upper(),
            scale=(
                dict(arc=True, arc_r_mm=9.7, color="#d9222f")
                if i == "filter"
                else dict(dots=11, centre_mark=i in ("hi", "mid", "low"), r_mm=9.8)
            ),
            manual_ref=f"mixer {q}",
        )
    s = (T["F1021"], T["F1023"])
    dx = 0.0 if c == 1 else float(T["F3803"].x - T["F3794"].x)
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        T["F3794" if c == 1 else "F3803"],
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=s[0].x + dx, y0=s[0].y0, y1=s[1].y1, w=s[0].w),
        scale=dict(x0=195.9 + dx, x1=221.7 + dx, y0=175.52, y1=214.57, ticks=11, major_every=10),
        manual_ref="mixer 5",
    )
P.put(
    "browse_knob",
    "mixer.browse",
    T["F2644"],
    "mixer",
    "Browse, press for back",
    label="BROWSE",
    sublabel="BACK",
    manual_ref="browser 2",
)
P.put(
    "knob",
    "mixer.master_level",
    T["F2628"],
    "mixer",
    "Master level",
    label="MASTER LEVEL",
    scale=dict(dots=9, r_mm=9.8),
    manual_ref="mixer 7",
)
P.put(
    "knob",
    "mixer.phones_level",
    T["F2493"],
    "mixer",
    "Headphones level",
    label="HEADPHONES LEVEL",
    scale=dict(dots=11, r_mm=9.8),
    manual_ref="mixer 8",
)
P.put("key_master", "mixer.cue_master", T["F2370"], "mixer", "Headphones cue: master", cap_text="MASTER", manual_ref="mixer 9")
P.put("key_cue_small", "mixer.cue_1", T["F2364"], "mixer", "Headphones cue 1", cap_text="1", manual_ref="mixer 4")
P.put("key_cue_small", "mixer.cue_2", T["F2366"], "mixer", "Headphones cue 2", cap_text="2", manual_ref="mixer 4")
P.put(
    "meter_lens",
    "mixer.level_meter",
    T["F30"],
    "mixer",
    "Channel level",
    label="CHANNEL LEVEL",
    leds=dict(
        count=5,
        pitch=8.51,
        y0=178.02,
        columns=[235.8, 246.82],
        w=2.0,
        d=5.56,
        colors=["#fb5254", "#fdaf4c", "#fdaf4c", "#aff908", "#aff908"],
        shape="rect",
    ),
    manual_ref="mixer a",
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    T["F3783"],
    "mixer",
    "Crossfader",
    cap=dict(
        w=T["F3783"].w, d=T["F3783"].h, h=F["F179"].z1 - H, color="#0e0e0f", finish="satin", line=True, line_color="#f0f0f0"
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=T["F625"].y, x0=T["F625"].x0, x1=T["F626"].x1, w=T["F625"].h),
    scale=dict(x0=221.3, x1=261.3, y0=234.9, y1=260.7, ticks=11, major_every=5, line_mm=0.4, major_line_mm=0.95),
    manual_ref="mixer 6",
)
# ---- placement: rear and front -------------------------------------------------------------------------------------------
P.put("kensington", "rear.lock", R["F209"], "rear", "Kensington security slot", face="rear", manual_ref="rear 1")
P.put("usb_b", "rear.usb", R["F207"], "rear", "USB", face="rear", label="USB", manual_ref="rear 2")
P.put(
    "rca_pair",
    "rear.master_r",
    R["F198"],
    "rear",
    "Master out, right",
    face="rear",
    label="R",
    style="rca_red",
    manual_ref="rear 3",
)
P.put(
    "rca_pair",
    "rear.master_l",
    R["F203"],
    "rear",
    "Master out, left",
    face="rear",
    label="L",
    style="rca_white",
    manual_ref="rear 3",
)
P.put("mic_jack", "rear.mic", R["F195"], "rear", "Microphone in", face="rear", label="UNBALANCED", manual_ref="rear 4")
P.put("mic_knob", "rear.mic_level", R["F182"], "rear", "Microphone level", face="rear", label="LEVEL", manual_ref="rear 5")
P.put(
    "phones_jack",
    "front.phones",
    (F["F193"].x, photo(17.1, "FRONT+HERO", "mean of two solved pictures; the manual drawing has it at 16.67", 0.3)),
    "front",
    "Headphones",
    face="front",
    label="PHONES",
    manual_ref="front 1",
)

P.place(
    "usb_screw",
    "rear.usb_screw",
    photo(147.8, "REAR", "straight rear render", 0.15),
    0,
    photo(22.35, "REAR", "straight rear render", 0.15),
    face="rear",
)
P.place(
    "rca_screw",
    "rear.rca_screw",
    photo(110.7, "REAR", "straight rear render", 0.2),
    0,
    photo(22.1, "REAR", "straight rear render", 0.2),
    face="rear",
)
# ---- printing ------------------------------------------------------------------------------------------------------------
W1 = [
    ("FX1", 17, 13, 28, 19),
    ("LEVEL", 97, 19.5, 109, 23),
    ("DECK", 17, 67, 28, 71),
    ("SHIFT", 17, 155, 28, 159),
    ("PLAY/PAUSE", 11, 251, 35, 254.5),
]
for dx in (0.0, DX):
    for t, *b in W1:
        q = T.box(*b)
        (
            P.text("FX2" if (t, dx > 0) == ("FX1", True) else t, q)
            if dx == 0
            else P.print("printed_text", [q.x0 + dx, q.y0, q.x1 + dx, q.y1], "M6", text="FX2" if t == "FX1" else t, size_mm=q.h)
        )
    P.print(
        "printed_frame",
        [10.8 + dx, 15.8, 117.5 + dx, 34.1],
        "M6",
        title="FX1" if dx == 0 else "FX2",
        color="#c4202c",
        line_mm=0.45,
        corner_r=1.2,
        note="the frame is open at its name and at the keys and the knob: the lower line only shows between them",
        gaps_top=[[round(15.9 + dx, 2), round(29.4 + dx, 2)]],
        lower_pieces=[
            [round(a + dx, 2), round(b + dx, 2)]
            for a, b in ((11.0, 14.4), (31.8, 39.4), (56.8, 64.4), (81.8, 92.9), (114.3, 117.8))
        ],
    )
    P.print(
        "recess_ring",
        [T["F3404"].x0 + dx, T["F3404"].y0, T["F3404"].x1 + dx, T["F3404"].y1],
        "M6",
        dia=141.87,
        inner_dia=131.24,
        finish="gloss black bevel",
    )
    P.print(
        "printed_box",
        [T["F651"].x0 + dx, T["F651"].y0, T["F651"].x1 + dx, T["F651"].y1],
        "M6",
        corner_r=1.9,
        color="#2c2c2e",
        line_color="#050505",
        line_mm=0.7,
        note="dark field with a black edge; the DECK key stands in it",
    )
for t, *b in (
    ("LOAD", 203, 9, 215, 12.5),
    ("BROWSE", 233, 21, 250, 25),
    ("TRIM", 203, 26.5, 214.5, 30.5),
    ("HI", 206, 52, 212, 56),
    ("MID", 204, 77.5, 213.5, 81.5),
    ("LOW", 203, 103, 214, 107),
    ("FILTER", 202, 129.5, 215.5, 133),
    ("MASTER LEVEL", 228, 52, 255, 56),
    ("HEADPHONES", 229, 84, 254, 88),
    ("1", 205, 157, 211, 166),
    ("2", 270, 157, 278, 166),
):
    P.text(t, T.box(*b))
P.brand([214, 223, 270, 231], "M6", "maker logo under the level window")
P.brand([153.0, 240.5, 178.5, 248.0], "FLAT", "software partner logo, left deck")
P.brand([33, 14.7, 83.2, 26.7], "M9f", "software partner logo", face="front")
P.brand([332, 12, 444, 27], "FRONT", "maker logo", face="front")
P.brand([338.6, 11.2, 448.6, 26.8], "M9r", "maker logo", face="rear")
P.brand([216.4, 14.8, 266.5, 26.7], "M9r", "software partner logo", face="rear")
for n, a, b in (("MASTER", "F244", "F243"), ("MIC", "F239", "F238")):
    P.print("printed_box", R[a].rect, "M9r", face="rear", text=n, inner=plain(R[b].rect), color="#e4e4e4", corner_r=1.1)

# ---- printing the drawing leaves out or simplifies: read with a ruler on the straight-on and the straight rear picture (+-0.2 mm) ---
WHITE = "#e6e6e6"


def say(t, x0, y0, x1, y1, src="FLAT", dx=0.0, **k):
    P.print(
        "printed_text",
        [round(x0 + dx, 2), y0, round(x1 + dx, 2), y1],
        src,
        text=t,
        size_mm=round(y1 - y0, 2),
        color=k.pop("color", WHITE),
        **k,
    )


def tag(t, x0, y0, x1, y1, dx=0.0, **k):
    P.print(
        "printed_box",
        [round(x0 + dx, 2), y0, round(x1 + dx, 2), y1],
        "FLAT",
        text=t,
        text_color="#121212",
        color=WHITE,
        note="white field with dark letters: second use of the key with SHIFT",
        **k,
    )


def scale(cx, cy, skip=(), src="FLAT", step=30, r=9.85, dot=1.05, end=(7.8, 10.2), **k):
    P.print(
        "printed_dots",
        [round(float(cx) - r, 2), round(float(cy) - r, 2), round(float(cx) + r, 2), round(float(cy) + r, 2)],
        src,
        centre=[float(cx), float(cy)],
        r_mm=r,
        dot_mm=dot,
        angles_deg=[a for a in range(-4 * step, 4 * step + 1, step) if a not in skip],
        end_dashes=dict(angles_deg=[-5 * step, 5 * step], r0=end[0], r1=end[1], w=0.55),
        color=WHITE,
        note="angles from the rear edge, clockwise seen from above",
        **k,
    )


KX, MX = (T["F1151"].x, T["F1286"].x), T["F2628"].x
for c, ids in ((0, ("F1151", "F1421", "F1691", "F1961")), (1, ("F1286", "F1556", "F1826", "F2096"))):
    for n, f in enumerate(ids):
        x, y = float(T[f].x), float(T[f].y)
        scale(T[f].x, T[f].y, skip=(0,) if n else ())
        if n:
            P.print(
                "printed_line",
                [round(x - 0.27, 2), round(y - 10.5, 2), round(x + 0.27, 2), round(y - 7.3, 2)],
                "FLAT",
                color=WHITE,
                line_mm=0.55,
                note="centre mark",
            )
        say("MIN", round(x - 11.15, 2), round(y + 9.1, 2), round(x - 5.95, 2), round(y + 11.0, 2))
        say("MAX", round(x + 6.25, 2), round(y + 9.1, 2), round(x + 12.5, 2), round(y + 11.0, 2))
    x, y = float(T[("F2233", "F2359")[c]].x), float(T[("F2233", "F2359")[c]].y)
    say("LPF", round(x - 11.6, 2), round(y + 9.2, 2), round(x - 6.6, 2), round(y + 11.2, 2))
    say("HPF", round(x + 6.5, 2), round(y + 9.2, 2), round(x + 11.9, 2), round(y + 11.2, 2))
    P.print(
        "printed_arc",
        [round(x - 9.9, 2), round(y - 9.9, 2), round(x + 9.9, 2), round(y + 9.9, 2)],
        "FLAT",
        centre=[x, y],
        color="#c4202c",
        arcs=[dict(a0=-150, a1=-3), dict(a0=3, a1=150)],
        r_outer=9.9,
        w_centre=0.35,
        w_ends=1.25,
        note="red, grows wider from the centre to both ends",
    )
    e, q = ((193.9, 195.6), (287.3, 288.95))[c]
    b = (e, q)[c]
    for y0, y1, foot in ((66.75, 89.8, 66.75), (94.8, 117.8, 117.8)):
        P.print(
            "printed_lines",
            [e, y0, q, y1],
            "FLAT",
            points=[[(q, e)[c], foot], [b, foot], [b, (y1 if foot == y0 else y0)]],
            line_mm=0.45,
            color=WHITE,
            note="bracket that ties HI, MID and LOW together",
        )
    say("EQ", *((191.6, 91.0, 196.4, 93.5), (286.75, 91.0, 291.6, 93.5))[c])
x, y = float(T["F2628"].x), float(T["F2628"].y)
scale(x, y, skip=(60, 90, 120))
say("-∞", 230.2, 75.8, 235.2, 77.7)
say("0", 247.75, 75.8, 249.2, 77.7)
P.print(
    "printed_arc",
    [250.0, 61.3, 252.0, 72.3],
    "FLAT",
    centre=[x, y],
    color=WHITE,
    arcs=[dict(a0=60, a1=120)],
    r_outer=10.0,
    w_centre=0.7,
    w_ends=0.7,
    end_ticks_mm=1.2,
    centre_tick_mm=1.0,
    note="bracket in place of the last dots",
)
x, y = float(T["F2493"].x), float(T["F2493"].y)
scale(x, y)
say("MIN", 230.15, 114.0, 235.3, 115.9)
say("MAX", 247.6, 114.0, 253.8, 115.9)
P.print("printed_icon", [233.8, 90.5, 236.9, 94.0], "FLAT", icon="headphones", color=WHITE)
say("LEVEL", 237.75, 91.0, 248.2, 93.7)
P.print("printed_icon", [235.9, 140.1, 238.9, 143.5], "FLAT", icon="headphones", color=WHITE)
say("CUE", 240.0, 140.75, 247.0, 143.25)
for dx in (0.0, float(DX)):
    say("−", 148.9, 15.8, 151.3, 16.4, dx=dx)
    say("0", 149.3, 37.4, 150.9, 39.7, dx=dx)
    say("+", 148.9, 59.8, 151.3, 62.3, dx=dx)
    say("TEMPO", 159.8, 71.1, 171.8, 73.5, dx=dx)
    say("KEY", 129.7, 23.4, 136.5, 25.7, dx=dx)
    say("LOCK", 128.5, 26.9, 137.8, 29.3, dx=dx)
    P.print(
        "printed_dots",
        [round(149.7 + dx, 2), 20.2, round(150.5 + dx, 2), 57.0],
        "FLAT",
        points=[[round(150.1 + dx, 2), round(y, 2)] for a in (20.55, 43.05) for y in [a + 2.25 * i for i in range(7)]],
        dot_mm=0.75,
        color=WHITE,
    )
    tag("TEMPO RANGE", 125.7, 39.3, 140.5, 44.9, dx)
    tag("SELECT", 15.6, 39.2, 30.5, 42.2, dx)
    tag("◄ BEAT", 40.6, 39.2, 55.5, 42.2, dx)
    tag("BEAT ►", 65.8, 39.2, 80.6, 42.2, dx)
    tag("OFF", 19.2, 190.8, 26.9, 193.7, dx)
    for t, x0, x1 in (("BEAT JUMP", 43.3, 64.6), ("ROLL", 70.35, 91.6), ("SLICER", 97.3, 118.7), ("TRANS", 124.4, 145.7)):
        tag(t, x0, 206.6, x1, 209.7, dx, ends="plain" if t == "TRANS" else "chequered: rows of round dots, 1 mm apart")
    tag("SLIP", 158.7, 187.3, 173.0, 190.3, dx, ends="chequered: rows of round dots, 1 mm apart")
    tag("RELOOP/EXIT", 153.7, 206.7, 177.9, 209.8, dx)
    tag("IN", 153.7, 223.5, 163.3, 226.6, dx)
    tag("OUT", 168.2, 223.5, 177.9, 226.6, dx)
    say("LOOP", 161.3, 193.7, 170.7, 196.1, dx=dx)
    [
        P.print("printed_line", [round(a + dx, 2), 194.45, round(b + dx, 2), 194.95], "FLAT", color="#c4202c", line_mm=0.5)
        for a, b in ((153.0, 159.8), (171.7, 178.7))
    ]
    say("1/2X", 154.9, 211.5, 162.2, 213.8, dx=dx)
    say("2X", 170.9, 211.5, 175.2, 213.8, dx=dx)
    say("|◄", 44.2, 232.3, 46.6, 233.5, dx=dx)
    say("◄◄", 71.35, 232.3, 75.1, 233.5, dx=dx)
    say("►►", 98.2, 232.3, 102.0, 233.5, dx=dx)
    say("CENSOR", 125.25, 232.1, 133.9, 233.7, dx=dx)
    say("+", 141.2, 184.2, 143.2, 186.2, dx=dx)
    say("FWD", 138.7, 187.4, 146.2, 189.9, dx=dx)
    say("−", 45.8, 185.0, 47.7, 185.4, dx=dx)
    say("REV", 43.4, 187.5, 50.2, 189.8, dx=dx)
    jx, jy = 93.96 + dx, 122.12
    [
        P.print(
            "printed_arc",
            [round(a + dx, 2), 174.7, round(b + dx, 2), 186.2],
            "FLAT",
            centre=[round(jx + sh, 2), jy],
            r_outer=74.0,
            w_centre=0.45,
            w_ends=0.45,
            color=WHITE,
            arcs=[dict(a0=q0, a1=q1)],
            arrow_head="lower end, 5 mm long, 1.4 mm wide",
            note="thin arrow that follows the jog",
        )
        for a, b, q0, q1, sh in ((130.8, 146.0, 135.3, 150.1, 0), (42.9, 58.2, -150.1, -135.3, 1.05))
    ]
    P.print(
        "printed_arc",
        [round(35 + dx, 2), 55.7, round(63 + dx, 2), 79.0],
        "FLAT",
        centre=[round(jx, 2), jy],
        r_outer=76.3,
        w_centre=3.8,
        w_ends=3.8,
        color=WHITE,
        arcs=[dict(a0=-48.2, a1=-30.0)],
        text="−  SEARCH  +",
        text_color="#121212",
        arrows="a thin arrow leaves each end of the field and runs 7 degrees further along the jog",
        note="second use of the jog with SHIFT",
    )
    P.print(
        "recess",
        [round(163.6 + dx, 2), 215.5, round(168.1 + dx, 2), 222.4],
        "FLAT",
        depth_mm=1.0,
        depth_tag="est",
        color="#040404",
        note="black trough that joins the two loop key wells; its near wall slopes and looks light grey",
    )
    P.print(
        "printed_arc",
        [round(93.9 + dx, 2), 24.4, round(113.4 + dx, 2), 43.7],
        "FLAT",
        centre=[round(102.84 + dx, 2), 34.03],
        color="#c4202c",
        arcs=[
            dict(a0=a, a1=b, w0=w0, w1=w1)
            for a, b, w0, w1 in (
                (-150, -91, 0.4, 0.45),
                (-89, -46, 0.45, 0.5),
                (-44, -1, 0.5, 0.65),
                (1, 44, 0.75, 1.15),
                (46, 89, 1.3, 1.75),
                (91, 150, 1.75, 1.85),
            )
        ],
        r_inner=8.55,
        note="red level scale in six pieces that grow wider; a short cross line closes the thin end",
    )
scale(
    R["F182"].x,
    R["F182"].z,
    src="REAR",
    step=28,
    r=5.0,
    dot=0.72,
    end=(3.9, 5.5),
    face="rear",
    note2="on the rear wall: angles from the top",
)
for t, x0, z0, x1, z1 in (
    ("-∞", 58.6, 9.0, 63.2, 10.8),
    ("0", 49.2, 9.0, 50.5, 10.8),
    ("LEVEL", 50.5, 21.6, 58.8, 23.6),
    ("UNBALANCED", 62.4, 24.3, 76.7, 26.4),
    ("R", 120.8, 24.4, 122.6, 26.4),
    ("L", 98.9, 24.4, 100.4, 26.4),
    ("USB", 141.7, 27.5, 148.6, 30.1),
):
    say(t, x0, z0, x1, z1, "REAR", face="rear")
tag("BACK", 236.1, 44.2, 246.8, 47.6)
say("CHANNEL LEVEL", 229.6, 165.9, 252.9, 168.3)
for t, *b in (
    ("LOAD", 203, 9, 215, 12.5),
    ("TRIM", 203, 26.5, 214.5, 30.5),
    ("HI", 206, 52, 212, 56),
    ("MID", 204, 77.5, 213.5, 81.5),
    ("LOW", 203, 103, 214, 107),
    ("FILTER", 202, 129.5, 215.5, 133),
):
    q = T.box(*b)
    CH = float(T["F3803"].x - T["F3794"].x)
    P.print("printed_text", [q.x0 + CH, q.y0, q.x1 + CH, q.y1], "M6", text=t, size_mm=q.h)
say("PHONES", 201.9, 22.1, 216.0, 24.6, "FRONT", face="front")
P.print("printed_icon", [198.1, 21.7, 201.0, 25.2], "FRONT", face="front", icon="headphones", color=WHITE)
P.print("printed_icon", [149.7, 27.5, 153.8, 30.2], "REAR", face="rear", icon="laptop", color=WHITE)
P.print("printed_icon", [172.6, 25.6, 175.9, 30.1], "REAR", face="rear", icon="padlock (draw a plain one)", color=WHITE)
P.brand([447.5, 241.5, 472.5, 255.0], "FLAT", "product line and model name, right deck")

# ---- cameras -------------------------------------------------------------------------------------------------------------
# ---- each piece on its own: the spare part shop's pictures (the numbers are the maker's) ----
AL, PAGE = "https://www.audiolights.gr/eshop/images/", "https://www.audiolights.gr/eshop/proionta.php?products_id="
P.spare(
    "knob",
    "DAA1324",
    AL + "pioneer-daa1324-16s.jpg",
    PAGE + "9506",
    "the knob of TRIM, EQ, FILTER, FX, MASTER and headphones level",
)
P.spare(
    "browse_knob",
    "DAA1273",
    AL + "pioneer-daa11731174-14s.jpg",
    PAGE + "9505",
    "the browse dial, black, no line; the same knob is on the DDJ-400, FLX4, ERGO, RB, S1, SB, SB2 and XDJ-AERO",
)
P.spare("key_load", "DAC3151", AL + "pioneer-dac3151-1020s.jpg", PAGE + "11234", "LOAD keys")
P.spare("key_loop", "DAC3221", AL + "pioneer-dac3221-18s.jpg", PAGE + "9389", "1/2X and 2X keys")
P.spare("key_autoloop", "DAC3350", AL + "pioneer-dac3350-1020s.jpg", PAGE + "11733", "AUTO LOOP keys")
P.spare("key_cue_small", "DAC2796", AL + "pioneer-dac2796-1020s.jpg", PAGE + "11237", "headphones CUE keys 1 and 2")
P.spare("key_deck", "DAC3098", AL + "pioneer-dac3098-1020s.jpg", PAGE + "11729", "DECK 3 and DECK 4 keys")
P.spare("key_fx", "DAC3373", AL + "pioneer-dac3373-1-1020s.jpg", PAGE + "11228", "FX 1, 2 and 3 keys")
P.spare("key_transport", "DAC3379 + DAC3418", AL + "pioneer-dac3418-1020s.jpg", PAGE + "11224", "PLAY and CUE keys, a pair")
P.spare("pad", "DEB2064", AL + "pioneer-deb2064-1020s.jpg", PAGE + "11223", "the pads as one rubber sheet")
P.spare("key_sync", "DAC3230", AL + "pioneer-dac3230-1020s.jpg", PAGE + "11731", "SYNC keys")
P.spare(
    ["key_vinyl", "key_master"],
    "DAC3375",
    AL + "pioneer-dac3375-2-1020s.jpg",
    PAGE + "11229",
    "two VINYL keys and the MASTER key, one set",
)
P.spare(
    "fader_cap",
    "DAC2684 + DAC2685 + DNK6009",
    AL + "pioneer-dac2684-2685-dnk6009-1-1019s.jpg",
    PAGE + "9504",
    "fader cap in three pieces: black cap, white line, clip",
)
P.spare(
    "fader_cap",
    "DAC2684 + DAC2685 + DNK6009",
    AL + "pioneer-dac2684-2685-dnk6009-2-1019s.jpg",
    PAGE + "9504",
    "the same cap from another side",
)
P.spare(
    "browse_knob",
    "DSX1138",
    AL + "pioneer-dsx1138-0721s.jpg",
    PAGE + "11945",
    "the encoder under the BROWSE knob: shaft and thread",
)
P.spare("rca_pair", "AKB7181", AL + "pioneer-akb7181-17s.jpg", PAGE + "9503", "MASTER OUT RCA block")
P.spare("usb_b", "DKN1237", AL + "pioneer-dkn1237-18s.jpg", PAGE + "9239", "USB type B socket")
P.spare("mic_jack", "DKN1669", AL + "pioneer-dkn1669-1121s.jpg", PAGE + "12322", "MIC jack")
P.spare(
    "tempo_cap", "DCV1034", AL + "pioneer-dcv1034-1-0424s.jpg", PAGE + "8864", "the slider under the tempo cap: lever and travel"
)
BC, SHOP = (
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/",
    "https://instrumentalparts.com/shop-by-brand/pioneer-dj-spare-parts-cdj-djm-ddj/",
)
P.spare(
    "foot",
    "VEB1349",
    BC + "374247/114748/foot-rubber-11__68547.1556868808.jpg",
    SHOP,
    "square rubber foot with a round hollow",
    of="DDJ-SB2",
)
P.spare(
    "case_screw",
    "BPZ30P100FTB",
    BC + "371032/113842/screw-48__34059.1556868456.jpg",
    SHOP,
    "tapping screw 3 x 10 mm with a low round head",
    of="DDJ-SB2",
)
P.spare(
    "fader_cap",
    "DCV1023",
    BC + "371946/114104/cross-fader-vr3801-1__82813.1556868555.jpg",
    SHOP,
    "the slider under the crossfader cap: lever and slot",
    of="DDJ-SB2",
)
P.spare(
    "jog_plate",
    "DAH3038",
    BC + "371827/115510/DAH3038__75879.1576693821.jpg",
    SHOP,
    "the jog plate as a loose disc; the print differs from the SB3",
    of="DDJ-SB2",
)
P.gaps = [
    "No inside picture of this unit was found; the exploded view of the predecessor DDJ-SB2 (SB2X) shows how such a unit goes together: one moulded control panel, key frames, pad rubber, boards, bottom chassis.",
    "Whether the brushed cover is a plate of its own or one piece with the walls cannot be told from outside. On the DDJ-SB2 panel and walls are one piece.",
    "The depth of the 15 screw wells is not visible.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller in black with red lit keys and silver jog wheels.",
    start_from="The DDJ-400 and DDJ-FLX4 builds: same maker, same width class, same fader slots and knob (DAA1324 is shared with the DDJ-200 and DDJ-400).",
    new_shapes=[
        "Silver jog rim with 21 deep finger scoops and a spun plate with a printed centre.",
        "Body with both lower ends cut away at 30 degrees and a stepped panel on the front and rear wall.",
        "Red translucent keys with a dark printed top; the red shows on the sides and as a rim.",
        "Saddle-shaped tempo caps.",
    ],
)
P.play = [
    "FX 1-3: effect on or off. LEVEL: effect amount.",
    "KEY LOCK: keeps the key when the tempo changes.",
    "DECK 3 / 4: switches the side to the second pair of decks.",
    "Jog: scratch on the top plate, nudge on the rim.",
    "SYNC, CUE, PLAY/PAUSE: transport.",
    "Mode keys choose what the eight pads do: hot cues, FX fade, pad scratch, sampler.",
    "AUTO LOOP with 1/2X and 2X: loop length.",
    "TRIM, HI, MID, LOW, FILTER, channel fader: per channel. Crossfader: between the two sides.",
    "BROWSE turns through the library, press to go back; LOAD puts the track on a deck.",
]
P.flat_file(
    "FLAT",
    "work/flat.json",
    note="The others have several close edges (knob rings, sloped keys), which confuses the search; seen by eye at 3x on the overlay all 77 outlines sit on the right edge, within about 0.3 mm.",
)
for k, f in (("HERO", "hero"), ("FRONT", "front"), ("TOPANGLE", "topangle"), ("MIX", "mix"), ("UNDER", "below")):
    P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
