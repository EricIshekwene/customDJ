"""Behringer CMD PL-1 packet. Run: /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "behringer-cmd-pl-1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
M = "manual/301381.pdf"
B = "bonedo_Behringer_CMD_PL-1_"
# ---- sources -------------------------------------------------------------------------------------------------------------
P.source("TOP", M, page=7, title="Quick start guide p.7 (printed 13): PL-1 top view, vector drawing", tag="drw", tol=0.3)
P.source(
    "REAR_D",
    M,
    page=8,
    title="Quick start guide p.8 (printed 15): rear view of the sister MM-1, same shell, vector drawing",
    tag="drw",
    tol=0.3,
)
P.source(
    "UNDER_D",
    M,
    page=10,
    title="Quick start guide p.10 (printed 19): underside, joining plate and screws (sister LC-1, same shell), vector drawing",
    tag="drw",
    tol=0.4,
)
P.source("SPEC", M, page=11, title="Quick start guide p.11 (printed 20): specifications")
P.source(
    "FLAT",
    "empowertribe_Image_BE_0700-AAF_CMD-PL-1_Top_XL.png",
    title="Maker picture, straight-on top, 2000 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "REAR",
    "empowertribe_Image_BE_0700-AAF_CMD-PL-1_Other_XL.png",
    title="Maker picture, rear wall straight on, 2000 px",
    tag="photo",
    tol=0.3,
)
P.source("LEFT", "empowertribe_Image_BE_0700-AAF_CMD-PL-1_Left_XL.png", title="Maker picture, three-quarter view, 2000 px")
P.source(
    "RIGHT",
    "empowertribe_Image_BE_0700-AAF_CMD-PL-1_Right_XL.png",
    title="Maker picture, three-quarter view from the other side, 2000 px",
)
P.source(
    "UNDER",
    "empowertribe_Image_BE_0700-AAE_CMD-MM-1_Rear_XL.png",
    title="Maker picture of the sister MM-1: the underside straight on, 2000 px (same bottom shell)",
    tag="photo",
    tol=0.4,
)
P.source("REAL", B + "1_Teaser.jpg", title="Bonedo review: real unit, three-quarter view, lights off")
P.source("REALREAR", B + "3_Backpanel-2048x1205.jpg", title="Bonedo review: real unit from behind")
P.source("PITCH", B + "5_Pitchmass-2048x1205.jpg", title="Bonedo review: rule along the pitch fader, knobs and keys close up")
P.source("JOGRULE", B + "4_Jogmass-2048x1205.jpg", title="Bonedo review: rule across the jog")
P.source("COLOUR", "googleapis_Behringer_CMD_PL-1_7_Color.jpg", title="Bonedo review: lit keys and jog edge close up")
P.source("BOXED", B + "2_Lieferumfang-2048x1205.jpg", title="Bonedo review: unit, cable, box and papers")
P.source("PLATES", "djworx_behringer-cmd_1.jpg", title="DJWORX review: underside of three joined modules, close up")
P.source("KNOBS", "djworx_behringer-cmd_38.jpg", title="DJWORX review: PL-1 knobs, LED rings, LOAD and LOCK keys")
P.source("JOGCLOSE", "djworx_behringer-cmd_54_2.jpg", title="DJWORX review: PL-1 jog and transport keys")
P.source("CAPS", "djworx_behringer-cmd_48.jpg", title="DJWORX review: fader caps of the sister MM-1 from the side")
P.source(
    "ENDWALL", "djworx_behringer-cmd_41.jpg", title="DJWORX review: end wall of the sister LC-1, joint between cover and shell"
)
P.source("USED", "marktplaats_2bb1330d-8fb1-4806-9747-a2ee1bbb5448.jpg", title="Used unit from above, lights off")
P.source(
    "LC1",
    "audiofanzine_behringer-cmd-lc-1-2392213.jpg",
    title="Sister LC-1 by daylight: end wall with the step for the joining plate",
)
T, F, U = P.drawing("work/top.json", "TOP"), P.drawing("work/rear.json", "REAR_D"), P.drawing("work/bottom.json", "UNDER_D")

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(152.4, "SPEC", "6.0 in"), pub(304.8, "SPEC", "12.0 in")
Wf, Df = float(W), float(D)
rear = lambda v, how, tol=0.3: photo(v, "REAR", how, tol)
FOOT = rear(4.05, "sole to the underside of the shell; the two sister modules read 4.03 and 4.05", 0.2)
H = rear(42.0, "sole to the top face, scaled on the width of the case (13.12 px per mm)", 0.3)
SEAM = rear(38.85, "lower edge of the cover above the desk; the joint below it is 0.45 mm wide", 0.2)
COVER = H - SEAM
P.identity = dict(
    brand="Behringer",
    model="CMD PL-1",
    maker="Behringer (MUSIC Group, now Music Tribe)",
    category="modular controller",
    decks=1,
    mixer_channels=0,
    year_released=tp(2013, "PITCH", "reviews of July and August 2013"),
    status="listed on the maker's site, sold out in most shops (December 2026)",
    naming='Show as "in the style of a DJ deck module"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=T["F0"].r,
    published=dict(
        width_mm=pub(152, "SPEC"),
        depth_mm=pub(305, "SPEC"),
        height_mm=pub(57, "SPEC", "2.2 in"),
        weight_kg=pub(0.9, "SPEC", "2.1 lbs"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=H + photo(16.2, "LEFT", "top of the fader cap above the panel", 0.3),
        wall_draft_mm=drw(1.2, "REAR_D", "F5: each wall leans in by 1.2 mm from the joint to the bottom", 0.3),
    ),
    feet=dict(
        count=4,
        square_mm=38,
        dia_mm=38,
        centres_mm=[[22.07, 26.5], [129.9, 26.5], [22.07, 282.7], [129.9, 282.7]],
        note="four large square rubber feet with round corners, each with a screw in a well near the corner of the case",
    ),
    engine=dict(
        body_color="#19191a",
        face_color="#19191a",
        top_color="#1c1c1d",
        legend_color="#e8e8e8",
        top_roughness=0.38,
        top_metalness=0.35,
    ),
)
P.materials = [
    dict(
        part="top cover",
        material="aluminium or metal-look plate, black (est)",
        finish="brushed: fine hairlines along the depth, satin",
        color="#1c1c1d",
        src="FLAT",
    ),
    dict(part="shell", material="ABS (est)", finish="fine matt grain", color="#19191a", src="REAR"),
    dict(
        part="windows under the knobs, fader and deck figures",
        material="clear plastic, printed dark from behind (est)",
        finish="gloss",
        color="#151516",
        src="PITCH",
    ),
    dict(
        part="keys",
        material="translucent silicone or plastic with a dark printed top (est)",
        finish="satin edge, matt top",
        color="#a7abb5",
        src="PITCH",
    ),
    dict(
        part="jog top", material="black anodised metal plate", finish="spun, fine circular grooves", color="#2a2a2c", src="REAL"
    ),
]
P.specs = dict(
    power="USB bus",
    weight_kg=0.9,
    jog="4 in touch-sensitive platter",
    software="Deckadance LE",
    midi="class-compliant USB MIDI",
    modules="joins to other CMD modules with the steel plate below",
)
P.io = [dict(panel="rear", what="USB 2.0 type B", count=1), dict(panel="rear", what="Kensington security slot", count=1)]
P.check("depth of the drawing at the published width", T["F0"].h, 304.8, "SPEC", 0.3)
P.check("depth of the straight-on picture at the published width (box 2,1,954,1909 px)", 1908 / 952 * 152.4, 304.8, "FLAT", 0.4)
P.check("panel to desk plus knob height against the published height", float(H) + 15.0, 57, "SPEC", 1.0)
P.check("pitch fader scale: drawing against the rule in the photo", T["F29"].y - T["F27"].y, 60, "PITCH", 0.5)
P.check("knob pitch: drawing against one inch", T["F140"].x - T["F119"].x, 25.4, "TOP", 0.2)

# ---- case pieces ---------------------------------------------------------------------------------------------------------
BODY = SEAM - FOOT
BANDZ = photo(
    5.5,
    "LEFT",
    "height of the step for the joining plate in the end wall: 5.2 in LEFT, 5.8 in RIGHT, read with the solved cameras",
    0.5,
)
B0, B1 = drw(114.7, "UNDER_D", "rear line of the field", 0.4), drw(190.6, "UNDER_D", "front line of the field", 0.4)
PX0, PX1 = F["F8"].x0, F["F8"].x1  # sunk panel in the rear wall
mid = float((PX0 + PX1) / 2) - Wf / 2
draft = 1.2
shell = [
    dict(
        inset=[
            [draft + 0.8, 0],
            [draft + 0.25, 0.25],
            [draft, 0.9],
            [0.0, float(BODY) - 0.45],
            [0.65, float(BODY) - 0.45],
            [0.65, float(BODY)],
        ],
        w=Wf,
        d=Df,
        r=float(T["F0"].r),
    ),
    dict(box=[Wf + 4, float(B1 - B0), float(BANDZ) + 2], at=[0, float(B0 + B1) / 2 - Df / 2, -2], r=0.2, cut=True),
    dict(box=[float(PX1 - PX0), 5.0, 31.8 + 2], at=[mid, -Df / 2 + 1.3 - 2.5, -2], r=0.2, cut=True),
]
P.part(
    "case_shell",
    "Case shell: walls and floor in one piece",
    "chassis",
    dict(w=W, d=D, h=BODY),
    dims=dict(
        wall_draft=drw(1.2, "REAR_D", "F5, each side", 0.3),
        bottom_edge_r=drw(0.9, "REAR_D", "F5 lower corners", 0.3),
        corner_r=T["F0"].r,
        plate_field_y0=B0,
        plate_field_y1=B1,
        plate_field_depth=BANDZ,
        rear_panel_x0=PX0,
        rear_panel_x1=PX1,
        rear_panel_top_z=rear(35.8, "upper edge of the sunk panel, above the desk"),
        rear_panel_depth=photo(1.3, "UNDER", "the rear edge steps in by 1.3 mm over the panel", 0.3),
        rear_panel_bevel=drw(1.25, "REAR_D", "F8 to F0", 0.3),
        seam_gap=rear(0.45, "dark groove under the cover", 0.15),
        seam_depth=rear(0.65, "side outline at the groove; read on the sister MM-1 as well", 0.2),
    ),
    profile=dict(
        what="rounded box that narrows by 1.2 mm on each side toward the bottom, a flat field across the underside for the joining plate, a sunk panel in the rear wall",
        base="underside of the shell, 4.05 mm above the desk",
        c="drw",
        src="REAR_D",
        tol=0.3,
        solids=shell,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#19191a",
    finish="fine matt grain",
    detail=[
        "The walls lean in by 1.2 mm toward the bottom; the lower edge is rounded 0.9 mm.",
        "A flat field 76 mm long runs across the whole underside and cuts a 5.5 mm high step out of both end walls; the joining plate lies in it.",
        "A sunk panel, 110 mm wide, takes up the middle of the rear wall and runs down to the lower edge.",
        "Front wall and end walls are plain.",
    ],
    refs=[
        ("REAR_D", "outline seen from behind"),
        ("UNDER", "underside straight on"),
        ("REAR", "rear wall"),
        ("REAL", "left end wall with the step, front wall"),
        ("LC1", "end wall of the sister by daylight"),
    ],
    build=[
        "Rounded box with draft.",
        "Cut the field for the plate from below, right through both end walls.",
        "Cut the rear panel 1.3 mm deep with a narrow bevel all round.",
        "Round the vertical edges 5 mm.",
    ],
    unknown=["wall thickness", "inside"],
)
P.part(
    "top_cover",
    "Top cover, brushed",
    "plate",
    dict(w=W, d=D, h=COVER, corner_r=T["F0"].r),
    dims=dict(edge_r=rear(0.5, "bright round along the upper edge", 0.2), edge_h=COVER),
    look=dict(type="plate"),
    material="metal or metal-look plate with a folded or moulded edge (est)",
    colour="#1c1c1d",
    finish="brushed, hairlines along the depth, black satin; bright line on the rounded edge",
    detail=[
        "The edge stands 3.15 mm high all round and is flush with the shell; a dark groove, 0.45 mm wide and 0.65 mm deep, lies below it.",
        "No screw is seen from above.",
    ],
    refs=[
        ("TOP", "outline and every opening"),
        ("FLAT", "brushed face"),
        ("REAR", "height of the edge and joint"),
        ("ENDWALL", "joint close up on the sister"),
    ],
    build=[
        "Plate with 5 mm corners and a 0.5 mm rounded upper edge.",
        "Cut the openings of the keys, the fader slot and the three windows.",
        "Offset the outline of the four corner keys by 0.4 mm for their openings; the kit's test build does not cut those.",
    ],
    unknown=["whether it is metal", "how it is fixed (screws under the feet, est)"],
)


def window(id, name, f, refs, what, slot=None, **kw):
    sheet = dict(inset=[[0, 0], [0, 0.08], [0.06, 0.12]], w=float(T[f].w), d=float(T[f].h), r=float(T[f].r))
    cut = (
        [
            dict(
                box=[float(slot.w), float(slot.h), 2],
                r=round(float(slot.w) / 2 - 0.05, 2),
                at=[round(float(slot.x - T[f].x), 2), round(float(slot.y - T[f].y), 2), -1],
                cut=True,
            )
        ]
        if slot
        else []
    )
    P.part(
        id,
        name,
        "lens",
        dict(
            w=T[f].w,
            d=T[f].h,
            h=est(0.12, "lies almost level with the brushed face; a fine edge is seen all round", 0.15),
            corner_r=T[f].r,
        ),
        profile=dict(what="flat sheet", c="drw", src="TOP", tol=0.3, solids=[sheet] + cut),
        look=dict(type="label", style="gloss window"),
        material="clear plastic with a dark print behind it (est)",
        colour="#151516",
        finish="gloss, mirrors the knobs",
        detail=what,
        refs=refs,
        build=["Thin sheet let into the cover, its face 0.1 mm proud."],
        unknown=["thickness"],
        **kw,
    )


window(
    "window_fx",
    "Window of the FX knobs",
    "F3",
    [("TOP", "outline"), ("FLAT", "outline and finish"), ("PITCH", "gloss, LEDs off"), ("KNOBS", "LED marks close up")],
    [
        "120 orange LED marks (15 round each knob) and 8 round red LEDs shine through; off, the marks are pale grey and the dots nearly black."
    ],
)
window(
    "window_pitch",
    "Window of the pitch fader",
    "F4",
    [("TOP", "outline"), ("PITCH", "gloss, scale and LED column"), ("LEFT", "slot and scale")],
    [
        "15 red LED bars on the left show the fader position.",
        "White scale on both sides of the slot; the slot goes through the window.",
    ],
    slot=T["F26"],
)
window(
    "window_deck",
    "Window of the deck figures 1 to 4",
    "F395",
    [("TOP", "outline and figures"), ("PITCH", "figures off"), ("FLAT", "figure 2 lit")],
    ["The figures only show when lit; off they are dark grey on black."],
)

P.part(
    "foot",
    "Rubber foot, square with a screw well",
    "foot",
    dict(w=U["F2"].w, d=U["F2"].h, h=FOOT),
    dims=dict(
        corner_r=U["F2"].r,
        sole_edge_r=rear(0.9, "rounded edge of the sole", 0.2),
        side_draft=rear(0.5, "each side leans in", 0.2),
        well_dia=photo(8.1, "UNDER", "dark ring round the screw", 0.5),
        screw_from_outer_edge_x=drw(8.4, "UNDER_D", "F43 to the side of the foot", 0.4),
        screw_from_outer_edge_y=drw(9.2, "UNDER_D", "F43 to the rear side of the foot", 0.4),
    ),
    profile=dict(
        what="square block, heights from the desk up, with a round well for its screw toward the outer rear corner (drawn for the foot at the rear left)",
        c="drw",
        src="UNDER_D",
        tol=0.4,
        solids=[
            dict(
                inset=[[1.3, 0], [0.75, 0.3], [0.5, 0.95], [0, float(FOOT)]],
                w=float(U["F2"].w),
                d=float(U["F2"].h),
                r=float(U["F2"].r),
            ),
            dict(
                cyl=[8.1, 3.2],
                at=[round(float(U["F43"].x - U["F3"].x), 2), round(float(U["F43"].y - U["F3"].y), 2), -0.4],
                cut=True,
            ),
        ],
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#141415",
    finish="matt",
    refs=[
        ("UNDER", "four feet straight on"),
        ("UNDER_D", "size and place"),
        ("REAR", "height and side outline"),
        ("PLATES", "two real feet close up"),
    ],
    build=["Rounded square block, sole edge rounded.", "Round well through the sole for the screw."],
    unknown=["depth of the well"],
)
P.part(
    "foot_screw",
    "Screw in the foot, cross head",
    "screw",
    dict(dia=U["F40"].w, h=est(1.8, "usual pan head", 0.5)),
    dims=dict(cross_w=drw(4.0, "UNDER_D", "drawn cross", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#101011",
    finish="black",
    refs=[("UNDER", "in all four feet"), ("UNDER_D", "place and size")],
    build=["Pan head with a cross recess, sunk in the well of the foot."],
    unknown=["thread", "length"],
)
XY = lambda w, d: [[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2]]
P.part(
    "joining_plate",
    "Joining plate with two ribs and a slot",
    "panel",
    dict(w=U["F46"].w, d=U["F46"].h, h=est(1.5, "sheet as thick as it looks beside the screw heads", 0.4)),
    dims=dict(
        corner_r=U["F46"].r,
        slot_len=U["F47"].w,
        slot_w=U["F47"].h,
        rib_len=photo(115.3, "UNDER", "each rib, 108 to 784 px", 0.6),
        rib_w=photo(8.5, "UNDER", "each rib, 775 to 825 px", 0.5),
        rib_from_middle=photo(20.3, "UNDER", "middle of a rib from the slot", 0.5),
        rib_h=est(1.2, "height of the pressed rib, from its shading", 0.6),
        bridge=photo(2.0, "PLATES", "narrow bridge in the middle of the slot, real unit", 1.0),
    ),
    profile=dict(
        what="steel sheet with a long slot; two pressed ribs stand up toward the desk. Heights from the shell down",
        c="photo",
        src="UNDER",
        tol=0.5,
        solids=[
            dict(box=[float(U["F46"].w), float(U["F46"].h), 1.5], r=float(U["F46"].r)),
            dict(inset=[[0, 0], [0, 1.5], [1.2, 2.7]], w=115.3, d=8.5, r=4.2, at=[0, 20.3, 0]),
            dict(inset=[[0, 0], [0, 1.5], [1.2, 2.7]], w=115.3, d=8.5, r=4.2, at=[0, -20.3, 0]),
            dict(box=[float(U["F47"].w), float(U["F47"].h), 6], r=2.0, at=[0, 0, -2], cut=True),
            dict(box=[2.0, float(U["F47"].h), 1.4], at=[0, 0, 0]),
        ],
    ),
    look=dict(type="plate"),
    material="steel sheet",
    colour="#1b1b1c",
    finish="black paint, slightly glossy with orange peel",
    detail=[
        "Unscrew it, slide it half way under the next module and screw it down again: it joins two modules.",
        "The guide draws it flat; the ribs are read off the maker's picture and the real photo.",
    ],
    refs=[
        ("UNDER", "straight on"),
        ("PLATES", "two real plates close up"),
        ("UNDER_D", "size, slot, screws and how it joins two modules"),
    ],
    build=["Sheet with 5.7 mm corners.", "Cut the slot, leave a narrow bridge in the middle.", "Two pressed ribs, 115 x 8.5 mm."],
    unknown=["thickness", "height of the ribs"],
)
P.part(
    "plate_screw",
    "Screw of the joining plate",
    "screw",
    dict(dia=U["F48"].w, h=est(3.0, "high pan head in the real photo", 0.8)),
    dims=dict(cross_w=drw(5.8, "UNDER_D", "drawn cross", 0.6)),
    look=dict(type="screw"),
    material="steel",
    colour="#121213",
    finish="black",
    profile=dict(
        what="pan head", c="photo", src="PLATES", tol=0.6, rz=[[0, 0], [4.2, 0], [4.25, 1.2], [3.8, 2.2], [2.7, 2.8], [0, 3.0]]
    ),
    refs=[("PLATES", "real screw close up"), ("UNDER", "two screws"), ("UNDER_D", "place and size")],
    build=["Pan head with a cross recess."],
    unknown=["thread"],
)
P.part(
    "field_screw",
    "Small sunk screw beside the joining plate",
    "screw",
    dict(dia=drw(4.6, "UNDER_D", "inner circle on step 2", 0.5), h=est(1.0, "sunk", 0.6)),
    dims=dict(well_dia=drw(8.2, "UNDER_D", "outer circle on step 2", 0.6)),
    look=dict(type="screw"),
    material="steel",
    colour="#101011",
    finish="black",
    detail=["Hidden by the joining plate on a single unit; seen in the photo of joined modules."],
    refs=[("PLATES", "between two plates"), ("UNDER_D", "step 2 of the drawing")],
    build=["Small cross-head screw in a round well."],
    unknown=["size of the thread"],
)
P.part(
    "rating_label",
    "Rating label on the underside",
    "label",
    dict(w=U["F1"].w, d=U["F1"].h, h=est(0.15, "foil", 0.1)),
    look=dict(type="label"),
    material="foil",
    colour="#101011",
    finish="satin black, white print",
    dims=dict(corner_r=U["F1"].r),
    profile=dict(
        what="foil", c="drw", src="UNDER_D", tol=0.4, solids=[dict(box=[float(U["F1"].w), float(U["F1"].h), 0.15], r=2.0)]
    ),
    detail=[
        "Holds the maker's logo, model name, approval marks, serial number and date code: leave it blank or set neutral lines."
    ],
    refs=[("UNDER", "same label with the name MM-1"), ("UNDER_D", "place and size"), ("PLATES", "real label")],
    build=["Thin sheet with 2 mm corners."],
)

# ---- control pieces ------------------------------------------------------------------------------------------------------
KH = photo(
    15.0,
    "LEFT",
    "rings of the profile laid over the knob in LEFT and RIGHT with the solved cameras; the sister DC-1 reads 14.9 from behind",
    0.3,
)
KN = [
    [5.1, 0],
    [5.1, 1.4],
    [7.1, 1.4],
    [7.25, 1.8],
    [7.25, 6.0],
    [7.1, 9.0],
    [6.85, 11.6],
    [6.6, 12.8],
    [6.2, 13.6],
    [5.3, 14.25],
    [3.5, 14.7],
    [1.8, 14.95],
    [0, 15.0],
]
P.part(
    "fx_knob",
    "FX encoder knob, rubber, no pointer",
    "encoder",
    dict(dia=rear(14.5, "widest part", 0.4), h=KH),
    dims=dict(
        gap_below=rear(1.4, "the cap starts this high above the panel", 0.2),
        collar_dia=rear(10.2, "black collar under the cap", 0.3),
        shoulder_dia=rear(12.4, "below the rounded top edge", 0.4),
        dome_h=rear(1.2, "the top is slightly domed", 0.3),
        drawn_dia=T["F119"].w,
    ),
    profile=dict(kind="revolve", what="heights from the panel", base="panel", rz=KN, c="photo", src="REAR", tol=0.3),
    look=dict(type="encoder", style="smooth no_pointer", cap_color="#202021"),
    material="soft-touch rubber over plastic",
    colour="#202021",
    finish="matt, soft touch",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual encoder with a switch", 0.3)),
    mount="push fit on an encoder shaft (est)",
    detail=[
        "Smooth, no ribs and no pointer: the ring of 15 LED marks shows the value.",
        "Turned by 14.5 mm at the foot, slightly narrower at the top, edge rounded about 1.5 mm, top slightly domed.",
    ],
    refs=[
        ("REAR", "side outline of four knobs"),
        ("KNOBS", "real knobs close up"),
        ("PITCH", "real knobs, lights off"),
        ("TOP", "plan"),
        ("LEFT", "angled"),
    ],
    build=["Revolve the profile.", "Rubber material without gloss."],
    unknown=["shaft", "whether it also clicks"],
)
P.part(
    "fx_led",
    "Round LED below a knob",
    "led",
    dict(dia=T["F268"].w, h=est(0.14, "shines through the window: drawn level with its face", 0.05)),
    look=dict(type="led", light="#e8231c"),
    light=dict(colour="#e8231c", where="whole dot"),
    material="light through the window",
    colour="#2a1514",
    finish="gloss, off: nearly black",
    profile=dict(what="flat disc", c="drw", src="TOP", tol=0.2, rz=[[0, 0], [1.27, 0], [1.27, 0.14], [0, 0.14]]),
    refs=[("TOP", "place and size"), ("FLAT", "lit"), ("KNOBS", "off and dim")],
    build=["Emissive disc in the window."],
)

KEYH = photo(
    3.05,
    "LEFT",
    "key outlines laid over PLAY, minus and 7 in LEFT and RIGHT with the solved cameras; both sisters read 3.0 from behind",
    0.25,
)


def key(id, name, outer, inner, refs, light, kind_note, opening=True, solids=None, **kw):
    a, b = T[outer], T[inner]
    w, d = float(a.w), float(a.h)
    r = float(a.r) if "corner_r" in a.d else 2.5
    ri = float(b.r) if "corner_r" in b.d else 1.0
    prof = solids or [
        dict(inset=[[0, -1.0], [0, 2.55], [0.18, 2.85], [0.5, 3.0]], w=w, d=d, r=r),
        dict(inset=[[0, 0], [0, 0.06]], w=float(b.w), d=float(b.h), r=ri, at=[0, 0, 2.99], colour="#1a1918"),
    ]
    dims = dict(
        top_print_w=b.w,
        top_print_d=b.h,
        rim_w=(a.w - b.w) / 2,
        edge_r=rear(0.45, "rounded upper edge", 0.2),
        outer_corner_r=drw(r, "TOP", f"{outer}.r"),
    )
    if opening:
        dims.update(
            opening_w=a.w + est(0.5, "narrow dark gap round the key", 0.3),
            opening_d=a.h + est(0.5, "narrow dark gap round the key", 0.3),
            opening_corner_r=drw(r + 0.2, "TOP", "key corner plus the gap"),
        )
    P.part(
        id,
        name,
        "button",
        dict(w=a.w, d=a.h, h=KEYH, corner_r=drw(r, "TOP", f"{outer}.r")),
        dims=dims,
        profile=dict(
            what="translucent block with a dark printed field on top; heights from the panel, it goes on 1 mm below it",
            c="drw",
            src="TOP",
            tol=0.3,
            solids=prof,
        ),
        look=dict(type="button", style="framed", light=light, hole=dict(w=round(w + 0.5, 2), d=round(d + 0.5, 2))),
        material="translucent plastic or silicone with a printed top (est)",
        colour="#a7abb5",
        finish="satin edge, matt dark top print #45423f",
        light=dict(colour=light, where="the whole rim and the lettering; every key can show more than one colour"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "soft key in the review", 0.5)),
        refs=refs,
        detail=[kind_note, "Off, the rim is light grey (#a7abb5), the top dark brownish grey and the lettering pale grey."],
        build=[
            "Rounded block, upper edge rounded 0.45 mm.",
            "Dark print inside a clear rim.",
            "Lettering left clear so that it glows.",
        ],
        unknown=["switch under the key"],
        **kw,
    )


ORANGE, PINK = "#ff9a1f", "#f2545b"
key(
    "key_small",
    "Small key (1 to 8, LOAD, LOCK)",
    "F275",
    "F276",
    [
        ("TOP", "plan"),
        ("PITCH", "ten keys close up, lights off"),
        ("REAR", "height"),
        ("KNOBS", "LOAD lit red, LOCK lit blue"),
        ("LEFT", "angled, lit"),
    ],
    ORANGE,
    "Ten of these; the guide draws LOAD and LOCK 0.2 mm smaller, the picture shows them alike.",
)
key(
    "key_mini",
    "Mini key (search back and forward, minus, plus)",
    "F374",
    "F375",
    [("TOP", "plan"), ("COLOUR", "four keys close up"), ("LEFT", "angled, lit")],
    ORANGE,
    "Four of these.",
)
key(
    "key_large",
    "Large key (CUE, PLAY/PAUSE)",
    "F362",
    "F363",
    [("TOP", "plan"), ("COLOUR", "both keys close up, magenta and green"), ("JOGCLOSE", "real keys"), ("LEFT", "angled, lit")],
    "#38e04a",
    "Two of these. The printed field sits in the middle of the rim.",
)


def corner(out, inn, flip=1):
    o, i = T[out], T[inn]
    cx, cy = float(o.x), float(o.y)
    S = lambda s: [[round(p[0] - cx, 2), round(p[1] - cy, 2)] for p in simplify(s.pts + [s.pts[0]], 0.03)]
    grow = lambda L, e: [
        [x - math.copysign(e, x) if abs(x) > 3 else x, y - math.copysign(e, y) if abs(y) > 3 else y] for x, y in L
    ]
    return [
        dict(xy=S(o), h=3.65, at=[0, 0, -1.0]),
        dict(xy=grow(S(o), 0.3), h=0.35, at=[0, 0, 2.65]),
        dict(xy=S(i), h=0.06, at=[0, 0, 2.99], colour="#1a1918"),
    ]


CR = [
    ("TOP", "plan, outline point by point"),
    ("PITCH", "DECK key close up"),
    ("COLOUR", "SYNC and TAP keys close up"),
    ("LEFT", "all four, lit"),
]
key(
    "key_corner_a",
    "Corner key with a hollow side (DECK; TAP turned by 180 degrees)",
    "F319",
    "F320",
    CR,
    ORANGE,
    "The hollow side follows the jog, 57 mm from its middle: 4 mm from the skirt and 6.5 mm from the rim.",
    opening=False,
    solids=corner("F319", "F320"),
)
key(
    "key_corner_b",
    "Corner key, mirrored (SCRATCH; SYNC turned by 180 degrees)",
    "F384",
    "F385",
    CR,
    ORANGE,
    "Mirror image of the DECK key.",
    opening=False,
    solids=corner("F384", "F385"),
)

JH = rear(14.4, "top of the jog above the panel, read at its rear edge", 0.5)
JR = [
    [43.0, 0.0],
    [43.0, 0.4],
    [52.95, 0.4],
    [53.05, 0.7],
    [52.3, 1.7],
    [49.6, 1.8],
    [49.6, 3.1],
    [50.2, 3.3],
    [50.5, 4.3],
    [50.0, 5.4],
    [44.6, 13.2],
    [43.6, 14.1],
    [42.6, 14.4],
    [41.2, 14.4],
    [41.2, 13.9],
    [0, 13.9],
    [0, 0],
]
N = 25
RD, ZD, LD = 47.3, 9.0, math.atan2(7.8, 5.4)
BR = 7.5
dimples = [
    dict(
        ball=BR * 2,
        at=[
            (RD + (BR - 1.3) * math.sin(LD)) * math.sin(a),
            (RD + (BR - 1.3) * math.sin(LD)) * math.cos(a),
            ZD + (BR - 1.3) * math.cos(LD) - BR,
        ],
        cut=True,
    )
    for a in [math.radians(90 + 360 / N * i) for i in range(N)]
]
P.part(
    "jog_rim",
    "Jog wheel, sloping rim with finger dimples",
    "jog",
    dict(
        dia=T["F7"].w,
        h=JH,
        top_dia=T["F8"].w,
        skirt_dia=photo(106.1, "FLAT", "outer edge of the bright ring, r 53.05; the guide draws it at 104.9", 0.5),
    ),
    dims=dict(
        skirt_top_dia=photo(104.6, "LEFT", "upper edge, bright line at 1.7 mm above the panel", 0.5),
        skirt_drawn_dia=T["F5"].w,
        skirt_z0=est(0.4, "a thin black gap is seen under the skirt", 0.3),
        skirt_h=photo(1.3, "LEFT", "bright line to the lower edge", 0.4),
        rim_dia=T["F7"].w,
        top_dia=T["F8"].w,
        plate_recess_dia=T["F9"].w,
        side_lean_deg=rear(34.7, "side against the vertical", 1.5),
        widest_above_panel=rear(4.3, "widest line of the rim", 0.4),
        dimple_count=drw(25, "TOP", "F337 to F361", 0),
        dimple_pitch_deg=drw(14.4, "TOP", "360 / 25", 0.1),
        first_dimple_deg=drw(
            90, "TOP", "F337: the right end of the line through the middle; degrees from the rear, clockwise", 0.5
        ),
        dimple_w=T["F337"].h,
        dimple_len=est(8.6, "round on the slope: as long as it is wide", 0.8),
        dimple_centre_r=photo(47.3, "FLAT", "ring of dimple centres; the guide draws it at 47.1", 0.4),
        dimple_depth=est(1.3, "from the shading in the photos", 0.5),
    ),
    profile=dict(
        what="turned body with skirt and 25 round dimples; heights from the panel",
        base="panel",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[dict(rz=JR)] + dimples,
    ),
    look=dict(
        type="jog_wheel", style="scalloped", rim_color="#1c1c1d", top_color="#2a2a2c", scallops=25, scallop_len_mm=8.6, hub_dia=0
    ),
    material="black plastic",
    colour="#1c1c1d",
    finish="satin, half gloss",
    detail=[
        "25 round dimples on a side that leans by 35 degrees.",
        "Below the rim a thin skirt, 106 mm wide, stands out 2.5 mm; a dark gap separates the two and another lies between skirt and panel.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("TOP", "five circles and 25 dimples"),
        ("REAR", "side outline"),
        ("COLOUR", "rim, dimples and skirt close up"),
        ("JOGCLOSE", "real jog"),
        ("JOGRULE", "rule across the jog"),
        ("LEFT", "angled"),
    ],
    build=["Revolve the profile.", "Press 25 shallow round dimples square to the slope.", "Set the metal disc into the top."],
    unknown=["bearing", "depth of the dimples", "gap under the skirt"],
)
P.part(
    "jog_plate",
    "Jog wheel, touch disc",
    "jog",
    dict(dia=T["F9"].w, h=est(0.45, "sheet let into the rim, about level with it", 0.3)),
    look=dict(type="label"),
    profile=dict(what="flat disc", c="drw", src="TOP", tol=0.3, rz=[[0, 0], [41.05, 0], [41.05, 0.4], [40.95, 0.45], [0, 0.45]]),
    dims=dict(groove_pitch=est(0.35, "fine spun lines, not countable", 0.2)),
    material="metal sheet, black anodised (est)",
    colour="#2a2a2c",
    finish="spun: fine circular grooves, strong hourglass highlights from the middle",
    detail=["Touch sensitive.", "No print, no hub."],
    refs=[("TOP", "circle F9"), ("REAL", "real disc with highlights"), ("FLAT", "spun look"), ("JOGCLOSE", "real disc")],
    build=["Disc with an anisotropic spun material."],
    unknown=["thickness"],
)
FH = photo(
    16.2,
    "LEFT",
    "roof outline laid over the cap in LEFT and RIGHT with the solved cameras; the sister MM-1 reads 16.05 from behind",
    0.3,
)
FCw, FCd = rear(18.9, "lower edge", 0.3), photo(9.5, "FLAT", "front to back at the foot", 0.4)
P.part(
    "fader_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(cap=dict(w=FCw, d=FCd, h=FH, color="#17171a", finish="satin", line=True, line_color="#f4f4f4")),
    dims=dict(
        base_above_panel=rear(1.5, "gap under the cap", 0.3),
        top_w=rear(17.4, "upper edge", 0.3),
        top_d=photo(4.6, "LEFT", "roof from front to back", 0.6),
        line_w=photo(1.5, "FLAT", "white line", 0.3),
        drawn_w=T["F57"].w,
        drawn_d=T["F57"].h,
    ),
    profile=dict(
        what="wedge: narrow roof, wider foot; white line over the roof and down both sides. Heights from the panel",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(
                pts=[[-9.45, 1.5], [-8.75, 15.8], [-8.4, 16.2], [8.4, 16.2], [8.75, 15.8], [9.45, 1.5]],
                d=12,
                within=dict(
                    side=[
                        [-4.75, 1.5],
                        [-2.5, 15.3],
                        [-1.9, 16.1],
                        [-1.4, 16.2],
                        [1.4, 16.2],
                        [1.9, 16.1],
                        [2.5, 15.3],
                        [4.75, 1.5],
                    ],
                    w=22,
                ),
            ),
            dict(
                pts=[[-9.5, 1.5], [-8.8, 15.85], [-8.45, 16.26], [8.45, 16.26], [8.8, 15.85], [9.5, 1.5]], d=1.5, colour="#f4f4f4"
            ),
            dict(box=[1.2, 4.0, 3.0], at=[0, 0, -1.5], colour="#8a8a8c"),
        ],
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#17171a",
    finish="satin black",
    motion=dict(kind="slide", travel_mm=drw(60.0, "TOP", "end marks; the rule in the photo says the same", 0.4)),
    mount="push fit on the slider lever (est)",
    refs=[
        ("REAR", "outline from behind"),
        ("LEFT", "side outline and line"),
        ("PITCH", "real cap at the lower end"),
        ("CAPS", "same kind of cap on the sister, from the side"),
        ("TOP", "plan"),
    ],
    build=["Loft from the foot to the roof.", "White line inlay 1.5 mm wide over the roof and down both sides."],
    unknown=["inside of the cap"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=F["F14"].w, hgt=F["F14"].h, recess=est(0.5, "metal front about level with the panel", 0.5)),
    dims=dict(hole_w=F["F20"].w, hole_h=F["F20"].h, tongue_w=F["F21"].w, tongue_h=F["F21"].h),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, black insert",
    colour="#b9b9bb shell, #0b0b0b insert",
    finish="bright metal",
    standard="usb-b-receptacle",
    refs=[("REALREAR", "real socket"), ("REAR", "size and place"), ("REAR_D", "same socket on the sister")],
    build=["Square metal frame, black D-shaped hole with the tongue."],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=F["F13"].w, hgt=F["F13"].h, recess=est(4, "usual depth of the standard slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    material="opening in the shell",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("REAR", "slot in the wall"), ("REALREAR", "slot under the lock sign"), ("REAR_D", "size and place")],
    build=["Rounded slot, 7 x 3 mm."],
)

# ---- places: case --------------------------------------------------------------------------------------------------------
P.place("case_shell", "body", W / 2, D / 2, FOOT)
P.place("top_cover", "cover", W / 2, D / 2, SEAM)
for w, f in (("window_fx", "F3"), ("window_pitch", "F4"), ("window_deck", "F395")):
    P.place(w, w, T[f].x, T[f].y, H, parent="cover")
# the well sits near the outer corner: turned or mirrored for each foot (drawn for the foot at the rear left)
for n, f, rot, mir, s in (
    ("rear_left", "F3", None, None, "F43"),
    ("rear_right", "F2", None, True, "F40"),
    ("front_left", "F5", 180, True, "F541"),
    ("front_right", "F4", 180, None, "F544"),
):
    P.place("foot", f"foot_{n}", U[f].x, U[f].y, 0, rot=rot, mirror=mir, parent="body")
    P.place(
        "foot_screw", f"foot_screw_{n}", U[s].x, U[s].y, est(2.6, "head just inside the well", 0.8), face="bottom", parent="body"
    )
ZP = FOOT + BANDZ
P.place("joining_plate", "joining_plate", U["F46"].x, U["F46"].y, ZP, face="bottom", parent="body")
for i, f in enumerate(("F48", "F51")):
    P.place("plate_screw", f"plate_screw_{i + 1}", U[f].x, U[f].y, ZP - 1.5, face="bottom", parent="joining_plate")
P.place(
    "field_screw",
    "field_screw",
    drw(11.5, "UNDER_D", "step 2: left of the plate's place", 1),
    drw(130.9, "UNDER_D", "step 2", 1),
    ZP,
    face="bottom",
    parent="body",
    note="under the joining plate; which side is read from the drawing of the sister LC-1",
)
P.place("rating_label", "rating_label", U["F1"].x, U["F1"].y, FOOT, face="bottom", parent="body")

# ---- places: controls ----------------------------------------------------------------------------------------------------
KX, KY = ("F119", "F140", "F161", "F182"), ("F203", "F224", "F245", "F266")
LED = ("F268", "F269", "F270", "F10", "F271", "F272", "F273", "F274")
for i, f in enumerate(KX + KY):
    P.put(
        "fx_knob",
        f"fx.knob_{i + 1}",
        T[f],
        "fx",
        f"FX control {i + 1}",
        manual_ref="FX Control",
        scale=dict(leds=15, r0_mm=10.2, r1_mm=12.4, from_deg=-157.5, to_deg=157.5, color="#ff9a5a"),
    )
    P.put("fx_led", f"fx.led_{i + 1}", T[LED[i]], "fx", f"LED of FX control {i + 1}")
for i, f in enumerate(("F275", "F278", "F280", "F282", "F288", "F290", "F292", "F294")):
    P.put("key_small", f"fx.key_{i + 1}", T[f], "fx", f"FX key {i + 1}", cap_text=str(i + 1), manual_ref="FX Control")
P.put("key_small", "browse.load", T["F303"], "browse", "Load", cap_text="LOAD")
P.put("key_small", "browse.lock", T["F312"], "browse", "Key lock", cap_text="LOCK")
P.put(
    "fader_cap",
    "pitch.fader",
    T["F57"],
    "pitch",
    "Pitch fader",
    slot=dict(x=T["F26"].x, y0=T["F26"].y0, y1=T["F26"].y1, w=T["F26"].w),
    manual_ref="Pitch Fader",
)
P.put("key_corner_a", "deck.deck", T["F319"], "deck", "Deck select", cap_text="DECK", manual_ref="Deck Navigation")
P.put("key_corner_b", "deck.scratch", T["F384"], "deck", "Scratch mode", cap_text="SCRATCH")
P.put(
    "key_corner_b", "transport.sync", T["F2"], "transport", "Sync", rot_deg=180, cap_text="SYNC", manual_ref="Transport Control"
)
P.put("key_corner_a", "transport.tap", T["F1"], "transport", "Tap tempo", rot_deg=180, cap_text="TAP")
P.put("jog_rim", "deck.jog", T["F7"], "deck", "Touch-sensitive platter", manual_ref="Touch Sensitive Platter")
P.place("jog_plate", "deck.jog_plate", T["F9"].x, T["F9"].y, H + 13.9, parent="deck.jog")
P.put("key_large", "transport.cue", T["F362"], "transport", "Cue", cap_text="CUE", light="#e07cf2")
P.put("key_large", "transport.play", T["F367"], "transport", "Play / pause", cap_icon="play_pause", light="#38e04a")
P.put("key_mini", "transport.search_back", T["F374"], "transport", "Search back", cap_text="◄◄")
P.put("key_mini", "transport.search_fwd", T["F372"], "transport", "Search forward", cap_text="►►")
P.put("key_mini", "transport.minus", T["F378"], "transport", "Pitch bend minus", cap_text="−")
P.put("key_mini", "transport.plus", T["F376"], "transport", "Pitch bend plus", cap_text="+")
zr = lambda f, k="z": F[f].n(k) + FOOT
P.put("usb_b", "rear.usb", (F["F14"].x, zr("F14")), "rear", "USB", face="rear", label="USB")
P.put("kensington", "rear.lock", (F["F13"].x, zr("F13")), "rear", "Security slot", face="rear")

# ---- printing ------------------------------------------------------------------------------------------------------------
WHITE, SMOKE = "#ececec", "#6e6e70"
P.brand([8.3, 5.6, 44.5, 13.3], "TOP", "maker logo")
P.brand([80.0, 7.4, 114.8, 11.3], "TOP", "product line and model name")
q = T.box(117, 8, 145, 12)
P.print("printed_text", q.rect, "TOP", text="MIDI CONTROLLER", size_mm=q.h, color=WHITE)
for i, f in enumerate(KX + KY):
    x, y = float(T[f].x), float(T[f].y)
    P.print(
        "printed_ticks",
        [round(x - 12.4, 2), round(y - 12.4, 2), round(x + 12.4, 2), round(y + 12.4, 2)],
        "TOP",
        centre=[round(x, 2), round(y, 2)],
        r0=10.2,
        r1=12.4,
        marks=[[round(-157.5 + 22.5 * k, 1), 0.8] for k in range(15)],
        color=SMOKE,
        level=0.13,
        note="LED marks behind the window, round ends; off pale grey, lit orange #ff9a5a, one or several at a time",
    )
for f in [f"F{i}" for i in range(11, 26)]:
    P.print(
        "printed_line",
        T[f].rect,
        "TOP",
        line_mm=T[f].h,
        color="#e8231c" if f == "F18" else "#3a3a3c",
        level=0.13,
        note="LED bar behind the window, round ends; lit red, off dark grey",
    )
long_ = {"F27", "F28", "F29", "F42", "F43", "F44"}
for k, g in enumerate(
    (
        ["F27"] + [f"F{i}" for i in range(30, 36)] + ["F28"] + [f"F{i}" for i in range(36, 42)] + ["F29"],
        ["F42"] + [f"F{i}" for i in range(45, 51)] + ["F43"] + [f"F{i}" for i in range(51, 57)] + ["F44"],
    )
):
    for f in g:
        P.print(
            "printed_line",
            T[f].rect,
            "TOP",
            line_mm=T[f].h if f in long_ else photo(0.4, "FLAT", "short marks; the guide draws them 0.26", 0.1),
            color=WHITE,
            level=0.13,
        )
top_ = 3.05


def word(t, x0, y0, x1, y1, on, color="#c9c4bb", **k):
    b = T.box(x0, y0, x1, y1)
    P.print("printed_text", b.rect, "TOP", text=t, size_mm=b.h, color=color, on=on, **k)


for i, f in enumerate((277, 287, 286, 285, 302, 301, 299, 298)):
    s = T[f"F{f}"]
    P.print("printed_text", s.rect, "TOP", text=str(i + 1), size_mm=s.h, color="#c9c4bb", on=f"fx.key_{i + 1}")
word("LOAD", 122.5, 23.5, 134.8, 27.3, "browse.load")
word("LOCK", 122.5, 41, 134.8, 45.4, "browse.lock")
word("DECK", 17, 151, 27, 155.2, "deck.deck")
word("SCRATCH", 118.5, 151, 135.8, 155.2, "deck.scratch")
word("SYNC", 17, 245.7, 27, 249.7, "transport.sync")
word("TAP", 128, 245.7, 135.8, 249.7, "transport.tap")
word("CUE", 25, 272, 36, 278, "transport.cue")
P.print(
    "printed_icon",
    [T["F369"].x0, T["F371"].y0, T["F371"].x1, T["F371"].y1],
    "TOP",
    icon="play and pause",
    outlines=[
        [[round(float(a), 2), round(float(b), 2)] for a, b in simplify(T["F369"].pts + [T["F369"].pts[0]], 0.05)],
        *[
            [
                [float(T[f].x0), float(T[f].y0)],
                [float(T[f].x1), float(T[f].y0)],
                [float(T[f].x1), float(T[f].y1)],
                [float(T[f].x0), float(T[f].y1)],
            ]
            for f in ("F370", "F371")
        ],
    ],
    color="#c9c4bb",
    on="transport.play",
)
for f, n, i in (
    ("F381", "transport.search_back", "two triangles to the left"),
    ("F380", "transport.search_fwd", "two triangles to the right"),
    ("F383", "transport.minus", "minus"),
    ("F382", "transport.plus", "plus"),
):
    s = T[f]
    P.print(
        "printed_icon",
        s.rect,
        "TOP",
        icon=i,
        outline=[[round(float(a), 2), round(float(b), 2)] for a, b in simplify(s.pts + [s.pts[0]], 0.03)],
        color="#c9c4bb",
        on=n,
    )
for t, f in (("1", 400), ("2", 399), ("3", 398), ("4", 397)):
    s = T[f"F{f}"]
    P.print(
        "printed_text",
        [
            photo(round(float(v) + e, 2), "FLAT", "read 1.0 mm lower and 0.2 mm further left than the guide draws it", 0.3)
            for v, e in zip(s.rect, (-0.2, 1.0, -0.2, 1.0))
        ],
        "FLAT",
        text=t,
        size_mm=s.h,
        color="#ffd23a" if t == "2" else "#2c2523",
        level=0.13,
        note="deck figure behind the window: lit yellow, off almost black",
    )
# rear wall: the real unit (2013) has the small signs; the maker's present picture shows a large product name on both sides of the socket
P.print(
    "printed_icon",
    [F["F65"].x0, zr("F65", "z0"), F["F65"].x1, zr("F65", "z1")],
    "REAR_D",
    icon="USB trident",
    outline=[[round(float(a), 2), round(float(b) + float(FOOT), 2)] for a, b in simplify(F["F65"].pts + [F["F65"].pts[0]], 0.03)],
    color=WHITE,
    face="rear",
)
P.print(
    "printed_text",
    [rear(72.5, "word", 0.2), rear(8.2, "word", 0.2), rear(78.9, "word", 0.2), rear(11.2, "word", 0.2)],
    "REAR",
    text="USB",
    size_mm=3.0,
    color=WHITE,
    face="rear",
)
P.print(
    "printed_icon",
    [F["F12"].x0, zr("F12", "z0"), F["F12"].x1, zr("F12", "z1")],
    "REAR_D",
    icon="padlock with the letter K",
    outline=[[round(float(a), 2), round(float(b) + float(FOOT), 2)] for a, b in simplify(F["F12"].pts + [F["F12"].pts[0]], 0.03)],
    color=WHITE,
    face="rear",
    note="on the real unit (REALREAR); the maker's present picture leaves it out",
)

# ---- proof ---------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "FLAT",
        "work/flat.json",
        note="The eight pieces beyond 0.5 mm are four knobs and four keys with several outlines close together (LED ring, clear rim, printed field): the search took another line. The flat printing (scale, windows, lettering) lies within 0.1 mm of the guide drawing, and the two solved cameras confirm the keys.",
    )
for k, f in (("LEFT", "left"), ("RIGHT", "right"), ("REAL", "real")):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
P.gaps = [
    "right picture (end wall straight on): looked for, none found; both end walls are read from the two angled maker pictures with solved cameras.",
    "inside picture, exploded view and spare parts: looked for, none found; wall thickness, bosses, circuit board, jog bearing and fader inside are unknown.",
    "The underside was only found for the sister modules (maker picture of the MM-1, guide drawing of the LC-1, DJWORX photo of three joined modules). The end wall of the PL-1's own pictures shows the same step in the same place, and the rear wall the same feet.",
    "Feet: places from the guide drawing. In the maker's picture of the MM-1 underside plate and label agree within 0.5 mm; the feet and their screws lie 1 to 2 mm further out, most of it perspective, so take their places as +-1 mm.",
    "The step for the joining plate reads 5.2 mm high in one maker picture and 5.8 mm in the other; 5.5 is used. The well of the feet and the small field screw are not measured in depth.",
    "Estimated (tag est): thickness of the joining plate and height of its ribs, heights of the screw heads, thickness of the label, of the windows and of the jog disc, depth and length of the jog dimples, gap under the jog skirt, gap round the keys, key travel, depth of the security slot.",
    "The openings of the four corner keys follow the key outline with a gap of about 0.25 mm; the kit cuts only round and rectangular openings, so the test build leaves them out and the keys go through the cover.",
    "The checker says that DECK, SCRATCH, SYNC and TAP overlap the jog: only their bounding boxes do. Their hollow side runs 57 mm from the middle of the jog, 4 mm away from its skirt.",
    "Published height 57 mm fits the top of the FX knobs (42.0 + 15.0). The fader cap stands 1.2 mm higher in the maker's pictures.",
    "The task listed 157 x 305 x 60 mm; no source for it was found. The guide gives 305 x 152 x 57 mm (12.0 x 6.0 x 2.2 in).",
    "Rear wall: the maker's present picture prints a large product name beside the socket and leaves the lock sign out; the real unit of 2013 has the small USB sign, USB and a lock sign. The packet follows the real unit.",
    "The USB socket, its sign and the word USB lie on the sunk panel, 1.3 mm in from the rear wall; the kit places them on the wall itself, so the test build shows them 1.3 mm too far out. The guide draws the lock sign as in the outline here; the K inside it is left to be drawn.",
    "Materials (metal or plastic cover, kind of rubber, foil) are judged from photos, not stated by the maker.",
    "Key colours: every key can light in more than one colour; the packet gives those seen in the pictures.",
    "looked for pictures on: empowertribe (maker), bonedo, djworx, audiofanzine, marktplaats, Yahoo Auctions Japan (no PL-1 found). Refused or not readable and left alone: thomann, musicstore.de, juno, markertek, equipboard, bhphotovideo, manualmachine, musiciansfriend, adorama, sweetwater, one ebay page.",
]
P.brief = dict(
    summary="One-deck DJ module, 152 x 305 mm, black: eight smooth encoders with LED rings, ten small lit keys, pitch fader, 100 mm jog with 25 dimples, big CUE and PLAY keys.",
    start_from="The sister modules CMD MM-1, DC-1 (same shell, feet, joining plate, rear wall); key style 'framed'.",
    new_shapes=[
        "Corner keys with a hollow side that follows the jog (outline point by point in key_corner_a and key_corner_b).",
        "Joining plate with two pressed ribs under the case.",
        "Jog with a sloping rim, 25 round dimples and a thin skirt.",
    ],
)
P.play = [
    "FX knobs and keys 1 to 8: control the effects; each ring of LEDs shows a value.",
    "LOAD: loads the chosen track. LOCK: key lock.",
    "Pitch fader: 60 mm, a column of 15 LEDs beside it.",
    "DECK: switches between decks 1 to 4, shown by the lit figure.",
    "SCRATCH: the touch disc scratches. SYNC, TAP, CUE, PLAY/PAUSE: transport.",
    "Arrows: search. Minus and plus: pitch bend.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
