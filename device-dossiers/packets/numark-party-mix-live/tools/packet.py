"""Numark Party Mix Live packet. Run from the packet folder:
     MEASURE_KIT=<kit folder> /home/user/envs/measure/bin/python tools/packet.py        (needs the private raw folder, see sources.json)
For the siblings (Party Mix II, first Party Mix): copy this file. What differs sits in one section each:
SPEAKER BLOCK, LIGHT BALLS, REAR AND SIDE PARTS. The decks and the mixer are the same moulding."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-party-mix-live"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. SOURCES ----------------------------------------------------------------------------------------------------------
M = "manual/Party_Mix_Live_-_User_Guide_-_v1.3.pdf"
P.source("TOP", M, page=5, title="User guide v1.3 p.5: top view drawing", tag="drw", tol=0.2)
P.source("LEFT_D", M, page=6, title="User guide v1.3 p.6: left side drawing", tag="drw", tol=0.2)
P.source("SIDE_D", M, page=7, title="User guide v1.3 p.7: right side and rear drawings", tag="drw", tol=0.2)
P.source("SPEC", M, page=34, title="User guide v1.3 p.34: technical specifications")
P.source("HERO", "shopify_numark_partymixlive_angle_white_hires.png", title="Maker render, three-quarter view on white, 3000 px")
P.source(
    "DARK", "shopify_numark_partymixlive_angle_hires.png", title="Maker render, three-quarter view with party lights, 3000 px"
)
P.source("FRONT", "shopify_numark_partymixlive_front_white_hires.png", title="Maker render, straight front, 3000 px")
P.source("REAR", "shopify_numark_partymixlive_rear_white_hires.png", title="Maker render, straight rear, 3000 px")
P.source(
    "REAR_LIT", "shopify_numark_partymixlive_rear_hires.png", title="Maker render, straight rear with lit light balls, 3000 px"
)
P.source("SIDE_L", "Lights_Side-Left_web.png", title="Maker render, straight left side, 1200 px")
P.source("SIDE_R", "Lights_Side-Right_web.png", title="Maker render, straight right side, 1200 px")
P.source(
    "FLAT",
    "sera_numark-party-mix-live-top-down-flat-xl.jpg",
    title="Serato hardware page, straight-on top view, 1800 px",
    tag="photo",
    tol=0.3,
)
P.source("ORTHO", "shopify_partymixlive_ortho_hires.png", title="Maker render, straight-on top view, 1200 px")
P.source("SANGLE", "sera_numark-party-mix-live-front-angle-xl.jpg", title="Serato hardware page, three-quarter view, 1800 px")
P.source("PH_TOP", "inmusicbrands_Video.jpg", title="Maker photo of a real unit from above, 1464 px")
P.source(
    "PH_REAR", "inmusicbrands_Slider-1.jpg", title="Maker photo of a real unit, rear right corner with the light balls, 1464 px"
)
P.source("PH_DECK", "inmusicbrands_Slider-4.jpg", title="Maker photo of a real unit, right deck close up, 1464 px")
P.source("PH_SIDE", "inmusicbrands_Slider-6.jpg", title="Maker photo of a real unit, right side, 1464 px")
P.source(
    "PX_TOP",
    "zzounds_11_835444-1744161ded6a13d9c8011864be60efca.jpg",
    title="The photo of PH_TOP in full, 2018 px: a real unit from above",
)
P.source(
    "PX_REAR",
    "zzounds_2_835453-efd1442574d41cfcb2b8fd3f58cb8be4.jpg",
    title="The photo of PH_REAR in full, 2018 px: rear right corner of a real unit with the light balls",
)
P.source(
    "PX_DECK",
    "zzounds_5_835450-0c0bc6135bb61d506649cf76f25579c9.jpg",
    title="The photo of PH_DECK in full, 2018 px: right deck and front right corner of a real unit",
)
P.source(
    "PX_SIDE",
    "zzounds_7_835448-903d1dd00d8c44b2cda4bf924a9b2c41.jpg",
    title="The photo of PH_SIDE in full, 2018 px: right side of a real unit",
)
P.source(
    "PH_LEFT",
    "zzounds_3_835452-e213b17a30e52b57c3c0154181184e8b.jpg",
    title="Maker photo of a real unit, left wall with sockets, lit keys and mode lamps, 2018 px",
)
P.source(
    "PH_GRILLE",
    "zzounds_10_835445-8765b1edec3e58c0a33713280a06707f.jpg",
    title="Maker photo of a real unit, speaker grille close up, 2018 px",
)
P.source(
    "PH_MIX",
    "zzounds_4_835451-87756038a6ec9050102e48ebd9cb7369.jpg",
    title="Maker photo of a real unit, mixer knobs and LOAD keys close up, 2018 px",
)
P.source(
    "PH_FRONT",
    "zzounds_6_835449-1995e2230a83f54addaafe209d0bd820.jpg",
    title="Maker photo of a real unit, front right corner with all kinds of caps, 2018 px",
)
P.source(
    "PH_USE",
    "zzounds_1_835454-3b1e9449278abad1dd3c8f71071017d9.jpg",
    title="Maker photo of a real unit in use, whole unit from above at an angle, 2018 px",
)
P.source(
    "PH_OFF",
    "reverb_7f2e6798-304c-4f87-bdf4-a0d372b8f506.jpg",
    title="Used unit with its lights off, seen from the front, 800 px",
)
P.source(
    "PH_PROD",
    "marktplaats_fbcba235-2498-4a39-937b-49e867865af6.jpg",
    title="Used unit 3, a production unit straight from above, lights off, 1600 px",
)
P.source(
    "PH_ENDL",
    "marktplaats_54392687-1e95-489b-9ab4-98fce34f002d.jpg",
    title="Used unit 3, left end straight on, lights off, 1600 px",
)
P.source("PH_ENDR", "marktplaats_e9cbf55f-1cea-4c79-8422-303f9f44ec54.jpg", title="Used unit 3, right end, lights off, 1600 px")
P.source("PH_UNDER", "yimg_i-img1200x900-17974546478978vfxsfz36.jpg", title="Used unit 1, whole underside, 1200 px")
P.source(
    "PH_UNDER4",
    "imageflux_a9534320b69830a3242d406df64b7739.jpg",
    title="Used unit 4, whole underside with all four feet, 1280 px",
)
P.source("PH_LABEL", "yimg_i-img1200x900-17974546479160wxqwpd36.jpg", title="Used unit 1, rating label close up, 1200 px")
P.source(
    "PH_LABEL3",
    "marktplaats_81b48069-8cb7-40c7-9d6b-cd2cc9b3b5c2.jpg",
    title="Used unit 3, both labels on the underside, 1600 px",
)
P.source(
    "PH_CORNER",
    "yimg_i-img1200x900-17974546479332uvw96b36.jpg",
    title="Used unit 1, rear corner from below with the ring of a lost foot, 1200 px",
)
P.source(
    "PH_CAPS",
    "yimg_i-img1200x900-17974546478214mba7x536.jpg",
    title="Used unit 1, mixer close up with the MAIN knob and all three fader caps, lights off, 1200 px",
)
P.source("PH_BALLS", "yimg_i-img1200x900-17974546478802lmbn4h36.jpg", title="Used unit 1 from behind, light balls off, 1200 px")
P.source(
    "PH_REAR4",
    "imageflux_d68a01b5ea10e20624df63bb6b9b6b3e.jpg",
    title="Used unit 4 from behind and above, light balls off, 1280 px",
)
P.source("PH_FR", "yimg_i-img1200x900-17974546478399lxij7a36.jpg", title="Used unit 1 from the front right, lights off, 1200 px")
P.source("PH_FL", "yimg_i-img1200x900-17974546478593uqexpl36.jpg", title="Used unit 1 from the front left, lights off, 1200 px")
P.source("PH_IN", "nitrocdn_inputs.jpg", title="Digital DJ Tips: left wall of a real unit with its keys off")
P.source("VDJ", "virtualdj_layout.png", title="VirtualDJ hardware manual, top view with numbered controls")
P.source(
    "REV_CF",
    url="https://wearecrossfader.co.uk/blog/numark-party-mix-live-review/",
    title="Crossfader review: matt black case, four rubber feet, no vents in the base, hard plastic pads",
    kind="page",
)
P.source(
    "REV_DT",
    url="https://www.digitaldjtips.com/reviews/numark-party-mix-ii-live-review/",
    title="Digital DJ Tips review: plastic speaker grille, one speaker above each jog, clear prisms over the lights, round rubber feet",
    kind="page",
)
P.source(
    "USED_LM",
    url="https://long-mcquade.com/GearHunter/722032/Numark-PARTYMIX-LIVE.htm",
    title="Used unit that lost its rubber feet: the feet are stuck on",
    kind="page",
)

T = P.drawing("work/top.json", "TOP")
TP = P.drawing("work/top.json", "TOP")  # the printed layer alone, so that a word box never catches an edge or a callout
TP.F = {k: v for k, v in TP.F.items() if 9700 <= int(k[1:]) <= 11019}
d = lambda v, how, tol=0.2, src="TOP": drw(v, src, how, tol)
le = lambda v, how, tol=0.2: drw(v, "LEFT_D", how, tol)
ri = lambda v, how, tol=0.2: drw(v, "SIDE_D", how + " (right side drawing)", tol)
re_ = lambda v, how, tol=0.2: drw(v, "SIDE_D", how + " (rear drawing)", tol)
WHITE, RED, GREEN, BLUE, BLUE_T = (
    "#f4f4f4",
    "#e8203a",
    "#06ee58",
    "#2e6ef2",
    "#5a78f6",
)  # lit colours: hues read on five photos of real units (red 354, green 141, blue 220 at the sides and 227 in the letters)

# ---- 2. BODY -------------------------------------------------------------------------------------------------------------
W = pub(325.5, "SPEC", "the drawings are scaled to this width")
D = d(249.19, "outline of the top face, without the light balls")
H = drw(46.5, "LEFT_D+SIDE_D", "top face in three views: 46.54, 46.46, 46.50", 0.1)
FOOT = photo(
    3.93,
    "SIDE_L+SIDE_R+PH_UNDER",
    "flat bottom of the deep rear part above the desk: lower edge on both straight side renders; the photo from below agrees (the manual drawing stops above it)",
    0.3,
)
JX, JY = (60.254, 265.254), 124.272
P.identity = dict(
    brand="Numark",
    model="Party Mix Live",
    maker="inMusic",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2020, "SPEC", "manual v1.3 and the shop pages"),
    status="current",
    naming='Show as "in the style of a compact party controller with speakers"; never as the maker\'s product.',
    colours=["black"],
)
SIDE_YZ = [
    [0.0, 38.5],
    [0.0, 4.43],
    [0.5, 3.93],
    [62.9, 3.93],
    [72.4, 11.0],
    [248.69, 11.0],
    [249.19, 11.5],
    [249.19, 38.5],
]  # bottom case, side outline
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=d(3.0, "corner of the outline"),
    published=dict(
        width_mm=W,
        depth_mm=pub(256, "SPEC", "with the light balls, which stand 7.3 mm out of the rear wall"),
        height_mm=pub(66.4, "SPEC", "desk to knob tops"),
        weight_kg=pub(1.22, "SPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        front_bottom_above_desk_mm=le(11.0, "underside of the front part, from y 72.4 to the front wall"),
        overall_height_mm=drw(66.46, "LEFT_D+SIDE_D", "knob tops in three views: 66.50, 66.39, 66.49", 0.1),
        overall_depth_mm=d(256.48, "top face plus light balls"),
        top_edge_fillet_mm=d(0.53, "second outline line, F9724"),
    ),
    feet=dict(
        count=4,
        dia_mm=20,
        centres_mm=[[54.0, 225.12], [271.5, 225.12], [57.2, 16.05], [268.3, 16.05]],
        note="the two front feet stand on tall bosses of the bottom case, the two rear feet sit on its deep rear part; every foot stands in a low raised ring",
    ),
    engine=dict(
        body_color="#1c1c1d",
        face_color="#1b1b1c",
        top_color="#252526",
        legend_color=WHITE,
        legend_dim_color=WHITE,
        top_roughness=0.5,
        top_metalness=0.0,
        body_roughness=0.55,
        edge_round_mm=0.5,
        profile_yz=[[0, 3.93], [62.9, 3.93], [72.4, 11.0], [249.19, 11.0], [249.19, 46.5], [0, 46.5]],
    ),
    modules=[
        dict(id="speaker_block", y=[0, 58.93], finish="perforated plate"),
        dict(id="deck_left", x=[0, 120.33], y=[59.75, 249.19]),
        dict(id="mixer", x=[121.21, 204.32], y=[59.75, 249.19]),
        dict(id="deck_right", x=[205.2, 325.5], y=[59.75, 249.19]),
    ],
    seams=[
        dict(x=120.77, y0=59.75, y1=249.19, w=0.88, width_mm=0.88),
        dict(x=204.76, y0=59.75, y1=249.19, w=0.88, width_mm=0.88),
        dict(y=59.34, x0=0, x1=325.5, w=0.82, width_mm=0.82),
    ],
)
P.materials = [
    dict(part="top cover", material="ABS (est)", finish="matt black, very fine grain", color="#252526", src="PH_DECK+HERO"),
    dict(part="bottom case", material="ABS (est)", finish="matt black, fine grain", color="#1c1c1d", src="PH_REAR+HERO"),
    dict(part="speaker grille", material="plastic", finish="matt black", color="#262627", src="PH_REAR+REV_DT"),
    dict(
        part="light balls",
        material="clear plastic",
        finish="clear, cut in flat facets like a gem",
        color="#e8eef2",
        src="PH_REAR+PH_BALLS+REV_DT",
    ),
    dict(
        part="keys",
        material="milky plastic, printed black on top",
        finish="satin edge, matt black field; milky white when off, glowing when lit",
        color="#d4d2d2",
        src="PH_PROD+PH_ENDL",
    ),
]
P.specs = dict(
    power="12 V DC, 1.5 A from an external adapter (rating label)",
    weight_kg=1.22,
    speakers='two 2" drivers (52.5 mm), 4 ohm, 5 W each, 150 Hz to 20 kHz',
    software="Serato DJ Lite, VirtualDJ",
    jog="touch top",
    pads="8, hard plastic",
    lights="three RGB party lights at the rear",
)
P.io = [
    dict(panel="left", what="USB type B", count=1),
    dict(panel="left", what="MAIN out, 3.5 mm stereo jack", count=1),
    dict(panel="left", what="headphones, 3.5 mm stereo jack", count=1),
    dict(panel="left", what="speaker on/off slide switch", count=1),
    dict(panel="right", what="party light mode button", count=1),
    dict(panel="right", what="DC power socket, 12 V, 1.5 A", count=1),
    dict(panel="right", what="power slide switch", count=1),
    dict(panel="rear", what="party light behind a faceted ball", count=3),
]
P.check("overall height, desk to knob tops (mean of three drawings)", 66.46, 66.4, "SPEC", 0.5)
P.check("overall depth with the light balls (top drawing)", 256.48, 256, "SPEC", 0.5)
P.check("depth of the top face on the straight-on picture, width as scale (1281 x 981 px)", 249.27, 249.19, "FLAT", 0.5)
P.check(
    "height of the key tops above the desk: drawn outline of 23 key fields slid up and down on three real photos (medians 2.20, 2.15 and 2.02 above the panel)",
    48.62,
    48.5,
    "PH_LEFT+PH_FRONT+PX_DECK",
    0.3,
)
P.check("front screw wells, y read on the photo from below (four wells, mean)", 242.3, 241.83, "PH_UNDER", 0.7)
P.check(
    "height of ten knob tops, read on the three-quarter render through its solved camera (mean; 66.2 to 66.5)",
    66.37,
    66.4,
    "HERO",
    0.5,
)

# ---- 3. CASE -------------------------------------------------------------------------------------------------------------
END_R = [
    [0.0, 22.0],
    [1.2, 21.69],
    [5.65, 20.8],
    [10.11, 19.66],
    [15.31, 17.89],
    [19.76, 15.99],
    [24.21, 13.69],
    [28.67, 10.95],
    [32.38, 8.26],
    [35.35, 5.86],
    [36.83, 4.92],
    [37.58, 4.63],
    [39.06, 4.2],
    [39.5, 3.93],
]
END_F = [
    [0.0, 21.5],
    [1.2, 21.35],
    [6.4, 20.3],
    [12.34, 18.59],
    [17.53, 16.6],
    [21.99, 14.49],
    [26.44, 12.07],
    [28.67, 11.29],
    [30.89, 11.0],
]
WELLS = [(x, y, 20.06) for x in (8.6, 316.9) for y in (7.3, 85.6, 153.8, 241.8)] + [
    (94.75, 7.3, 3.93),
    (230.75, 7.3, 3.93),
    (107.4, 85.6, 11.0),
    (218.1, 85.6, 11.0),
    (118.0, 153.8, 11.0),
    (207.5, 153.8, 11.0),
    (118.0, 241.8, 11.0),
    (207.5, 241.8, 11.0),
]  # screw wells: x, y, height of the mouth
both = lambda E: [[0.0, 38.5]] + E + [[round(325.5 - x, 2), z] for x, z in reversed(E)] + [[325.5, 38.5]]
SEAM_L = [[0, 39.0], [180.7, 39.0], [182.3, 36.83], [223.5, 36.83], [225.0, 39.0], [249.19, 39.0]]
SEAM_R = [[0, 39.0], [198.9, 39.0], [200.5, 36.76], [213.5, 36.76], [215.0, 39.0], [249.19, 39.0]]
SEAM_B = [
    [0, 39.0],
    [82.0, 38.94],
    [87.5, 38.6],
    [91.1, 38.0],
    [94.6, 37.3],
    [98.2, 36.2],
    [101.7, 34.8],
    [105.2, 33.38],
    [220.3, 33.38],
    [224.6, 35.16],
    [228.2, 36.46],
    [231.8, 37.53],
    [235.3, 38.19],
    [238.9, 38.67],
    [242.5, 38.94],
    [325.5, 39.0],
]
P.part(
    "bottom_case",
    "Bottom case",
    "chassis",
    dict(w=W, d=D, h=drw(34.57, "LEFT_D+SIDE_D", "from the flat bottom at z 3.93 to the seam at z 38.5", 0.2)),
    dims=dict(
        front_bottom_z=le(11.0, "underside of the front part"),
        rear_bottom_z=FOOT,
        deep_part_y1=photo(62.9, "SIDE_L+SIDE_R+PH_UNDER", "the deep rear part ends here", 0.4),
        slope_y1=le(72.4, "the slope up to the front part ends here"),
        end_wall_bottom_z=photo(
            22.0, "REAR+FRONT", "straight end wall ends here; below it the end is cut away in a hollow curve", 0.4
        ),
        bottom_edge_r=le(0.5, "small rounding of the lower edges"),
        seam_gap_h=le(0.5, "dark line between the two case halves, z 38.5 to 39.0"),
        seam_gap_depth=est(0.5, "notch in the outline of the straight front render", 0.2),
        screw_well_count=photo(
            16, "PH_UNDER+PH_UNDER4", "counted on two units: one in each hollow end and two in the flat bottom, in four rows", 0
        ),
        screw_well_dia=drw(
            8.4, "LEFT_D", "round wells; on the photo from below the dark hole is 7.5 to 8.0 wide inside a small rounded rim", 0.3
        ),
        screw_well_rim_r=photo(0.3, "PH_UNDER", "small rounding of the mouth", 0.2),
        screw_well_depth=est(
            12.4,
            "in the hollow ends; 21.4 and 28.5 in the flat bottom, so that all screw heads stand at the same height z 32.4. All sixteen look black on four photos from below, no screw is seen",
            8,
        ),
        foot_ring_dia=photo(
            23.0, "PH_UNDER+PH_CORNER", "low raised ring round each rear foot, at its root; 22.0 at its edge", 0.5
        ),
        foot_ring_inner_dia=photo(21.0, "PH_UNDER+PH_CORNER", "inside of this ring", 0.4),
        foot_ring_h=photo(0.5, "PH_UNDER", "as the ring on the front bosses", 0.2),
        label_field=dict(
            rect=[135.0, 168.6, 190.3, 199.9],
            c="photo",
            src="PH_UNDER+PH_LABEL",
            tol=0.4,
            what="sunk field with sharp corners for the rating label, x0, y0, x1, y1",
        ),
        serial_field=dict(
            rect=[134.6, 214.7, 190.5, 231.1],
            c="photo",
            src="PH_UNDER+PH_LABEL3",
            tol=0.4,
            what="sunk field with sharp corners for the serial label",
        ),
        label_field_depth=est(0.3, "a thin dark edge line is seen round both fields", 0.15),
        ball_opening_dia=re_(
            21.84,
            "round openings for the light balls; the seam runs through them, so the lower part of each opening is in this piece",
        ),
        wall_t=est(2.2, "usual wall of a moulded case of this size", 0.6),
        screw_well_places=dict(
            xy=[[x, y] for x, y, z in WELLS],
            c="photo+drw",
            src="PH_UNDER+SIDE_L+SIDE_R+LEFT_D",
            tol=0.5,
            what="middle of all sixteen wells; y of the rows from the straight side renders, x from the photo from below (left and right agree within 0.5 mm)",
        ),
        seam_left_yz=dict(
            pts=SEAM_L,
            c="drw",
            src="LEFT_D",
            tol=0.2,
            what="upper edge of the seam along the left wall; the lower edge runs 0.5 mm below it",
        ),
        seam_right_yz=dict(pts=SEAM_R, c="drw", src="SIDE_D", tol=0.2, what="upper edge of the seam along the right wall"),
        seam_rear_xz=dict(
            pts=SEAM_B,
            c="drw",
            src="SIDE_D",
            tol=0.2,
            what="upper edge of the seam along the rear wall: it dips under the light balls",
        ),
    ),
    profile=dict(
        kind="outlines of the case",
        rear_xz=both(END_R),
        rear_xz_plane="rear wall, x and z; it holds for y 0 to 62.9 (the deep part)",
        front_xz=both(END_F),
        front_xz_plane="front wall; it holds for y 72.4 to 249.19",
        side_yz=SIDE_YZ,
        side_yz_plane="side outline, y and z",
        base="heights count from the desk",
        c="photo+drw",
        src="REAR+FRONT+LEFT_D+SIDE_D+SIDE_L+PH_UNDER",
        tol=0.4,
        note="front bottom level and seam from the drawings, the deep rear part from the side renders; laid over the photo of a real underside all edges fit within 0.4 mm (overlay underside.jpg); the hollow curve at both ends from the straight front and rear renders through their solved cameras (left and right agree within 0.12 mm; the front curve runs 0.3 to 0.5 mm lower than the rear one, which is within the error of both pictures, so the solids use the rear curve over the whole depth)",
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1c1c1d",
    finish="matt black, fine grain",
    detail=[
        "Deep at the rear: from y 0 to 62.9 the bottom lies 3.93 mm above the desk, then it slopes up and the front part ends 11.0 mm above the desk.",
        "Both lower ends are cut away in a hollow curve, so the unit seems to float at the sides: the straight end wall ends at z 22, the flat bottom starts 39.5 mm in from each end at the rear and 30.9 mm in at the front.",
        "Sixteen round screw wells of 8.4 mm in four rows, y 7.3, 85.6, 153.8 and 241.8. In every row one well stands in each hollow end, 8.6 mm in, and two in the flat bottom: x 94.75 and 230.75 in the rear row, then 107.4 and 218.1, 118.0 and 207.5, 118.0 and 207.5. The list screw_well_places in dims has them all.",
        "Two tall round bosses under the front carry the front feet (piece foot_boss, moulded on). Each rear foot stands in a low raised ring, 21 mm wide inside and 23 mm outside, 0.5 mm high; a small round moulding mark sits in its middle under the rubber.",
        "Two shallow fields with sharp corners in the front half of the flat bottom hold the black rating label and the white serial label.",
        "The seam to the cover is an open dark groove of 0.5 mm at z 38.5 to 39.0; it dips round the sockets at both ends and under the light balls. Seen from above the upper edge of the bottom case catches the light in it as a thin line, 0.25 mm wide.",
        "No vents or openings in the base (Crossfader review, two photos from below).",
    ],
    refs=[
        ("LEFT_D", "side outline, seam, screw wells, front boss"),
        ("SIDE_D", "right side and rear, seam"),
        ("REAR", "hollow ends from behind"),
        ("FRONT", "hollow ends from the front"),
        ("HERO", "front left corner"),
        ("PH_REAR", "real unit, rear right corner"),
        ("PH_UNDER", "real unit: whole underside, screw wells, feet, labels, slope"),
        ("PH_UNDER4", "another real unit: whole underside with all four feet"),
        ("PH_CORNER", "real unit: rear corner from below, ring of a lost foot, seam"),
        ("PH_FRONT", "real unit: hollow right end from the front", [1500, 660, 2018, 1230]),
    ],
    build=[
        "Extrude the rear outline from y 0 to 62.9, loft it to the front outline at y 72.4, extrude that to the front wall.",
        "Cut the seam 0.5 mm deep along the three seam lines and straight along the front at z 38.5 to 39.0.",
        "Round the lower edges 0.5 mm and the four vertical corners 3 mm.",
        "Cut the sixteen screw wells with a small rounded rim, the two label fields, the wall openings of all sockets and the lower part of the three ball openings.",
        "Add the rings round both rear feet.",
    ],
    unknown=["wall thickness", "depth of the screw wells", "ribs and screw posts inside"],
)
GP = dict(x0=2.06, y0=2.06, x1=323.41, y1=57.46)  # grille plate
CRES_A = [
    [113.51, 102.63],
    [112.27, 99.81],
    [110.98, 97.16],
    [109.45, 94.51],
    [107.86, 92.04],
    [106.16, 89.63],
    [104.33, 87.28],
    [102.3, 85.05],
    [100.28, 82.93],
    [98.04, 80.93],
    [95.75, 79.04],
    [93.39, 77.28],
    [90.92, 75.63],
    [88.34, 74.1],
    [85.69, 72.69],
    [82.99, 71.46],
    [80.16, 70.34],
    [79.99, 69.9],
    [80.3, 69.52],
    [83.34, 70.34],
    [86.16, 71.22],
    [91.51, 73.52],
    [94.1, 74.93],
    [96.57, 76.4],
    [99.04, 78.1],
    [101.33, 79.87],
    [103.51, 81.81],
    [105.57, 83.81],
    [107.63, 85.93],
    [109.45, 88.22],
    [111.16, 90.63],
    [112.74, 93.1],
    [114.21, 95.63],
    [115.63, 98.63],
    [115.57, 99.63],
    [114.21, 102.69],
    [113.86, 102.86],
]
turn = lambda L, cx, cy: [[round(2 * cx - x, 2), round(2 * cy - y, 2)] for x, y in L]
P.part(
    "top_cover",
    "Top cover",
    "plate",
    dict(
        w=W,
        d=D,
        h=est(
            2.0,
            "usual wall of a moulded cover; its edge is not seen anywhere. With the skirt (piece cover_skirt, the same moulding) it is 7.5 mm high",
            0.6,
        ),
    ),
    dims=dict(
        top_edge_r=d(0.53, "second outline line, F9724"),
        mixer_groove_x0=d(120.77, "middle of the groove, 120.33 to 121.21"),
        mixer_groove_x1=d(204.76, "middle of the groove, 204.32 to 205.20"),
        mixer_groove_w=d(0.88, "groove width"),
        mixer_groove_depth=est(0.8, "looks as deep as wide on the three-quarter render", 0.4),
        speaker_groove_y=d(59.34, "middle of the groove, 58.93 to 59.75"),
        speaker_groove_w=d(0.82, "groove width"),
        grille_pocket_w=d(322.41, "dark gap line x 1.53 to 323.94"),
        grille_pocket_d=d(56.34, "dark gap line y 1.53 to 57.87"),
        grille_pocket_depth=est(1.4, "the grille plate lies flush in it", 0.4),
        grille_pocket_corner_r=d(1.5, "only its two rear corners are round; the two front corners are sharp", 0.3),
        crescent_depth=photo(
            1.2, "HERO+PH_DECK", "sunk crescents beside each jog: height of their outer wall on the two pictures", 0.5
        ),
        crescent_rear_right=dict(
            pts=CRES_A,
            c="drw",
            src="TOP",
            tol=0.2,
            what="left deck, seen from above; the right deck repeats it 205.0 mm further right",
        ),
        crescent_front_left=dict(
            pts=turn(CRES_A, 60.254, 124.272),
            c="drw",
            src="TOP",
            tol=0.2,
            what="the same shape turned 180 degrees round the jog axis, y 145.7 to 179.0; checked on drawing, render and real photo",
        ),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#252526",
    finish="matt black, very fine grain; white print",
    detail=[
        "One moulding with its skirt (piece cover_skirt): top face, edge rounding of 0.5 mm, side walls down to the seam.",
        "Two straight grooves part the mixer from the decks and run on down the front skirt to the seam; a third one parts the speaker block from the decks. They are grooves, not separate plates (seen on the front edge).",
        "Two sunk crescents beside each jog, rear right and front left, up to 3.4 mm wide. The floor falls toward the jog: the outer edge fades into the top face, on the jog side stands an upright, bright wall about 1.2 mm high that follows a circle of radius 57.5 round the jog axis (seen on three real photos).",
        "The grille plate lies flush in a pocket at the rear with a dark gap of 0.4 to 0.5 mm round it; both edges of the gap are rounded by about 0.3 mm, so it looks 0.7 to 0.8 mm wide. The rear corners of the pocket have a radius of 1.5 mm, the front corners are sharp.",
        "The groove behind the decks is dark from y 58.93 to 59.92; its front edge is rounded and catches the light as a thin bright line.",
    ],
    refs=[
        ("TOP", "outline, grooves, crescents and every opening"),
        ("LEFT_D", "skirt and seam"),
        ("HERO", "grooves over the front edge, crescent"),
        ("PH_DECK", "real unit: surface, crescent, groove"),
        ("PH_REAR", "real unit: grille gap and seam at the rear"),
        ("PH_PROD", "production unit straight from above: every opening and word"),
        ("PH_GRILLE", "real unit: pocket, groove and top edge close up"),
        ("PH_FRONT", "real unit: grooves over the front edge, crescent beside the jog"),
    ],
    build=[
        "Rounded plate with a 0.5 mm edge; join it to cover_skirt.",
        "Cut the grille pocket, the three grooves and the four crescents.",
        "Cut one opening for every control from assembly.json; the openings of the round pieces have a sloped edge (outer and inner width in dims).",
        "Let the floor of each crescent fall from nothing at its outer edge to 1.2 mm at the wall beside the jog.",
    ],
    unknown=["true thickness"],
)
P.part(
    "cover_skirt",
    "Top cover, side walls (one moulding with the top plate)",
    "other",
    dict(
        w=W,
        d=D,
        h=re_(11.12, "from its lowest point (z 33.38, under the light balls) to the underside of the top plate (z 44.5)"),
    ),
    dims=dict(
        h_regular=drw(5.5, "LEFT_D+SIDE_D", "from the seam at z 39.0 to the underside of the plate; 7.5 with the plate", 0.2),
        h_at_sockets=drw(7.7, "LEFT_D+SIDE_D", "down to z 36.8 at both ends, beside the sockets; 9.7 with the plate", 0.1),
        h_under_balls=re_(11.12, "down to z 33.38 between x 105.2 and 220.3; 13.12 with the plate", 0.2),
        wall_t=est(2.2, "usual wall of a moulded case of this size", 0.6),
        wall_lean_deg=drw(
            1.0, "LEFT_D+SIDE_D", "the walls lean inwards going up: y 249.13 at the seam, 249.01 under the top edge", 0.3
        ),
        corner_r=d(3.0, "corner of the outline"),
        ball_opening_dia=re_(21.84, "the upper part of each round opening is in this piece"),
        mixer_groove_w=d(0.88, "the two grooves of the top run on down the front wall, x 120.77 and 204.76"),
        mixer_groove_depth=est(0.8, "looks as deep as wide on the three-quarter render", 0.4),
    ),
    look=dict(type="chassis"),
    material="ABS (est), one piece with the top plate",
    colour="#252526",
    finish="matt black, very fine grain",
    detail=[
        "Its lower edge is the upper edge of the seam (lines seam_left_yz, seam_right_yz and seam_rear_xz of bottom_case): straight at z 39.0, lower beside the sockets and under the light balls.",
        "It carries the upper part of all wall openings; the bottom case carries the lower part.",
        "Beside the sockets a tab with sloped ends reaches 2.2 mm below the straight seam: left wall y 180.85 to 224.92, down to z 36.83; right wall y 199.07 to 214.91, down to z 36.76. A faint crease runs across each tab at the height of the straight seam (z 39.0); below it the face leans inwards.",
    ],
    refs=[
        ("LEFT_D", "left wall and seam"),
        ("SIDE_D", "right and rear wall, seam"),
        ("REAR", "rear wall with the light balls"),
        ("HERO", "front and left wall, grooves over the front edge"),
        ("PH_SIDE", "real unit: right wall and seam"),
        ("PH_REAR", "real unit: rear right corner"),
        ("PH_ENDL", "real unit: left wall with seam and tab, straight on"),
        ("PH_ENDR", "real unit: right wall with seam and tab"),
        ("PH_LEFT", "real unit: left wall close up", [1000, 1035, 1960, 1500]),
    ],
    build=[
        "Ring of walls with 3 mm corners, joined to the top plate.",
        "Trim its lower edge along the three seam lines.",
        "Cut the wall openings and the two grooves in the front.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside"],
)
P.part(
    "foot_boss",
    "Front foot boss (moulded on the bottom case)",
    "other",
    dict(
        dia=drw(32.0, "LEFT_D+SIDE_D", "width at the case", 0.2),
        h=drw(7.5, "LEFT_D+SIDE_D", "from z 3.5 to the underside at z 11.0", 0.2),
    ),
    dims=dict(
        bottom_dia=le(31.0, "width at z 4.46"),
        ring_dia=le(23.0, "ring round the rubber foot, z 3.5 to 4.0"),
        ring_inner_dia=photo(21.0, "PH_UNDER", "inside of the ring", 0.4),
        ring_h=le(0.5, "ring"),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [0.0, 0.43],
            [10.5, 0.43],
            [10.5, 0.0],
            [11.2, 0.0],
            [11.5, 0.3],
            [11.5, 0.5],
            [15.04, 0.5],
            [15.5, 0.96],
            [16.0, 7.05],
            [16.0, 7.5],
        ],
        base="lower edge of the ring, 3.5 mm above the desk; the foot sits 0.43 mm deep in the ring",
        c="drw",
        src="LEFT_D+SIDE_D",
        tol=0.2,
    ),
    look=dict(type="foot"),
    material="ABS (est), one piece with the bottom case",
    colour="#1c1c1d",
    finish="as the bottom case",
    refs=[
        ("LEFT_D", "boss and foot from the side, y 225"),
        ("SIDE_D", "the same from the right"),
        ("SIDE_L", "side render"),
        ("PH_SIDE", "real unit from the right side: boss under the front"),
        ("PH_UNDER", "real unit: both bosses with their rings from below"),
        ("PH_ENDL", "real unit: boss and foot from the left end"),
    ],
    build=["Revolve the outline and join it to the bottom case.", "The rubber foot sits inside the ring."],
    unknown=["whether it is hollow"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=drw(20.0, "LEFT_D+SIDE_D", "front foot; 19.7 to 20.8 on the photo from below, the same at the rear", 0.4), h=FOOT),
    dims=dict(edge_r=est(0.5, "usual edge of a moulded foot", 0.3)),
    look=dict(type="foot"),
    material="rubber",
    colour="#0e0e0e",
    finish="matt",
    detail=[
        "All four are the same; the front ones sit 0.4 mm deep in the ring of the boss.",
        "They are stuck on: used unit 1 has lost one, another used unit all four.",
        "Worn feet turn grey and rough; new ones are matt black.",
    ],
    refs=[
        ("LEFT_D", "front and rear foot"),
        ("SIDE_D", "the same from the right"),
        ("REAR", "rear feet from behind"),
        ("FRONT", "front feet"),
        ("PH_UNDER", "real unit: three feet and the empty place of the fourth"),
        ("PH_UNDER4", "real unit: all four feet"),
        ("REV_DT", "chunky round rubber feet"),
        ("USED_LM", "a unit that lost them"),
    ],
    build=["Short cylinder with a small edge rounding."],
)
P.part(
    "case_screw",
    "Case screw (deep in its well)",
    "screw",
    dict(
        dia=est(
            5.6,
            "largest usual head for an M3 screw in a well of 8.4 mm (standard-parts.json, ISO 7045); no picture shows the screw",
            0.6,
        ),
        h=est(2.4, "ISO 7045 M3 head", 0.3),
    ),
    dims=dict(well_dia=le(8.4, "sixteen round wells", 0.3)),
    look=dict(type="screw"),
    material="steel",
    colour="#1a1a1b",
    finish="black",
    standard="screw_pan_phillips_iso7045",
    refs=[
        ("PH_UNDER", "all sixteen wells from below: dark holes, no screw head is seen"),
        ("PH_UNDER4", "the same on another unit"),
        ("LEFT_D", "front well of the left end"),
        ("SIDE_L", "four wells of the left end on the side render"),
        ("SIDE_R", "four wells of the right end"),
    ],
    build=["Pan head with a cross recess at the bottom of the well."],
    unknown=["type and depth of the screw"],
)

LX0, LY0, LX1, LY1 = 135.5, 169.0, 189.9, 199.45  # rating label
SX0, SY0, SX1, SY1 = 135.0, 215.1, 190.0, 230.4  # serial label
P.part(
    "rating_label",
    "Rating label on the underside",
    "label",
    dict(
        w=photo(54.4, "PH_UNDER+PH_LABEL", "x 135.5 to 189.9", 0.4),
        d=photo(30.4, "PH_UNDER+PH_LABEL", "y 169.0 to 199.45", 0.4),
        h=est(0.12, "usual thickness of a plastic label", 0.05),
        corner_r=photo(2.0, "PH_LABEL", "rounded corners", 0.5),
    ),
    look=dict(type="label"),
    material="plastic film, printed",
    colour="#101011",
    finish="satin black with white print",
    detail=[
        "Lies in a sunk field with sharp corners, 0.4 to 0.5 mm larger all round.",
        "Its printing is listed line by line in dossier.json under bottom_panel (places on the unit, letter height 1.21 mm).",
        "Maker word, model name and the address lines stay blank.",
    ],
    refs=[
        ("PH_LABEL", "real unit 1: the whole label close up"),
        ("PH_LABEL3", "real unit 3: the same label"),
        ("PH_UNDER", "place on the underside"),
    ],
    build=["Flat label with rounded corners.", "White print from the list bottom_panel as a texture."],
)
P.part(
    "serial_label",
    "Serial number label on the underside",
    "label",
    dict(
        w=photo(55.0, "PH_UNDER+PH_LABEL3", "x 135.0 to 190.0", 0.4),
        d=photo(15.3, "PH_UNDER+PH_LABEL3", "y 215.1 to 230.4", 0.4),
        h=est(0.1, "usual thickness of a paper label", 0.05),
        corner_r=photo(1.3, "PH_LABEL3", "rounded corners", 0.4),
    ),
    look=dict(type="label"),
    material="paper or film, printed",
    colour="#f2f2f0",
    finish="satin white with black print",
    detail=[
        "Lies in a second sunk field with sharp corners.",
        "Bar code and one line of digits; every unit has its own number, so use a made-up one.",
    ],
    refs=[("PH_LABEL3", "real unit 3: label close up"), ("PH_UNDER", "real unit 1"), ("PH_UNDER4", "real unit 4")],
    build=["Flat label with rounded corners.", "Black bars and one line of digits from the list bottom_panel."],
)

# ---- SPEAKER BLOCK -------------------------------------------------------------------------------------------------------
SPK = [
    (
        d(60.254, "pieces of the circle in the drawing; the same axis as the jog", 0.3),
        d(29.72, "pieces of the circle in the drawing", 0.3),
    ),
    (
        d(265.254, "pieces of the circle in the drawing; the same axis as the jog", 0.3),
        d(29.72, "pieces of the circle in the drawing", 0.3),
    ),
]
BADGE = [121.2, 20.1, 204.4, 34.5]  # raised maker word
OPEN = {23: [1, 14]}  # open holes over the left speaker, column: [first row, last row]
for a, r in (
    (14, [5, 11]),
    (15, [3, 12]),
    (16, [3, 13]),
    (17, [2, 13]),
    (18, [2, 14]),
    (19, [1, 14]),
    (20, [1, 15]),
    (21, [1, 14]),
    (22, [1, 15]),
):
    OPEN[a] = OPEN[46 - a] = r
OPEN = {k: OPEN[k] for k in sorted(OPEN)}
assert sum(b - a + 1 for a, b in OPEN.values()) == 236
P.part(
    "grille_plate",
    "Speaker grille plate",
    "grille",
    dict(
        w=d(321.35, "outer edge of the plate, F9730, x 2.06 to 323.41"),
        d=d(55.4, "y 2.06 to 57.46"),
        h=photo(1.4, "PH_GRILLE", "the lower edge of the open holes is seen 1.2 to 1.5 mm under the face", 0.4),
        corner_r=d(1.0, "only the two rear corners; the two front corners are sharp", 0.3),
    ),
    dims=dict(
        opening_w=d(322.41, "pocket in the cover, x 1.53 to 323.94"),
        opening_d=d(56.34, "pocket in the cover, y 1.53 to 57.87"),
        opening_corner_r=d(1.5, "rear corners of the pocket; its front corners are sharp", 0.3),
        gap_w=d(0.5, "dark gap round the plate, 0.41 to 0.53"),
        edge_r=photo(0.3, "PH_GRILLE", "rounded edge of plate and pocket: the gap looks 0.7 to 0.8 mm wide", 0.15),
        hole_dia=d(2.0, "1991 whole holes, 1.9 to 2.1"),
        column_pitch=d(2.488, "129 columns", 0.01),
        row_pitch=d(3.241, "17 rows", 0.01),
        columns=d(129, "counted", 0),
        first_column_x=d(3.486, "first column", 0.05),
        first_row_y=d(3.786, "first row of the even columns", 0.05),
        first_row_y_odd=d(5.31, "first row of the odd columns", 0.05),
        rows_even=d(17, "columns 0, 2, 4 ...", 0),
        rows_odd=d(16, "columns 1, 3, 5 ...", 0),
        hole_count=d(2129, "all positions; about 140 lie under the raised word", 0),
        open_count=photo(
            236, "PH_REAR+PH_TOP", "holes that go through over each speaker, counted on the solved photo; all others are blind", 4
        ),
        blind_depth=photo(
            0.45,
            "PH_GRILLE+PX_REAR",
            "depth of the blind dimples: mean of about 480 of them on two real photos, 0.40 to 0.50",
            0.1,
        ),
        hole_edge_r=photo(0.35, "PH_GRILLE", "rounded upper edge of every hole, so its mouth is 2.7 wide", 0.1),
        hole_mouth_dia=photo(
            2.7, "PH_GRILLE", "outer edge of this rounding; between two holes 0.3 mm of the flat face is left", 0.2
        ),
        hole_floor_dia=photo(1.6, "PH_GRILLE", "flat floor of a dimple; corner r 0.2, wall leaning by about 10 degrees", 0.3),
        speaker_edge_dia=d(
            51.0, "circle of radius 25.5 round each jog axis: the edge of the loudspeaker, seen through the open holes", 0.4
        ),
        open_holes=dict(
            rows=[[k, *v] for k, v in OPEN.items()],
            c="photo",
            src="PH_REAR+PH_TOP",
            tol=0,
            what="open holes of the left speaker: [column k, first row n, last row n]; the right speaker is the mirror image, column 128 - k",
        ),
    ),
    look=dict(type="grille", style="round holes, staggered"),
    material="plastic",
    colour="#262627",
    finish="matt black; the renders show it lighter (#464749)",
    detail=[
        "Hole pattern: round holes of 2.0 mm in staggered columns. Column k (0 to 128) stands at x = 3.486 + 2.4884 k. Even columns have 17 holes at y = 3.786 + 3.2415 n, odd columns 16 holes at y = 5.310 + 3.2409 n.",
        "The pattern runs to all four edges: the first column stands 1.4 mm in from the plate edge, the first row 1.7 mm, the last 1.8 mm.",
        "Open are only 236 holes over each speaker, in the shape of a rounded hexagon: left speaker columns 14 to 32, even about column 23 (x 60.72); right speaker columns 96 to 114, even about column 105 (x 264.77). The list open_holes names the rows of every column. All other holes are blind dimples 0.45 mm deep with a flat floor, a hollow corner of 0.2 mm and a rounded mouth: the real photos show it plainly.",
        "The open holes are black behind: on the closest photo no cloth and no mesh is seen right under the plate.",
        "Plate: both rear corners have a radius of 1.0 mm, both front corners are sharp; all edges are rounded by about 0.3 mm.",
        "The circle of radius 25.5 in the drawing and on the renders is the edge of the loudspeaker behind the holes, not the limit of the open holes.",
        "The raised maker word covers the middle of the pattern; holes under it are cut by its letters.",
    ],
    refs=[
        ("TOP", "every hole, the plate edge and pieces of the speaker circles"),
        ("PH_REAR", "real unit: open holes over the speaker, blind dimples elsewhere"),
        ("HERO", "both speaker areas and the raised word"),
        ("REV_DT", "plastic grille"),
        ("PH_GRILLE", "real unit: grille close up, open holes, dimples, gap and corner"),
        ("PH_PROD", "production unit straight from above: both speaker areas"),
        ("PH_REAR4", "another real unit from behind"),
    ],
    build=[
        "Plate, flush with the top face, rear corners 1.0 mm, front corners sharp.",
        "Array the hole pattern by the formula; cut the holes of the list open_holes through, all others 0.45 mm deep.",
        "Round the mouth of every hole by 0.35 mm.",
        "Leave out the holes under the raised word.",
    ],
    unknown=["exact thickness of the plate", "what lies deeper behind the open holes"],
)
P.part(
    "grille_badge",
    "Raised word on the grille",
    "label",
    dict(
        w=d(83.2, "x 121.2 to 204.4"),
        d=d(14.4, "y 20.1 to 34.5"),
        h=drw(
            0.5,
            "LEFT_D+SIDE_D",
            "stands above the top face; the drawn letters laid on the pictures give 0.55 on the three-quarter render, 0.65 and 0.63 on two photos of the real unit, all counted from the plate",
            0.2,
        ),
    ),
    look=dict(type="label"),
    material="moulded on the grille plate",
    colour="#1a1a1b",
    finish="smooth glossy black, edges rounded by 0.15 mm; the plate round it is matt",
    refs=[
        ("TOP", "place and size"),
        ("PH_REAR", "real unit: raised, black"),
        ("HERO", "render"),
        ("PH_GRILLE", "real unit: first letters close up", [1290, 480, 1570, 690]),
    ],
    build=["Leave as a blank zone: it is the maker's word."],
)
P.part(
    "speaker",
    "Loudspeaker behind the grille",
    "other",
    dict(
        dia=pub(52.5, "SPEC", 'two 2" drivers (52.5 mm)'),
        h=est(25.0, 'usual depth of a flat 2" driver; the case has 42 mm there', 6),
    ),
    dims=dict(edge_dia_seen=d(51.0, "circle seen through the grille holes", 0.4)),
    look=dict(type="speaker"),
    material="paper or plastic cone, rubber surround (est)",
    colour="#0c0c0d",
    finish="dark, hardly visible through the holes",
    refs=[
        ("SPEC", 'two drivers of 2" (52.5 mm)'),
        ("PH_REAR", "the holes over the speaker look black"),
        ("REV_DT", "one speaker above each jog"),
    ],
    build=["Dark cone 1 to 3 mm under the plate: only its darkness is seen."],
    unknown=["what the driver looks like: no inside picture was found"],
)

# ---- LIGHT BALLS ---------------------------------------------------------------------------------------------------------
BR, BIN = 10.95, 3.66  # outer dome: its radius, its centre behind the wall
ball = [
    [round(math.sqrt(max(0, BR**2 - (h + BIN) ** 2)), 2), h] for h in (-3.66, -2.0, 0.0, 1.5, 3.0, 4.2, 5.2, 6.0, 6.6, 7.0, 7.2)
] + [[0.0, 7.29]]
FACETS = [
    [4.30, 6.20, 5.4],
    [7.07, 4.24, 20.4],
    [8.96, 1.75, 5.4],
    [10.06, -1.04, 20.4],
]  # rings of 12 corners: radius, height above the wall, angle of the first corner (0 = right as you look at the rear wall, clockwise)
P.part(
    "light_ball",
    "Party light: clear dome with facets inside",
    "lens",
    dict(
        dia=d(21.9, "arc of the dome seen from above, radius 10.95", 0.2),
        protrude=d(7.29, "stands out of the rear wall; the far outline on the real photo fits this arc within 0.3 mm", 0.2),
    ),
    dims=dict(
        hole_dia=re_(21.84, "round opening in the rear wall"),
        wall_chord_dia=d(
            20.64,
            "width of the dome where it leaves the wall: a ring gap of 0.6 mm is left in the opening; through it one sees the dome go on behind the wall, so it does not look dark",
        ),
        centre_behind_wall=d(3.66, "centre of the arc"),
        table_w=photo(8.6, "PX_REAR", "flat 12-sided facet in the middle, corner to corner", 0.2),
        table_h=photo(6.2, "PX_REAR", "this facet stands that far out of the wall, 1.1 mm under the tip of the dome", 0.2),
        facets_per_ring=photo(12, "PX_REAR", "corners per ring, fitted to 53 corners on all three balls (mean rest 0.12 mm)", 0),
        facet_corners=dict(
            rings=FACETS,
            c="photo",
            src="PX_REAR",
            tol=0.2,
            what="rings of 12 corners, one every 30 degrees: [radius from the axis, height above the wall, angle of the first corner; 0 = to the right as you look at the rear wall, clockwise]. All four rings are measured, the last one from five corners at the rim of the opening",
        ),
        facet_sphere_r=photo(10.24, "PX_REAR", "all corners lie on this sphere; its centre is 3.13 behind the wall", 0.15),
        shell_t=est(0.4, "the corners lie 0.19, 0.35, 0.48 and 0.56 mm under the smooth dome, ring by ring", 0.3),
        pitch=d(32.03, "130.71, 162.74, 194.78"),
    ),
    profile=dict(
        kind="revolve", rz=ball, base="rear wall of the case; negative heights lie inside it", c="drw", src="TOP+SIDE_D", tol=0.2
    ),
    look=dict(type="lamp", style="lens faceted clear"),
    material="clear acrylic or polycarbonate (est)",
    colour="#e8eef2",
    finish="clear and glossy: smooth outside, sharp flat facets under it",
    detail=[
        "The outline is a smooth circle on every picture (drawing, both side renders, real photo); the facets are seen through it and fit a body that is 0.3 to 0.6 mm smaller. So: a thin clear dome, smooth outside, with the facets on its inner side.",
        "Facets: one flat table with 12 sides at the tip, square to the axis; round it 24 triangles to the second ring of corners (12 stand on the edges of the table, 12 point at its corners), 24 more to the third ring, 24 more down behind the wall. Each ring is turned by half a step (15 degrees).",
        "On all three real balls the facets are turned by 5.4 degrees (4.9, 5.6 and 5.7) clockwise as you look at the rear wall, counted from a corner of the table that points straight to the side: all three are pressed in the same way round.",
        "On the real unit the balls sit 0.25 to 0.7 mm lower and up to 0.7 mm more to the side than drawn: play in the openings.",
        "The three domes are the same moulding, held in round openings of 21.84 mm; the seam of the case runs through the openings.",
        "The dome goes on behind the wall to its full radius, so a lit ball fills its opening right to the edge: edge of the light at r 10.87 (lower half, real photo) and at r 11.1 (straight rear pictures, with a thin bright line on the rim of the opening).",
        "Upper and lower half of each opening are in two pieces: at the seam the outline of the lit ball has a small step of 0.3 to 0.5 mm on the real photo (upper half shifted toward -x). That is play between the two shells, not a drawn shape.",
        "Switched off the balls are clear and glossy like cut glass: the facets mirror the room in silvery white and grey, in the middle one looks through dark star-shaped facets into the case, and a dark crescent at the rim is the gap in the opening (two used units).",
        "When lit, each ball shows one white-hot point (its lamp) and the facets break the rest into bright and dark triangles; colour spots fall on the wall and the desk behind the unit.",
    ],
    light=dict(
        colour="any colour (RGB), changes with the music; real photo from the left of the unit seen from behind: red, green, violet; renders: cyan, pink, green",
        where="whole ball, brightest at its lamp",
        rgb=["#ff4a3c", "#28e060", "#7a5cff"],
    ),
    refs=[
        ("PX_REAR", "real unit: three lit balls close up, every facet", [835, 805, 1480, 1350]),
        ("PH_BALLS", "real unit 1: balls off, clear like cut glass"),
        ("PH_REAR4", "real unit 4: balls off"),
        ("REAR", "ball straight from behind, fills its opening"),
        ("REAR_LIT", "balls lit"),
        ("SIDE_L", "ball from the side: round outline"),
        ("TOP", "arc seen from above"),
        ("SIDE_D", "round openings in the rear wall"),
        ("REV_DT", "clear prisms that break the light"),
        ("REV_CF", "three RGB lamps with scattering lenses"),
    ],
    build=[
        "Outer skin: sphere of radius 10.95 with its centre 3.66 mm inside the wall, smooth.",
        "Inner skin: polyhedron through the four rings of corners in facet_corners, flat shaded, flat table at the tip.",
        "Clear glass shader (index 1.49) between both skins, air inside.",
        "Put ball_led behind it.",
    ],
    unknown=["thickness of the shell"],
)
P.part(
    "ball_led",
    "Lamp behind the light ball",
    "led",
    dict(
        w=est(5.0, "RGB lamp of the 5050 kind (standard-parts.json); hidden behind the ball", 1.5),
        d=est(5.0, "as its width", 1.5),
        h=est(1.6, "5050 package", 0.4),
    ),
    look=dict(type="led"),
    material="white SMD package",
    colour="#f2f2ee",
    finish="matt white, clear window",
    light=dict(colour="RGB", count=3),
    standard="led_smd_5050",
    refs=[
        ("PH_REAR", "one bright point in each ball"),
        ("PX_REAR", "the same photo in full: the bright point close up", [835, 805, 1480, 1350]),
        ("REV_CF", "three RGB lamps"),
    ],
    build=["Small emissive square on the axis of the ball, 4.7 mm behind the outer face of the wall, facing straight back."],
    unknown=["type of the lamp"],
)

# ---- 4. DECKS AND MIXER --------------------------------------------------------------------------------------------------
TACT = est(0.4, "tact switch under the key", 0.3)
UNLIT = "Switched off the whole key is milky white (about #d4d2d2 in a lit room, bluish in daylight), the field stays dark grey (#1c1c1d) and letters and marks are pale grey (about #7a797a): seen on four used units. Lit, the four sides glow most and the rounded upper edge shows as a brighter line."
OFFREF = [
    ("PH_PROD", "production unit, lights off, straight from above"),
    ("PH_ENDL", "keys off, from the left end: their height and milky sides"),
]


def key(id, name, opening, body, top, field, refs, light, legend, kind="button", style="framed", **kw):
    ow, od, orr = opening
    P.part(
        id,
        name,
        kind,
        dict(
            w=d(body[0], "outer line of the key", 0.15),
            d=d(body[1], "outer line of the key", 0.15),
            h=drw(2.0, "LEFT_D+SIDE_D", "keys stand 2.0 mm above the top face", 0.15),
            corner_r=d(1.0, "corner of the key", 0.3),
        ),
        dims=dict(
            opening_w=d(ow, "opening in the cover", 0.15),
            opening_d=d(od, "opening in the cover", 0.15),
            opening_corner_r=d(orr, "corner of the opening", 0.2),
            top_w=d(top[0], "flat top", 0.15),
            top_d=d(top[1], "flat top", 0.15),
            top_bevel=d(round((body[0] - top[0]) / 2, 2), "rounded edge between the outer line and the flat top", 0.1),
            field_w=d(field[0], "black field", 0.1),
            field_d=d(field[1], "black field", 0.1),
            field_corner_r=d(0.6, "corner of the black field", 0.2),
        ),
        look=dict(type=kw.pop("type", "button"), style=style, light=light, hole=dict(w=ow, d=od), **kw.pop("look", {})),
        material="milky plastic, printed black on top; hard, not rubber (Crossfader review)",
        colour=f"{light} edge when lit, #d4d2d2 milky white when off; #1c1c1d top",
        finish="satin edge, matt black top",
        detail=[
            f"The coloured edge shows as a rim of about 1.0 mm round the black field and down all four sides.",
            legend,
            UNLIT,
        ],
        light=dict(colour=light, where="edge, sides and lettering; the black field stays dark"),
        motion=dict(kind="press", axis="z", travel_mm=TACT),
        refs=refs,
        build=[
            "Rounded box with a 0.5 mm rounded top edge.",
            "Black field on the flat top with the letters left out, so that they glow.",
            "Opening in the cover 0.3 mm larger all round.",
        ],
        **kw,
    )


PADREF = [
    ("TOP", "plan"),
    ("HERO", "sides and rim"),
    ("PH_DECK", "real unit, lit, close up"),
    ("PH_FRONT", "real unit, lit, 2018 px", [840, 500, 1760, 970]),
    ("PH_MIX", "real unit, lit, from the front right", [140, 1420, 1200, 2018]),
] + OFFREF
key(
    "pad",
    "Performance pad",
    (19.11, 14.12, 1.06),
    (18.53, 13.47),
    (17.47, 12.53),
    (16.41, 11.35),
    PADREF,
    RED,
    "The number stands in the rear left corner of the field, 3.7 mm high.",
    kind="pad",
    type="performance_pad",
    style="framed pad_rgb",
    look=dict(photo_color=RED),
)
key(
    "key_mode",
    "PAD MODE key",
    (19.18, 8.12, 1.06),
    (18.52, 7.47),
    (17.52, 6.53),
    (16.41, 5.35),
    PADREF,
    RED,
    "Mark: four small rounded squares, two by two, together 6.6 x 4.65 mm in the drawing and 6.5 x 4.3 mm on the real unit.",
)
key(
    "key_sync",
    "SYNC key",
    (19.11, 14.12, 1.06),
    (18.53, 13.47),
    (17.47, 12.53),
    (16.41, 11.35),
    PADREF,
    BLUE,
    "Word SYNC in the middle, 4.3 mm high. Azure at the sides (hue 212 to 231 on five real photos), a little more violet in the letters (#5a78f6); the renders show a pale cyan.",
)
key(
    "key_cue",
    "CUE key",
    (19.11, 14.12, 1.06),
    (18.53, 13.47),
    (17.47, 12.53),
    (16.41, 11.35),
    PADREF,
    RED,
    "Word CUE in the middle, 4.3 mm high.",
)
key(
    "key_play",
    "PLAY/PAUSE key",
    (19.11, 14.12, 1.06),
    (18.53, 13.47),
    (17.47, 12.53),
    (16.41, 11.35),
    PADREF,
    GREEN,
    "Mark: triangle 3.9 mm wide and two bars of 0.9 mm (1.0 on the real unit), all 4.5 mm high; gaps 1.5 and 0.8 mm.",
)


def round_key(id, name, bevel, opening, dia, top, refs, colour, finish, light=None, h=None, **kw):
    P.part(
        id,
        name,
        "button",
        dict(
            dia=d(dia, "outer line of the key", 0.15),
            h=h
            or drw(
                2.0,
                "LEFT_D+SIDE_D",
                "keys stand 2.0 mm above the top face; the black disc of the headphone keys lies at 1.87 to 1.96 on three real photos",
                0.2,
            ),
        ),
        dims=dict(
            opening_dia=d(opening, "opening in the cover", 0.15),
            opening_bevel_dia=d(bevel, "outer edge of the sloped rim of the opening", 0.15),
            top_dia=d(top, "flat top", 0.15),
            top_bevel=d(round((dia - top) / 2, 2), "rounded edge", 0.1),
            **kw.pop("dims", {}),
        ),
        look=dict(
            type="button", style=kw.pop("style"), hole_dia=opening, **({"light": light} if light else {}), **kw.pop("look", {})
        ),
        colour=colour,
        finish=finish,
        light=dict(colour=light, where="edge and mark; the black disc stays dark") if light else None,
        motion=dict(kind="press", axis="z", travel_mm=TACT),
        refs=refs,
        build=["Low cylinder with a rounded top edge.", "Round opening with a sloped rim."] + kw.pop("build", []),
        **kw,
    )


round_key(
    "key_load",
    "LOAD key",
    10.5,
    8.55,
    8.03,
    6.97,
    [
        ("TOP", "plan"),
        ("HERO", "key beside the browse knob"),
        ("PH_TOP", "real unit from above"),
        ("PH_MIX", "real unit: both keys close up"),
        ("PH_PROD", "production unit from above"),
    ],
    "#1a1a1b",
    "satin black, pale grey number (#bcc4c6, darker than the white words beside it); not lit",
    h=photo(
        1.8,
        "PH_MIX+PX_REAR+HERO",
        "circle of the top edge laid on the pictures: 1.76 to 1.84, 1.65 to 1.71 and 1.84 to 1.90; no drawing shows this key from the side",
        0.15,
    ),
    style="rubber round_icon",
    material="black plastic",
    look=dict(cap_color="#1a1a1b"),
)
round_key(
    "key_phones",
    "Headphone cue key",
    12.65,
    10.7,
    10.0,
    9.0,
    [
        ("TOP", "plan"),
        ("HERO", "both keys"),
        ("PH_DECK", "real unit, upper edge of the photo"),
        ("PH_TOP", "real unit from above"),
        ("PH_PROD", "production unit, lights off: pale rim and mark"),
    ],
    f"{RED} edge when lit, #d4d2d2 milky white when off; #1c1c1d top",
    "satin edge, matt black disc",
    light=RED,
    style="round_icon framed",
    material="milky plastic, printed black on top",
    dims=dict(top_print_dia=d(8.0, "black disc", 0.1)),
    detail=["Mark: headphones, 5.5 x 5.1 mm, glows with the edge.", UNLIT],
)

KZ = [
    [6.67, 0.0],
    [6.61, 4.02],
    [5.58, 6.56],
    [5.25, 19.47],
    [5.0, 19.72],
    [4.41, 19.98],
    [4.26, 19.98],
    [3.92, 19.53],
    [3.85, 19.48],
    [0.0, 19.48],
]
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=drw(11.16, "LEFT_D+SIDE_D", "body where the flutes start", 0.2),
        skirt_dia=drw(13.34, "LEFT_D+SIDE_D", "foot of the knob", 0.2),
        h=drw(19.98, "LEFT_D+SIDE_D", "top of the cap", 0.1),
        top_dia=d(8.82, "flat top", 0.15),
    ),
    dims=dict(
        opening_dia=d(15.0, "opening in the cover, F4465", 0.15),
        opening_bevel_dia=d(16.1, "outer edge of the sloped rim, F4463", 0.15),
        opening_bevel_depth=est(0.6, "looks like 45 degrees on the renders", 0.3),
        foot_h=le(4.02, "nearly straight foot"),
        shoulder_h=le(6.56, "slope between foot and body"),
        body_dia_top=le(10.5, "body under the top rounding"),
        flute_count=d(10, "drawn round the knob", 0),
        flute_pitch_deg=d(32.73, "eleven equal steps; the pointer stands in the eleventh", 0.3),
        flute_w_bottom=d(0.75, "flute at its lower end", 0.2),
        flute_w_top=d(1.7, "flute at the top", 0.2),
        flute_floor_r=d(4.8, "floor of the flute at the top", 0.15),
        flute_section_r=photo(
            1.07,
            "PX_REAR+PX_SIDE+PH_MIX",
            "the flutes are round in section, like a wave: this radius joins the drawn width and depth at the top",
            0.3,
        ),
        recess_dia_top=d(8.52, "inner edge of the rim, F4544", 0.1),
        recess_dia_floor=photo(
            7.7, "PX_TOP+HERO", "floor of the sunk disc: 7.68 to 7.76 on nine knobs from above; drawn 7.6", 0.15
        ),
        recess_depth=photo(
            0.5,
            "PH_MIX+PX_REAR",
            "the disc lies that far under the rim: rim and disc laid on real knobs, 0.40 to 0.60; 0.87 on the render",
            0.15,
        ),
        pointer_w=photo(
            1.0,
            "PX_TOP+PX_REAR",
            "white rib: 0.94 to 1.04 on ten knobs of the real unit from above, 1.02 to 1.10 on the render; the drawing has only its flat middle, 0.6 to 0.8",
            0.1,
        ),
        pointer_len=d(4.8, "from the middle of the top to its edge", 0.2),
        pointer_rises_above_disc=photo(0.42, "PX_SIDE", "0.40 to 0.47 on three knobs seen from the right side", 0.1),
        pointer_rises_above_cap=drw(0.14, "LEFT_D+PX_SIDE", "top of the rib above the rim: drawn 0.12, real photo 0.2", 0.1),
        pointer_stands_out_of_side=photo(
            0.5,
            "PX_SIDE+PX_REAR",
            "the rib seen as an outline from the right: 0.48 at z 8, 0.54 at 12.5, 0.58 at 17; 0.3 at the foot",
            0.12,
        ),
        pointer_top_edge_r=photo(0.9, "PX_SIDE", "rounding where it turns from the top to the side", 0.3),
        pointer_foot_r=d(6.91, "the line runs down over the foot to here", 0.15),
    ),
    profile=dict(kind="revolve", rz=KZ, base="top face", c="drw", src="LEFT_D+SIDE_D", tol=0.15),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2b2d2c", body_color="#141415", ribs=11),
    material="plastic, soft feel not known",
    colour="#1a1a1b",
    finish="satin black all over; white pointer",
    detail=[
        "Three steps: a straight foot, a slope inwards, then a slightly tapered body.",
        "Ten flutes at 32.73 degree steps, narrow at the bottom and wide at the top; the pointer takes the eleventh place.",
        "The flutes are smooth round grooves; they cut the rounded top edge, so the rim looks scalloped.",
        "The top is dished: a thin rim, then a sunk flat disc of 7.7 mm, 0.5 mm lower, with a sloped wall.",
        "The white pointer is a raised rib 1.0 mm wide: it starts with a round end in the middle of the sunk disc (0.42 mm high there), climbs over the rim, turns down with a rounded edge and stands 0.5 mm out of the body down to the foot.",
        "The renders show the slope as a bright grey band: that is a reflection, on the real photo the knob is black from top to bottom.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=d(300, "MIN mark at -150, MAX mark at +150 degrees", 3),
        start="the drawing shows all ten at MIN, the renders at 12 o'clock",
    ),
    mount="push fit on a 6 mm shaft (est)",
    refs=[
        ("LEFT_D", "side outline"),
        ("SIDE_D", "side outline from the right and the rear"),
        ("TOP", "plan with flutes and pointer"),
        ("HERO", "ten knobs at an angle"),
        ("PH_TOP", "real unit from above"),
        ("PH_REAR", "real unit: black foot and pointer"),
        ("PH_MIX", "real unit: knobs close up, 2018 px", [900, 350, 2018, 1250]),
        ("PH_CAPS", "used unit: MAIN knob close up, lights off", [500, 0, 680, 240]),
        ("PH_ENDL", "used unit: knobs from the side"),
    ],
    build=[
        "Revolve the outline.",
        "Cut ten flutes with leaning cylinders from the slope to the top: a slim one (radius 1.07) for the depth and a wide one (radius 2.3) that softens the edges, so that the side looks like a wave.",
        "Add the white rib 1.0 mm wide over disc, rim and side by its own side outline (see solids).",
    ],
    unknown=["shaft bore", "part number"],
)
BZ = [[9.7, 0.0], [9.65, 4.2], [8.27, 6.5], [7.35, 19.4], [6.6, 19.98], [6.0, 19.98], [5.48, 19.3], [0.0, 19.3]]
P.part(
    "browse_knob",
    "BROWSE knob",
    "encoder",
    dict(
        dia=drw(16.5, "TOP+SIDE_D", "body where the flutes start, F4618", 0.2),
        skirt_dia=drw(19.4, "TOP+SIDE_D", "foot of the knob, F8821", 0.2),
        h=re_(19.98, "top of the knob", 0.1),
        top_dia=d(13.2, "flat top, F4658", 0.15),
        ring_dia=photo(
            27.0,
            "PH_TOP",
            "outer edge of the printed white ring; the drawing and the renders have an older, thinner ring of 23.97",
            0.3,
        ),
    ),
    dims=dict(
        opening_dia=d(20.94, "opening in the cover, F4617", 0.15),
        opening_bevel_dia=d(22.1, "outer edge of the sloped rim, F4615", 0.15),
        foot_h=re_(4.2, "nearly straight foot"),
        shoulder_h=re_(6.5, "slope between foot and body"),
        body_dia_top=re_(14.7, "body under the top rounding"),
        flute_count=d(18, "drawn round the knob", 0),
        flute_pitch_deg=d(20.0, "eighteen equal steps", 0.3),
        flute_w_bottom=d(0.83, "flute at its lower end", 0.2),
        flute_w_top=d(1.57, "flute at the top", 0.2),
        flute_depth_top=d(0.35, "flute at the top", 0.15),
        flute_section_r=photo(1.055, "PX_REAR+PH_MIX", "round in section, as on the small knobs", 0.3),
        ring_inner_dia=photo(24.2, "PH_TOP", "inner edge of the printed white ring", 0.3),
        recess_dia_top=d(12.0, "inner edge of the rim, F9045", 0.15),
        recess_dia_floor=d(10.9, "floor of the sunk disc, F4661", 0.15),
        recess_depth=photo(0.7, "HERO", "the disc lies that far under the rim: height sweep", 0.2),
    ),
    profile=dict(kind="revolve", rz=BZ, base="top face", c="drw", src="SIDE_D+TOP", tol=0.2),
    look=dict(type="encoder", style="large fluted", cap_color="#28282a", body_color="#141415", ribs=18),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, no pointer",
    detail=[
        "The same shape as the small knobs, 1.45 times as wide, with the same dished top but a broader rim (0.6 mm).",
        "On the real unit a white ring 1.4 mm wide (24.2 to 27.0 mm) lies round its opening, with a dark ring of 1 mm between them. Drawing and renders show an older artwork: a thin ring of 22.1 to 24.0 mm that touches the opening.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)),
    refs=[
        ("TOP", "plan with flutes"),
        ("SIDE_D", "side outline in the rear view"),
        ("HERO", "knob and white ring"),
        ("PH_REAR", "real unit: foot and white ring"),
        ("PH_TOP", "real unit from above"),
        ("PH_PROD", "production unit from above: knob and white ring"),
    ],
    build=[
        "Revolve the outline.",
        "Cut 18 flutes with leaning cylinders, a slim one (radius 1.055) and a wide shallow one (radius 2.4) that softens the edges.",
        "Sunk disc in the top.",
    ],
    unknown=["clicks per turn"],
)

JZ = [
    [54.1, 0.0],
    [53.85, 0.11],
    [53.07, 0.6],
    [52.53, 1.0],
    [51.95, 1.5],
    [51.46, 2.0],
    [51.04, 2.5],
    [50.67, 3.0],
    [50.34, 3.5],
    [50.07, 4.0],
    [49.83, 4.5],
    [49.62, 5.0],
    [49.45, 5.5],
    [49.32, 6.0],
    [49.18, 6.6],
    [48.94, 8.0],
    [48.76, 9.0],
    [48.48, 10.42],
    [47.76, 11.14],
    [47.41, 11.28],
    [46.6, 11.3],
    [46.6, 10.5],
    [0.0, 10.5],
]  # the hollow side between the grips; last two: recess for ring and plate
CREST = [
    [53.03, 0.78],
    [52.67, 1.9],
    [52.29, 3.0],
    [51.86, 4.1],
    [51.37, 5.16],
    [50.8, 6.18],
    [50.16, 7.16],
    [49.48, 8.12],
    [48.78, 9.06],
]  # radius and height along the middle of a grip
EGG = [
    [0.45, 0.0],
    [0.6, 1.36],
    [0.8, 1.94],
    [1.0, 2.34],
    [1.5, 2.94],
    [2.0, 3.27],
    [2.5, 3.45],
    [3.0, 3.54],
    [3.5, 3.58],
    [4.0, 3.59],
    [4.5, 3.54],
    [5.0, 3.46],
    [5.5, 3.33],
    [6.0, 3.16],
    [6.5, 2.97],
    [7.0, 2.74],
    [7.5, 2.46],
    [8.0, 2.12],
    [8.5, 1.73],
    [9.0, 1.18],
    [9.2, 0.78],
    [9.37, 0.0],
]  # foot of a grip on the side: height, half width
EGG_IN = [
    [0.9, 0.0],
    [1.0, 1.13],
    [1.5, 2.17],
    [2.0, 2.66],
    [2.5, 2.9],
    [3.0, 3.01],
    [3.5, 3.07],
    [4.0, 3.06],
    [4.5, 3.03],
    [5.0, 2.93],
    [5.5, 2.81],
    [6.0, 2.65],
    [7.0, 2.2],
    [7.5, 1.98],
    [8.5, 1.23],
    [9.0, 0.24],
    [9.03, 0.0],
]  # where the edge rounding ends and the face of the grip begins
JOG3 = "PH_REAR+PH_SIDE+PH_DECK"
P.part(
    "jog_rim",
    "Jog wheel, rim with 23 raised grips",
    "jog",
    dict(
        dia=d(108.2, "foot of the rim, F3433"),
        top_dia=d(96.95, "edge of the flat top, F3460"),
        h=drw(11.3, "LEFT_D+SIDE_D", "top of the wheel", 0.15),
        recess_dia=d(112.1, "outer edge of the round well, F3430"),
    ),
    dims=dict(
        opening_dia=d(110.0, "well in the cover, F3431"),
        opening_bevel_dia=d(112.1, "outer edge of the sloped rim, F3430"),
        well_depth=est(3.0, "dark gap round the wheel: the floor is not seen", 1.5),
        inner_dia=d(93.2, "dark gap line inside the rim, F3465"),
        grip_count=d(23, "counted", 0),
        grip_pitch_deg=d(15.652, "360 / 23", 0.05),
        first_grip_deg=d(180.0, "from the right (+x) toward the player: one grip points exactly left", 0.5),
        grip_w=drw(7.18, "TOP+LEFT_D", "widest place, z 4.0 on radius 50.1; 7.20 from above and 7.18 from the side", 0.1),
        grip_z0=le(0.45, "lower end of a grip, the broad round one", 0.1),
        grip_z1=le(9.37, "upper end, the narrow one", 0.1),
        grip_rise=drw(
            1.8,
            "LEFT_D+TOP",
            "middle of a grip above the side between two grips, at z 4 to 5: the outline of the wheel seen from the side follows the grips, their edges seen from above lie on the smaller radius",
            0.2,
        ),
        grip_edge_w=drw(0.55, "TOP+LEFT_D", "rounding between grip and side, 0.3 at both ends to 0.8 in the middle", 0.15),
        grip_outline=dict(
            outer=EGG,
            inner=EGG_IN,
            c="drw",
            src="LEFT_D+TOP",
            tol=0.15,
            what="outline of one grip on the side of the rim: [height above the top face, half width]. outer = foot of its rounded edge, inner = where its face begins",
        ),
        grip_crest=dict(pts=CREST, c="drw", src="LEFT_D+SIDE_D", tol=0.15, what="[radius, height] along the middle of a grip"),
    ),
    profile=dict(
        kind="revolve",
        rz=JZ,
        base="top face",
        c="drw",
        src="LEFT_D+SIDE_D+TOP",
        tol=0.15,
        note="the side between the grips: a hollow curve with a soft crease at z 6.6",
    ),
    look=dict(
        type="jog_wheel",
        style="jog_scalloped_print",
        scallops=23,
        scallop_len_mm=9.0,
        scallop_w_mm=7.2,
        scallop_r_mm=51.0,
        scallop_first_deg=180,
        rim_color="#2a2b2e",
        top_color="#0b0b0c",
        top_finish="gloss",
        top_ring=dict(inner_dia=88.0, outer_dia=93.1, color="#9a9ca3"),
    ),
    material="plastic",
    colour="#1d1d1f",
    finish="satin black",
    detail=[
        "The side is a hollow curve: from 108.2 mm at the foot steeply in to 98.4 mm at z 6.6 (a soft crease), then nearly upright to 97 mm at the top.",
        "On it stand 23 raised grips in the shape of an egg, the broad round end down and the narrow end up: 7.2 mm wide, 9 mm high. Their faces are smooth and bulge out by 1.8 mm; their edges are rounded and catch the light. They look like scoops on the manual drawing, but they stand out: proved on three real photos and by both drawings together.",
        "It stands in a round well of the cover with a sloped rim.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.3, "touch top", 0.3)),
    refs=[
        ("LEFT_D", "side view with the grips"),
        ("TOP", "plan with 23 grips"),
        ("HERO", "rim at an angle"),
        ("PH_REAR", "real unit: rim close up"),
        ("PH_SIDE", "real unit from the right"),
        ("PH_DECK", "real unit: grips and silver ring close up"),
        ("PH_MIX", "real unit: grips close up, 2018 px", [1060, 1480, 1560, 2018]),
        ("PH_ENDL", "used unit: eight grips from the side"),
    ],
    build=[
        "Revolve the outline of the side; its last two points are the recess (0.8 mm deep, estimate) that holds ring and plate.",
        "Add 23 grips: one leaning barrel each (see solids), or a face from grip_outline.inner up to grip_crest with a rounded edge out to grip_outline.outer.",
        "Set the silver ring and the black plate into the top.",
    ],
    unknown=["depth of the well", "what the wheel looks like below the top face"],
)
P.part(
    "jog_ring",
    "Jog wheel, silver ring",
    "jog",
    dict(dia=d(93.1, "outer edge, F3465"), h=est(0.8, "looks like a thin ring let into the rim", 0.4)),
    dims=dict(inner_dia=d(88.0, "inner edge, F10735"), ring_w=d(2.55, "between both edges")),
    profile=dict(
        kind="revolve",
        rz=[[44.0, 0.0], [46.55, 0.0], [46.55, 0.7], [46.45, 0.8], [44.1, 0.8], [44.0, 0.7], [44.0, 0.0]],
        base="lower face of the ring; closed outline of a ring that is open in the middle",
        c="drw",
        src="TOP",
        tol=0.4,
        note="both radii from the drawing, its height is an estimate",
    ),
    look=dict(type="jog_ring"),
    material="silver plastic or foil (est)",
    colour="#b9bbbf",
    finish="satin silver, reflects the lights round it",
    refs=[
        ("TOP", "two circles"),
        ("PH_REAR", "real unit: silver ring"),
        ("PH_DECK", "real unit: silver ring"),
        ("HERO", "render"),
    ],
    build=["Flat ring 2.55 mm wide with small edges, 0.1 mm above the plate."],
    unknown=["whether it is one piece with the plate"],
)
J0 = 270
P.part(
    "jog_plate",
    "Jog wheel, black top plate",
    "jog",
    dict(dia=d(88.0, "edge of the black plate, F10735"), h=est(0.8, "thin plate let into the rim", 0.4)),
    dims=dict(
        emblem_zone_dia=photo(23.0, "HERO+PH_REAR", "round maker emblem in the middle: leave blank", 0.6),
        inner_line_r0=d(13.4, "inner line ring"),
        inner_line_r1=d(13.8, "inner line ring"),
        tick_r0=d(15.49, "band of ticks", 0.1),
        tick_r1=d(18.0, "band of ticks", 0.1),
        ticks_wide=d(55, "1.06 mm wide, at k x 6.27 degrees, k from -27 to 27", 0),
        ticks_thin=d(56, "0.3 mm wide, half way between the wide ones", 0),
        tick_wide_w=d(1.06, "wide tick", 0.1),
        tick_thin_w=d(0.3, "thin tick", 0.1),
        outer_line_r0=d(19.7, "outer line ring", 0.1),
        outer_line_r1=d(20.05, "outer line ring", 0.1),
        needle_bar_w=d(1.05, "two bars from the outer ring to the edge", 0.1),
        needle_gap=d(1.1, "between the bars", 0.1),
        needle_y0=d(139.7, "bars start at the outer ring"),
        needle_y1=d(168.25, "bars end at the edge of the plate"),
        needle_centre_line_w=d(0.38, "thin line from the inner ring to y 142.3", 0.1),
    ),
    look=dict(
        type="jog_plate",
        centre_print=dict(
            logo_dia=23.0,
            inner_line_dia=27.2,
            tick_r0=15.49,
            tick_r1=18.0,
            ticks=111,
            outer_line_dia=39.75,
            line_mm=0.35,
            needle=dict(from_r=19.7, to_r=44.0, bar_mm=1.05, gap_mm=1.1),
        ),
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="gloss black on the renders, half gloss on the real photos; print silver grey #b4b6bc",
    printed=[
        "Emblem zone 23 mm wide: maker emblem, leave blank.",
        "Fine ring at r 13.4 to 13.8, open at the needle.",
        "Band of 111 radial ticks at r 15.49 to 18.0: 55 wide ones (1.06 mm) every 6.27 degrees counted from the rear, 56 thin ones (0.3 mm) between them; open toward the needle.",
        "Fine ring at r 19.7 to 20.05, joined to the needle.",
        "Needle: two bars 1.05 mm wide, 1.1 mm apart, from the outer ring to the edge; a thin line between them near the ring. In the drawing it points to the player, on the renders and photos to the rear.",
    ],
    refs=[
        ("TOP", "centre print and plate edge"),
        ("HERO", "plate at an angle"),
        ("PH_REAR", "real unit: centre print"),
        ("PH_DECK", "real unit: needle"),
        ("FLAT", "straight from above"),
    ],
    build=["Flat disc.", "Print as listed, one texture for both jogs."],
    unknown=["thickness"],
)
P.part(
    "led_window",
    "PAD MODE lamp window",
    "led",
    dict(
        w=d(5.11, "glass", 0.1),
        d=d(2.06, "glass", 0.1),
        h=est(1.65, "thickness of the light pipe: hidden, only its top face can be seen", 0.8),
    ),
    dims=dict(
        opening_w=d(5.47, "opening in the cover", 0.1),
        opening_d=d(2.47, "opening in the cover", 0.1),
        opening_corner_r=d(0.2, "nearly sharp corners", 0.15),
        sunk=photo(0.35, "PH_LEFT+PH_DECK", "the glass lies that far under the top face", 0.2),
    ),
    look=dict(type="led", style="lens"),
    material="smoked red plastic",
    colour="#3a0606 off, #e3120b lit",
    finish="slightly see-through; off: dark red (#3a0606 to #550b0b), pinkish grey where a bright room mirrors in it; lit: whitish pink in the middle with a red edge",
    light=dict(colour="#e3120b", where="whole window; one of the four is lit"),
    refs=[
        ("TOP", "eight windows"),
        ("HERO", "one lit, three off"),
        ("PH_DECK", "real unit: windows that are off look dark red brown"),
        ("PH_TOP", "real unit from above, one lit"),
        ("PH_LEFT", "real unit: four windows close up", [1725, 495, 1960, 620]),
        ("PH_PROD", "production unit, all off: dark red"),
    ],
    build=["Small bar 0.35 mm below the top face in a sharp-edged opening; its right end wall catches a thin line of light."],
)

PO = [
    [207.44, 48.37],
    [207.41, 50.23],
    [207.49, 50.5],
    [207.72, 50.66],
    [208.94, 50.95],
    [209.97, 51.34],
    [210.75, 51.8],
    [211.41, 52.37],
    [212.03, 53.21],
    [212.46, 54.15],
    [212.81, 55.39],
    [213.12, 57.13],
    [213.32, 57.6],
    [213.8, 58.1],
    [214.43, 58.28],
    [216.6, 58.28],
    [217.24, 58.1],
    [217.71, 57.6],
    [217.96, 57.13],
    [218.24, 55.53],
    [218.56, 54.34],
    [218.94, 53.42],
    [219.42, 52.66],
    [220.06, 52.0],
    [220.81, 51.5],
    [221.84, 51.05],
    [222.87, 50.76],
    [223.48, 50.61],
    [223.62, 50.45],
    [223.68, 50.23],
    [223.64, 48.37],
]
CN = lambda L, c, z: [[round(a - c, 2), round(b - z, 2)] for a, b in L]
lift_p = lambda L, k: [
    [round(a * k, 2), round(1.7 + (h - 1.83) * 10.8 / 9.9, 2)] for a, h in L
]  # drawn cap (1.83 to 11.73) to the size of the real one (1.7 to 12.5, k times as wide)
REAL3 = "PH_SIDE+PH_DECK+PH_TOP"
lift = lambda L: [
    [a, round(1.2 + (h - 1.1) * 15.8 / 15.01, 2)] for a, h in L
]  # drawn cap (1.1 to 16.11) to the height of the real one (1.2 to 17.0)
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(
                16.4, REAL3, "corners of the right cap on three photos of the real unit, fit 16.26 with 0.2; drawn 15.29", 0.35
            ),
            d=photo(17.3, REAL3, "the same corners, fit 16.99, and the right end face laid flat, 17.5; drawn 16.24", 0.35),
            h=photo(
                12.5,
                REAL3,
                "top of the ridge, 12.45 on the end face laid flat and 12.52 in the corner fit, 12.0 on the left end of a used unit; drawn 11.73, the renders show 10.8 to 11.3",
                0.4,
            ),
            color="#1f1f20",
            finish="satin",
            shape="fin",
            line=True,
            line_color=WHITE,
        )
    ),
    dims=dict(
        base_above_panel=photo(1.7, REAL3, "lower edge of the cap, 1.6 and 1.8; drawn 1.83", 0.25),
        lip_h=photo(3.9, REAL3, "outer edge of both wings, 3.8 to 4.0; drawn 3.8", 0.25),
        ridge_d=photo(
            2.5,
            "PH_SIDE",
            "flat top of the ridge, 2.7 on the end face laid flat; drawn 2.24, which gives 2.4 at the real size",
            0.3,
        ),
        ridge_w=photo(15.3, "PH_TOP+PH_DECK", "length of the ridge, 15.2 to 15.5; drawn 14.29", 0.3),
        line_w=photo(
            14.4,
            "PH_TOP+PH_DECK",
            "white line, 15.0 and 14.0 on two photos; it ends about 0.5 mm before both ends of the ridge",
            0.5,
        ),
        line_d=photo(0.95, "PH_DECK+PH_TOP", "white line across the ridge, 0.9 to 1.0; drawn 0.88", 0.1),
        line_groove_depth=photo(
            0.3,
            "PH_DECK",
            "the white lies a little below its two black rims: they throw a thin shadow line on it; 0.6 to 0.9 mm on the render",
            0.3,
        ),
        stem_d=le(4.0, "stem in the slot, seen from the side", 0.3),
        drawn_w=d(15.29, "x 92.57 to 107.86", 0.15),
        drawn_d=d(16.24, "y 207.43 to 223.67", 0.15),
        drawn_h=le(11.73, "top of the ridge, from 1.83", 0.2),
    ),
    profile=dict(
        kind="side outline, pulled along x",
        narrow=lift_p(CN(PO, 215.55, 46.54), 17.3 / 16.24),
        wide=lift_p(
            [[-7.64, 1.83], [-7.64, 3.8], [-7.14, 11.3], [-6.71, 11.73], [6.71, 11.73], [7.14, 11.3], [7.64, 3.8], [7.64, 1.83]],
            16.4 / 15.29,
        ),
        base="top face; narrow = y from the middle of the cap and height, wide = x from the middle and height",
        c="drw+photo",
        src="LEFT_D+TOP+PH_SIDE+PH_DECK+PH_TOP",
        tol=0.35,
        note="shape from the drawings, stretched to the size of the real cap; the real wings lie up to 0.2 mm lower near the lip",
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#1f1f20",
    finish="satin black, white line on the ridge",
    detail=[
        "A thin ridge in the middle with two hollow wings that sweep down to 1.4 mm thin lips.",
        "Along the ridge runs a groove 0.9 mm wide with a white floor between two thin black rims; the white ends 0.5 mm before the end faces, so a small dark notch shows at both ends.",
        "The end edges of the ridge are rounded by about 0.6 mm and catch the light.",
        "The real cap is a larger piece than the drawn one: 16.4 x 17.3 x 12.5 on three real photos, 15.3 x 16.2 x 11.7 in the drawings. Laid over the photos at that size it sits on the real edges.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=d(43.7, "first to last line of the scale", 0.3)),
    refs=[
        ("LEFT_D", "side outline"),
        ("TOP", "plan"),
        ("HERO", "cap at an angle"),
        ("PH_DECK", "real unit, close up"),
        ("PH_SIDE", "real unit from the side"),
        ("PH_TOP", "real unit from above: ridge and white line"),
        ("PH_FRONT", "real unit: cap close up, 2018 px", [0, 1080, 760, 1620]),
        ("PH_ENDL", "used unit: outline from the left end, 12.0 high"),
        ("PH_PROD", "production unit from above"),
    ],
    build=[
        "Pull the side outline along x, taper the ends to the front outline.",
        "Round the end edges of the ridge 0.6 mm, all others 0.4 mm.",
        "Groove with a white floor along the ridge.",
    ],
    unknown=["underside"],
)
CAP4 = "PH_SIDE+PH_DECK+PH_FRONT+PH_ENDL"
FN = [
    [190.89, 47.64],
    [192.17, 61.11],
    [192.3, 61.5],
    [192.5, 61.83],
    [192.77, 62.12],
    [193.08, 62.36],
    [193.33, 62.49],
    [193.58, 62.58],
    [193.85, 62.63],
    [194.12, 62.65],
    [196.5, 62.65],
    [196.88, 62.6],
    [197.24, 62.49],
    [197.56, 62.33],
    [197.84, 62.13],
    [198.09, 61.86],
    [198.28, 61.56],
    [198.42, 61.22],
    [198.49, 60.85],
    [199.81, 47.64],
]  # the drawn notch in the middle of the top is only the open end of the slots: between them the top is flat on every photo
FW = [[225.65, 47.64], [225.91, 62.32], [226.28, 62.65], [245.02, 62.65], [245.38, 62.32], [245.65, 47.64]]
P.part(
    "fader_cap",
    "Channel and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=d(20.0, "x 123.74 to 143.80 and 181.73 to 201.73", 0.15),
            d=d(9.0, "y 190.73 to 199.73", 0.15),
            h=photo(
                17.0,
                CAP4,
                "top of the caps on four photos of real units: channel caps 17.25, 17.65, 16.9 and 16.7, crossfader cap 16.9 and 17.0; the side drawing has 16.11, the renders about 15.4",
                0.4,
            ),
            color="#1a1a1b",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    dims=dict(
        base_above_panel=photo(
            1.2,
            CAP4,
            "lower edge of the caps, 1.3, 1.7, 1.6, 0.9 and 0.7; drawn at 1.1. The cap itself is 15.2 to 16.0 high on all of them",
            0.4,
        ),
        drawn_h=le(16.11, "the same height in the side drawing", 0.2),
        top_d=le(6.1, "wedge: depth just under the rounding"),
        top_r=le(1.6, "rounding of both long top edges", 0.3),
        end_slot_len=d(5.2, "open slot in the top at each end; its inner end is a half circle", 0.2),
        end_slot_w=d(1.93, "slot width at the top; 1.9 to 2.1 on the used unit", 0.15),
        end_slot_floor_w=photo(
            1.5, "PH_CAPS", "white floor of the slot on a used unit seen from above, 1.45 to 1.55; drawn 1.07", 0.15
        ),
        end_slot_depth=photo(
            1.3,
            "PH_FRONT+PH_CAPS",
            "white floor below the top: from the front left, 42 degrees above the panel, none of it can be seen, so it lies at least 1.1 deep; from above its inner wall shows 0.5 wide. Drawn 0.33, about 0.9 on the render",
            0.3,
        ),
        end_line_w=photo(
            0.7,
            "PH_CAPS+PH_FRONT",
            "white line that runs from the slot down the end face: 0.75 on the used unit and 0.66 on the maker's photo; drawn 1.0",
            0.1,
        ),
        end_line_depth=photo(
            0.15,
            "PH_FRONT",
            "the line lies almost flush with the end face: it stays in the middle of the face when seen from 55 degrees aside",
            0.1,
        ),
        end_line_z0=photo(1.6, "PH_FRONT", "the line ends 0.4 mm above the lower edge of the cap", 0.4),
    ),
    profile=dict(
        kind="two outlines",
        narrow=lift(CN(FN, 195.35, 46.54)),
        wide=lift(CN(FW, 235.65, 46.54)),
        base="top face; narrow = across the short side, wide = along the long side",
        c="drw+photo",
        src="LEFT_D+PH_SIDE+PH_DECK+PH_FRONT+PH_ENDL",
        tol=0.4,
        note="shape from the side drawing, its heights stretched from 1.1 to 16.11 to the 1.2 to 17.0 of the real units",
    ),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, white marks at both ends",
    detail=[
        "Wedge: 9.0 mm deep at the bottom, about 6 mm at the top, with rounded long edges.",
        "At each end an open slot of 5.2 mm with a round inner end is cut 1.3 mm deep into the top. Its walls slope and are black, its floor is white and 1.5 mm wide; seen from low down the slot looks black, from above white.",
        "At the end of the cap the white narrows to a line of 0.7 mm that runs down the whole end face, almost flush. The middle of the top is flat and black.",
        "All three caps are the same piece; the one on the crossfader is turned by 90 degrees.",
    ],
    motion=dict(kind="slide", travel_mm=d(44.2, "first to last line of the channel scale", 0.3)),
    refs=[
        ("LEFT_D", "both outlines"),
        ("SIDE_D", "both outlines from the right"),
        ("TOP", "plan of all three"),
        ("HERO", "three caps at an angle"),
        ("PH_DECK", "real unit: white line on the end face, height"),
        ("PH_SIDE", "real unit: channel cap from the side, height"),
        ("PH_TOP", "real unit from above"),
        ("PH_FRONT", "real unit: crossfader cap close up, 2018 px", [740, 880, 1030, 1200]),
        ("PH_CAPS", "used unit: all three caps close up"),
        ("PH_ENDL", "used unit: all three caps from the side"),
    ],
    build=[
        "Loft from the base (20.0 x 9.0) to the top (19.4 x 6.1).",
        "Round the long top edges 1.6 mm, smoothly.",
        "Cut the two end slots, paint their floor white and run a 0.7 mm white line down both end faces.",
    ],
    unknown=["underside and stem"],
)

# ---- REAR AND SIDE PARTS -------------------------------------------------------------------------------------------------
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=le(9.25, "opening for the plug, inside the metal shell", 0.15),
        hgt=le(8.65, "opening for the plug; both upper corners cut", 0.15),
        recess=est(0.3, "nearly flush with the wall on the render", 0.3),
    ),
    dims=dict(
        shell_w=le(12.06, "metal shell, outside", 0.15),
        shell_h=le(10.81, "metal shell, outside", 0.15),
        wall_opening_w=le(12.56, "opening in the wall", 0.15),
        wall_opening_h=le(11.21, "opening in the wall", 0.15),
        corner_cut=le(1.0, "upper corners of the opening for the plug", 0.2),
        tongue_w=le(5.9, "tongue", 0.15),
        tongue_h=le(3.71, "tongue", 0.15),
    ),
    look=dict(type="socket", style="usb_b"),
    material="metal shell, white plastic tongue with two contacts above and two below",
    colour="#c9cacc",
    finish="bright metal, its front edge folded inwards to a second, thin bright frame; white tongue with two dark contact holes above it",
    standard="usb_b_receptacle",
    refs=[
        ("LEFT_D", "shell, mouth and tongue"),
        ("HERO", "socket in the left wall"),
        ("SIDE_L", "straight from the left"),
        ("PH_TOP", "real unit with a plug in it"),
        ("PH_ENDL", "real unit: socket straight on"),
        ("PH_LEFT", "real unit: socket with a plug in it", [1000, 1035, 1560, 1350]),
        ("PH_IN", "real unit: left wall"),
    ],
    build=["Use the shared USB-B socket.", "Its shell (shell_w x shell_h) fills the wall opening with a gap of 0.2 mm."],
    detail=[
        "The size is the opening for the plug; the metal shell round it is 12.06 x 10.81 mm and ends 1.9 mm under the top face.",
        "The studio keeps 2.2 mm under the top face free on a side wall: cut the shell's hole from wall_opening_w and wall_opening_h, do not move the socket down.",
    ],
)
P.part(
    "jack_3_5",
    "3.5 mm jack",
    "socket",
    dict(dia=le(5.0, "round nose", 0.15), recess=est(0.2, "nose nearly flush with the wall on the render", 0.2)),
    dims=dict(wall_opening_dia=le(5.4, "opening in the wall", 0.15), hole_dia=le(3.6, "hole of the jack", 0.1)),
    look=dict(type="socket", style="jack_3_5"),
    material="black plastic nose, dark inside",
    colour="#161617",
    finish="slightly glossy black with a rounded edge; the renders show a bright metal ring, four real units have a black one",
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[
        ("LEFT_D", "three circles each"),
        ("SIDE_L", "straight from the left"),
        ("HERO", "two jacks in the left wall"),
        ("PH_LEFT", "real unit: both jacks close up, black", [1000, 1035, 1560, 1350]),
        ("PH_ENDL", "real unit: both jacks straight on"),
        ("PH_IN", "real unit: left wall"),
    ],
    build=["Round hole in the wall, black ring in it, dark hole in that."],
)
P.part(
    "switch_speakers",
    "Speaker on/off slide switch",
    "switch",
    dict(dia=le(5.5, "round knob", 0.15), protrude=d(3.0, "stands out of the left wall; 3.24 on the real unit", 0.3)),
    dims=dict(
        slot_w=le(8.0, "slot in the wall, round ends", 0.15),
        slot_h=le(5.9, "slot in the wall", 0.15),
        end_dia=le(4.5, "bright end face", 0.15),
        travel=le(2.5, "slot width less knob width", 0.3),
    ),
    look=dict(type="switch", style="slide", shape="slide", position=0),
    material="metal knob",
    colour="#c9cacc",
    finish="bright metal; the end is spun: fine rings round its middle that shine in a star; dark neck behind it",
    standard="slide_switch_small",
    motion=dict(
        kind="slide",
        axis="y",
        travel_mm=le(2.5, "slot width less knob width", 0.3),
        note="ON toward the rear, OFF toward the player, as the word on the top says; on a real photo it stands at ON with its middle at y 216.7 (0.5)",
    ),
    refs=[
        ("LEFT_D", "slot and knob"),
        ("HERO", "bright knob in the left wall"),
        ("SIDE_L", "straight from the left"),
        ("PH_LEFT", "real unit: knob at ON", [1000, 1035, 1560, 1350]),
        ("PH_ENDL", "real unit: spun end straight on"),
    ],
    build=["Slot with round ends.", "Short metal cylinder with a small edge."],
)
P.part(
    "switch_power",
    "Power slide switch",
    "switch",
    dict(dia=ri(6.4, "round knob", 0.15), protrude=d(2.9, "stands out of the right wall", 0.2)),
    dims=dict(
        slot_w=ri(9.1, "slot in the wall, round ends", 0.15),
        slot_h=ri(6.79, "slot in the wall", 0.15),
        end_dia=ri(
            5.4, "flat end inside a small bevel; on the real photo the bright spun face reaches to 6.5 mm, bevel and all", 0.15
        ),
        travel=ri(2.7, "slot width less knob width", 0.3),
    ),
    look=dict(type="switch", style="slide", shape="slide", position=1),
    material="metal knob",
    colour="#c9cacc",
    finish="bright metal; the end is spun: fine rings round its middle that shine in a star; dark neck behind it",
    standard="slide_switch_small",
    motion=dict(
        kind="slide",
        axis="y",
        travel_mm=ri(2.7, "slot width less knob width", 0.3),
        note="ON toward the rear, OFF toward the player, as the word on the top says",
    ),
    refs=[
        ("SIDE_D", "slot and knob"),
        ("PH_SIDE", "real unit: bright metal knob"),
        ("SIDE_R", "straight from the right"),
        ("PX_SIDE", "real unit: knob close up", [290, 1545, 580, 1685]),
        ("PH_ENDR", "real unit: spun end, switch at OFF"),
    ],
    build=["Slot with round ends.", "Short metal cylinder with a small edge."],
)
P.part(
    "dc_jack",
    "DC power socket",
    "socket",
    dict(dia=ri(6.3, "round mouth for the plug", 0.1), recess=est(0.3, "nearly flush with the wall on the render", 0.3)),
    dims=dict(
        body_w=ri(9.0, "body, outside", 0.15),
        body_h=ri(10.99, "body, outside", 0.15),
        body_lower=ri(
            1.0,
            "the middle of the body and of the wall opening lies this much under the middle of the mouth (z 39.26 against 40.26)",
            0.1,
        ),
        wall_opening_w=ri(9.51, "opening in the wall", 0.15),
        wall_opening_h=ri(11.39, "opening in the wall", 0.15),
        pin_dia=ri(2.2, "pin in the middle", 0.1),
    ),
    look=dict(type="socket", style="dc"),
    material="black plastic, metal pin",
    colour="#151516",
    finish="satin",
    standard="dc_jack_pcb_5_5x2_1",
    refs=[
        ("SIDE_D", "body, mouth and pin"),
        ("SIDE_R", "straight from the right"),
        ("PH_SIDE", "real unit"),
        ("PH_ENDR", "real unit: black body, round mouth, brass pin"),
    ],
    build=["Use the shared DC socket 5.5 x 2.1 mm.", "Rectangular opening in the wall, 1.0 mm lower than the mouth."],
    detail=[
        "The size is the round mouth, and the socket is placed by the middle of it; the black body round it is 9.0 x 10.99 mm and ends 1.75 mm under the top face.",
        "The studio keeps 2.2 mm under the top face free on a side wall: cut the body's hole from wall_opening_w and wall_opening_h, do not move the socket down.",
    ],
)
P.part(
    "key_light",
    "Party light mode button",
    "button",
    dict(dia=ri(3.6, "button", 0.15), protrude=d(1.1, "stands out of the right wall", 0.15)),
    dims=dict(wall_opening_dia=ri(4.0, "opening in the wall", 0.1), face_dia=ri(3.0, "flat end", 0.1)),
    look=dict(type="button", style="rubber unlit"),
    material="black plastic",
    colour="#1a1a1b",
    finish="satin black, glossy edge; the renders show it grey",
    motion=dict(kind="press", axis="x", travel_mm=TACT),
    refs=[
        ("SIDE_D", "three circles"),
        ("SIDE_R", "straight from the right"),
        ("PH_SIDE", "real unit: small black button"),
        ("PH_ENDR", "real unit: black button beside the DC socket"),
    ],
    build=["Small cylinder with a rounded edge."],
)

# ---- 5. REAL SHAPES -------------------------------------------------------------------------------------------------------
# Every piece as solids in its own axes: x right, y toward the player, z up from its base. On a wall: x right and y down as seen by
# someone who looks at that wall, z out of it. A cut takes away from everything that stands before it. Words: SHAPES.md of the kit.
CX, CY = 162.75, 124.595  # middle of the case
FACE, SK = 46.5, 33.38  # top face and lowest point of the skirt above the desk
r2 = lambda v, n=2: round(float(v), n) + 0.0
cs = lambda a: (math.cos(math.radians(a)), math.sin(math.radians(a)))


def shape(id, *solids, **kw):
    """solids may be single entries or lists of them"""
    q = P.parts[id]
    q["profile"] = {
        "kind": "solids",
        **(q["profile"] or {}),
        "solids": [e for t in solids for e in (t if isinstance(t, list) else [t])],
        **kw,
    }


# case: the outlines run on past the walls, the walls come from the box that is shared with them
OUT = [[-7.0, 45.0], [-7.0, 22.0]] + END_R
OUT = [[r2(x - CX), z] for x, z in OUT + [[325.5 - x, z] for x, z in reversed(OUT)]]
SIDE = [
    [r2(y - CY), z]
    for y, z in (
        [-5.0, 45.0],
        [-5.0, 9.43],
        [0.5, 3.93],
        [62.9, 3.93],
        [72.4, 11.0],
        [248.69, 11.0],
        [254.19, 16.5],
        [254.19, 45.0],
    )
]
WALL = 2.2


def hollow(t, low):
    """the hollow end moved inwards by the wall, cut off at the floor"""
    L = [[t, 23.75]]
    for (x0, z0), (x1, z1) in zip(END_R, END_R[1:]):
        n = math.hypot(x1 - x0, z1 - z0)
        x, z = (x0 + x1) / 2 - (z1 - z0) / n * t, (z0 + z1) / 2 + (x1 - x0) / n * t
        if x > t + 0.3:
            L.append([x, z])
    L.append([41.0, 3.93 + t])
    k = next((i for i, q in enumerate(L) if q[1] < low), None)
    if k:
        (x0, z0), (x1, z1) = L[k - 1], L[k]
        L = L[:k] + [[x0 + (z0 - low) / (z0 - z1) * (x1 - x0), low]]
    L = [[t, 45.0]] + L
    return [[r2(x - CX), r2(z)] for x, z in L + [[325.5 - x, z] for x, z in reversed(L)]]


def openings(z0):
    """all openings in the walls, cut through both case halves; z0 = level of the piece's own base"""
    left, right, rear = dict(axis=[-1, 0, 0], cut=True), dict(axis=[1, 0, 0], cut=True), dict(axis=[0, -1, 0], cut=True)
    at = lambda x, y, z: [r2(x), r2(y - CY, 3), r2(z - z0)]
    return [
        dict(box=[12.56, 11.21, 14], r=0.8, at=at(8 - CX, 170.13, 39.23), **left),
        dict(cyl=[5.4, 14], at=at(8 - CX, 186.13, 36.33), **left),
        dict(cyl=[5.4, 14], at=at(8 - CX, 202.14, 36.33), **left),
        dict(box=[8.0, 5.9, 14], r=2.95, at=at(8 - CX, 217.09, 36.89), **left),
        dict(cyl=[4.0, 14], at=at(CX - 8, 176.1, 37.96), **right),
        dict(box=[9.51, 11.39, 14], r=0.7, at=at(CX - 8, 189.6, 39.26), **right),
        dict(box=[9.1, 6.79, 14], r=3.39, at=at(CX - 8, 207.45, 37.07), **right),
    ] + [dict(cyl=[21.84, 14], at=at(x - CX, 8, 32.88), **rear) for x in (130.71, 162.74, 194.78)]


def seam_cuts(z0, above):
    """above: what stands over the seam (bottom case, 0.5 mm deep groove first); else what hangs under it (skirt)"""
    out = []
    for L, m, at, turn in ((SEAM_L, CY, [-CX, 0, 0], 90), (SEAM_R, CY, [CX, 0, 0], 90), (SEAM_B, CX, [0, -CY, 0], 0)):
        if above:
            dip = [q for i, q in enumerate(L) if q[1] < 38.9 or 0 < i < len(L) - 1 and min(L[i - 1][1], L[i + 1][1]) < 38.9]
            for low, deep in ((0.5, 1.0), (0.0, 12.0)):
                pts = [[r2(u - m), r2(z - low - z0)] for u, z in dip]
                out.append(dict(pts=pts + [[pts[-1][0], 42 - z0], [pts[0][0], 42 - z0]], d=deep, at=at, turn=turn, cut=True))
        else:
            pts = (
                [[r2(L[0][0] - m - 3), r2(39 - z0)]]
                + [[r2(u - m), r2(z - z0)] for u, z in L[1:-1]]
                + [[r2(L[-1][0] - m + 3), r2(39 - z0)]]
            )
            out.append(dict(pts=pts + [[pts[-1][0], -1.0], [pts[0][0], -1.0]], d=10, at=at, turn=turn, cut=True))
    return out


corner = [q for q in OUT[: len(OUT) // 2] if q[0] < 26 - CX]
corner = corner + [[corner[-1][0], 45.0]]
shape(
    "bottom_case",
    dict(
        pts=OUT,
        d=260,
        within=[
            dict(pts=SIDE, d=340, turn=90),
            dict(inset=[[0, 0], [0, 38.5], [0.5, 38.5], [0.5, 39.0]], w=325.5, d=249.19, r=3.0),
        ],
    ),
    dict(pts=hollow(WALL, 3.93 + WALL), d=59.7, at=[0, r2(WALL + 29.85 - CY), 0], cut=True),
    dict(pts=hollow(WALL, 11.0 + WALL), d=249.19 - 2 * WALL, cut=True),
    seam_cuts(0, True),
    openings(0),
    [
        dict(box=[r2(x1 - x0), r2(y1 - y0), 0.6], at=[r2((x0 + x1) / 2 - CX), r2((y0 + y1) / 2 - CY, 3), 10.7], cut=True)
        for x0, y0, x1, y1 in ((135.0, 168.6, 190.3, 199.9), (134.6, 214.7, 190.5, 231.1))
    ],
    [dict(cyl=[8.4, 32.4], at=[r2(x - CX), r2(y - CY, 3), 0], cut=True) for x, y, z in WELLS],
    [
        dict(
            rz=[[0, z - 0.5], [4.7, z - 0.5], [4.5, z], [4.2, z + 0.3], [0, z + 0.3]], at=[r2(x - CX), r2(y - CY, 3), 0], cut=True
        )
        for x, y, z in WELLS
        if z < 15
    ],
    [
        dict(
            rz=[[4.2, 0], [6.2, 0], [6.2, 35], [0, 35], [0, 32.4], [4.2, 32.4], [4.2, 0]],
            at=[r2(x - CX), r2(y - CY, 3), 0],
            within=dict(pts=corner if x < CX else [[-u, z] for u, z in corner], d=260),
        )
        for x, y, z in WELLS
        if z > 15
    ],
    [
        dict(
            rz=[[4.2, r2(z + 0.8)], [6.2, r2(z + 0.8)], [6.2, 35], [0, 35], [0, 32.4], [4.2, 32.4], [4.2, r2(z + 0.8)]],
            at=[r2(x - CX), r2(y - CY, 3), 0],
        )
        for x, y, z in WELLS
        if z < 15
    ],
    [
        dict(
            rz=[[10.5, 3.43], [11.0, 3.43], [11.5, 3.93], [11.5, 5.0], [10.5, 5.0], [10.5, 3.43]],
            at=[r2(x - CX), r2(16.05 - CY, 3), 0],
        )
        for x in (57.2, 268.3)
    ],
    solids_note="outer shell from the outlines; inside hollow with the estimated wall of 2.2 mm; the sixteen tubes are the screw wells; two shallow label fields and the rings round the rear feet at the end",
)
shape(
    "cover_skirt",
    dict(inset=[[0, 0], [0, 11.12]], w=325.5, d=249.19, r=3.0),
    dict(box=[r2(325.5 - 2 * WALL), r2(249.19 - 2 * WALL), 14], r=1.0, at=[0, 0, -1], cut=True),
    seam_cuts(SK, False),
    dict(box=[330, 10, r2(39 - SK + 1)], at=[0, CY, -1], cut=True),
    openings(SK),
    [dict(box=[0.88, 1.6, 14], at=[r2(x - CX), CY, -1], cut=True) for x in (120.77, 204.76)],
    base="lowest point of the skirt, 33.38 mm above the desk",
)
shape("foot", dict(rz=[[0, 0], [9.5, 0], [10, 0.5], [10, 3.93], [0, 3.93]]), base="desk")
shape(
    "case_screw",
    dict(rz=[[0, 0], [2.8, 0], [2.8, 0.9], [2.55, 1.5], [2.0, 2.0], [1.2, 2.3], [0, 2.4]]),
    [dict(box=[3.2, 0.7, 1.4], at=[0, 0, 1.2], turn=t, cut=True) for t in (0, 90)],
    base="underside of the head; estimate, no picture shows the screw",
)
shape(
    "speaker",
    dict(
        rz=[
            [0, 0],
            [16, 0],
            [16, 9],
            [18, 9],
            [25, 22],
            [26.25, 22],
            [26.25, 25],
            [25.5, 25],
            [23.5, 24.4],
            [22, 23.2],
            [9, 17.5],
            [7, 19],
            [0, 20],
        ]
    ),
    base="back of the magnet; estimate, only its rim and its darkness are seen",
)

arc = lambda cx, cy, r, a0, a1, n=6: [
    [r2(cx + r * cs(a0 + (a1 - a0) * i / n)[0], 3), r2(cy + r * cs(a0 + (a1 - a0) * i / n)[1], 3)] for i in range(n + 1)
]
shape(
    "grille_plate",
    dict(
        xy=arc(-159.675, -26.7, 1.0, 180, 270) + arc(159.675, -26.7, 1.0, 270, 360) + [[160.675, 27.7], [-160.675, 27.7]], h=1.4
    ),
    base="underside of the plate, 1.4 mm under the top face",
    solids_note="outline only: cut the holes by the formula and the list open_holes; round every edge by 0.3 mm",
)
for id, w, dd, r, t in (("rating_label", 54.4, 30.4, 2.0, 0.12), ("serial_label", 55.0, 15.3, 1.3, 0.1)):
    shape(id, dict(box=[w, dd, t], r=r), base="floor of its sunk field; the printing is in dossier.json, bottom_panel")

# light ball: a clear dome and, on its inner side, 73 flat facets: a table with 12 sides and three rings of 24 triangles
RING = [[(r * cs(a + 30 * i)[0], r * cs(a + 30 * i)[1], h) for i in range(12)] for r, h, a in FACETS]


def plate(corners, t=0.1, **look):
    """a flat triangle as a thin plate: its outer face lies on the three corners, its height runs up the slope"""
    p, q, r = [(x, -y, z) for x, y, z in corners]  # y to the rear while we reckon, as in Blender
    dot = lambda u, v: sum(a * b for a, b in zip(u, v))
    cross = lambda u, v: (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    unit = lambda u: tuple(a / math.sqrt(dot(u, u)) for a in u)
    n = unit(cross([a - b for a, b in zip(q, p)], [a - b for a, b in zip(r, p)]))
    n = n if n[2] > 0 else tuple(-a for a in n)
    up = unit((-n[2] * n[0], -n[2] * n[1], 1 - n[2] * n[2]))
    side = cross(n, up)
    o = [sum(c[m] for c in (p, q, r)) / 3 - t / 2 * n[m] for m in range(3)]
    pts = [[r2(dot([a - b for a, b in zip(c, o)], side), 3), r2(dot([a - b for a, b in zip(c, o)], up), 3)] for c in (p, q, r)]
    return dict(
        pts=pts, d=t, at=[r2(o[0], 3), r2(-o[1], 3), r2(o[2], 3)], axis=[r2(up[0], 4), r2(-up[1], 4), r2(up[2], 4)], **look
    )


def facets(**look):
    for k in range(3):
        A, B, ahead = RING[k], RING[k + 1], FACETS[k + 1][2] > FACETS[k][2]
        for i in range(12):
            j = i if ahead else (i + 1) % 12
            yield plate((A[i], A[(i + 1) % 12], B[j]), **look)
            yield plate((A[i], B[(j - 1) % 12], B[j]), **look)


shape(
    "light_ball",
    dict(rz=[q for q in ball if q[1] >= -2.0], alpha=0.25),
    dict(xy=[[r2(x), r2(y)] for x, y, z in RING[0]], h=0.1, at=[0, 0, r2(FACETS[0][1] - 0.1)], alpha=0.6),
    list(facets(alpha=0.6)),
    solids_note="first the smooth dome, then the flat table, then the 72 triangles as plates of 0.1 mm whose outer faces meet in the corners of facet_corners; model dome and facets as one clear shell",
)
shape(
    "ball_led",
    dict(inset=[[0, 0], [0, 1.4], [0.2, 1.6]], w=5.0, d=5.0, r=0.3),
    dict(cyl=[3.6, 0.1], at=[0, 0, 1.55], colour="#ffffff", glow=1.0),
    base="back of the lamp; estimate",
)

# keys and knobs reach 1.5 mm below the top face, so that no gap shows under them (that part is hidden, not measured)
GLOW = 0.8
for id in ("pad", "key_mode", "key_sync", "key_cue", "key_play"):
    q = P.parts[id]
    w, dd, tw, fw, fd = (
        float(v) for v in (q["size"]["w"], q["size"]["d"], q["dims"]["top_w"], q["dims"]["field_w"], q["dims"]["field_d"])
    )
    b = r2((w - tw) / 2)
    shape(
        id,
        dict(
            inset=[[0, -1.5], [0, r2(2 - b)], [r2(0.29 * b), r2(2 - 0.29 * b)], [b, 2.0]],
            w=r2(w),
            d=r2(dd),
            r=1.0,
            colour=q["light"]["colour"],
            glow=GLOW,
        ),
        dict(box=[r2(fw), r2(fd), 0.04], r=0.6, at=[0, 0, 1.97], colour="#1c1c1d"),
        base="top face; z -1.5 to 0 stands in the opening and is not measured",
    )
for id in ("key_load", "key_phones"):
    q = P.parts[id]
    ro, rt = float(q["size"]["dia"]) / 2, float(q["dims"]["top_dia"]) / 2
    b = r2(ro - rt)
    top = float(q["size"]["h"])
    rz = (
        [[0, -1.5], [r2(ro), -1.5]]
        + [[r2(ro - b + b * cs(t)[0]), r2(top - b + b * cs(t)[1])] for t in (0, 22.5, 45, 67.5)]
        + [[r2(rt), top], [0, top]]
    )
    lit = q["light"]
    shape(
        id,
        dict(rz=rz, **(dict(colour=lit["colour"], glow=GLOW) if lit else {})),
        [dict(cyl=[8.0, 0.04], at=[0, 0, r2(top - 0.03)], colour="#1c1c1d")] if lit else [],
        base="top face; z -1.5 to 0 stands in the opening and is not measured",
    )


def flutes(angles, z, *cutters, high=14.0):
    """round grooves cut by leaning cylinders; cutters = (radius of the groove floor at the lower end, at the upper end, radius of the cylinder): a slim deep one and a wide shallow one that softens its edges"""
    out = []
    for r_low, r_high, R in cutters:
        lean = (r_low - r_high) / high
        out += [
            dict(
                cyl=[r2(2 * R, 3), r2(high * math.hypot(1, lean), 3)],
                at=[r2((r_low + R) * cs(a)[0], 3), r2((r_low + R) * cs(a)[1], 3), z],
                axis=[r2(-lean * cs(a)[0], 4), r2(-lean * cs(a)[1], 4), 1],
                cut=True,
            )
            for a in angles
        ]
    return out


POINTER = [
    [0, 19.9],
    [3.45, 19.9],
    [3.75, 20.02],
    [4.0, 20.1],
    [4.3, 20.12],
    [4.7, 20.11],
    [5.0, 20.05],
    [5.25, 19.94],
    [5.48, 19.76],
    [5.67, 19.52],
    [5.8, 19.23],
    [5.87, 18.9],
    [5.89, 18.4],
    [6.03, 8.0],
    [6.07, 6.75],
    [6.6, 5.1],
    [6.86, 4.3],
    [6.91, 3.9],
    [6.91, 0],
    [6.4, 0],
    [6.3, 4.0],
    [5.3, 6.5],
    [4.9, 19.2],
    [0, 19.2],
]  # white rib: radius and height, over disc, rim, body and foot
shape(
    "knob",
    dict(rz=[[0, -1.5], [6.67, -1.5]] + KZ),
    flutes([-90 + 360 / 11 * k for k in range(1, 11)], 6.62, (5.58, 4.77, 1.07), (5.58, 4.97, 2.3)),
    dict(pts=POINTER, d=1.0, turn=-90, colour=WHITE),
    dict(cyl=[1.0, 0.69], at=[0, 0, 19.2], colour=WHITE),
    solids_note="the pointer stands at 12 o'clock (toward the rear); z -1.5 to 0 stands in the opening and is not measured",
)
shape(
    "browse_knob",
    dict(rz=[[0, -1.5], [9.7, -1.5]] + BZ),
    flutes([10 + 20 * k for k in range(18)], 6.55, (8.27, 6.96, 1.055), (8.27, 7.12, 2.4)),
    solids_note="z -1.5 to 0 stands in the opening and is not measured",
)

# jog wheel: each grip is a slim barrel that leans with the side; what stands out of the side has the drawn outline (mean rest 0.27 mm)
BARREL = [
    [0, 0.57],
    [4.78, 0.57],
    [4.8, 1.8],
    [4.81, 3.04],
    [4.77, 4.27],
    [4.65, 5.5],
    [4.42, 6.73],
    [4.11, 7.96],
    [3.75, 9.2],
    [3.34, 10.43],
    [0, 10.43],
]
shape(
    "jog_rim",
    dict(rz=[[0, -2.0], [54.1, -2.0]] + JZ),
    [
        dict(
            rz=BARREL,
            at=[r2(48.765 * c, 3), r2(48.765 * n, 3), -1.444],
            axis=[r2(-0.3359 * c, 4), r2(-0.3359 * n, 4), 0.9419],
            within=dict(cyl=[112, 12]),
        )
        for c, n in (cs(180 + 360 / 23 * k) for k in range(23))
    ],
    solids_note="one turned side and 23 barrels; round the edge between a grip and the side as grip_edge_w says. z -2 to 0 stands in the well and is not measured",
)
shape("jog_plate", dict(rz=[[0, 0], [44.0, 0], [44.0, 0.7], [43.9, 0.8], [0, 0.8]]), base="recess of the rim")
shape("led_window", dict(box=[5.11, 2.06, 1.65], r=0.2), base="2 mm below the top face")

# fader caps
q = P.parts["pitch_cap"]["profile"]
shape(
    "pitch_cap",
    dict(pts=q["narrow"], d=24, turn=90, within=dict(pts=q["wide"], d=24)),
    dict(box=[20, 0.95, 0.6], at=[0, 0, 12.2], cut=True),
    dict(box=[14.4, 0.93, 0.12], at=[0, 0, 12.1], colour=WHITE),
    dict(box=[2.0, 4.0, 6.0], at=[0, 0, -4.0], colour="#0e0e0f"),
    solids_note="cap, groove along the ridge, its white floor, stem in the slot (width of the stem is an estimate)",
)
q = P.parts["fader_cap"]["profile"]
END = lambda s, L: [[s * x, z] for x, z in L]
shape(
    "fader_cap",
    dict(pts=q["wide"], d=14, within=dict(pts=q["narrow"], d=30, turn=90)),
    [
        dict(inset=[[0.235, 15.7], [0, 16.9], [-0.12, 17.02], [-0.12, 19]], w=6.2, d=1.93, r=0.96, at=[s * 7.9, 0, 0], cut=True)
        for s in (-1, 1)
    ],
    [dict(pts=END(s, [[9.86, 0.7], [11, 0.7], [11, 15.9], [9.6, 15.9]]), d=0.8, cut=True) for s in (-1, 1)],
    [
        dict(
            xy=[
                [r2(s * x), y]
                for x, y in [[5.785 - 0.75 * cs(t)[1], r2(0.75 * cs(t)[0])] for t in range(0, 181, 20)]
                + [[8.95, -0.75], [9.6, -0.35], [9.6, 0.35], [8.95, 0.75]]
            ],
            h=0.1,
            at=[0, 0, 15.65],
            colour=WHITE,
        )
        for s in (-1, 1)
    ],
    [dict(pts=END(s, [[9.5, 1.6], [9.94, 1.6], [9.69, 15.74], [9.3, 15.74]]), d=0.7, colour=WHITE) for s in (-1, 1)],
    dict(box=[2.0, 4.0, 6.0], at=[0, 0, -4.0], colour="#0e0e0f"),
    solids_note="cap, slots in both ends of the top, shallow grooves down both end faces, white floors and lines, stem in the slot (the stem is an estimate)",
)

# walls
DARK = "#0a0a0b"
MOUTH = [[-4.625, 4.325], [4.625, 4.325], [4.625, -3.325], [3.625, -4.325], [-3.625, -4.325], [-4.625, -3.325]]
shape(
    "usb_b",
    dict(box=[12.06, 10.81, 9.0], r=0.6, at=[0, 0, -9.3]),
    dict(xy=MOUTH, h=9.0, at=[0, 0, -8.3], cut=True),
    dict(box=[9.2, 8.6, 0.1], at=[0, 0, -8.3], colour=DARK),
    dict(box=[5.9, 3.71, 7.2], at=[0, 0, -8.2], colour="#e6e6e8"),
    [dict(box=[1.0, 0.3, 6.6], at=[x, y, -8.2], colour="#b8923a", metal=True) for x in (-1.25, 1.25) for y in (-1.9, 1.9)],
    base="outer face of the wall; the shell ends 0.3 mm behind it",
)
shape(
    "jack_3_5",
    dict(rz=[[1.8, -10], [2.5, -10], [2.5, -0.3], [2.4, -0.2], [1.9, -0.2], [1.8, -0.3], [1.8, -10]]),
    dict(cyl=[3.6, 0.2], at=[0, 0, -10], colour="#050505"),
    base="outer face of the wall",
)
shape(
    "dc_jack",
    dict(box=[9.0, 10.99, 10.0], r=0.5, bevel=0.5, at=[0, 1.0, -10.3]),
    dict(cyl=[6.3, 9.0], at=[0, 0, -8.3], cut=True),
    dict(rz=[[0, -8.4], [1.1, -8.4], [1.1, -1.4], [0.7, -0.9], [0, -0.9]], at=[0, 0, 0], colour="#b9bbbf", metal=True),
    base="outer face of the wall; the body ends 0.3 mm behind it",
)
shape(
    "switch_speakers",
    dict(rz=[[0, -2.6], [2.75, -2.6], [2.75, 2.5], [2.25, 3.0], [0, 3.0]]),
    dict(box=[12.0, 8.5, 0.6], at=[-1.05, 0, -3.2], colour=DARK),
    base="outer face of the wall; behind the slot lies a dark slide",
)
shape(
    "switch_power",
    dict(rz=[[0, -2.6], [3.2, -2.6], [3.2, 2.4], [2.7, 2.9], [0, 2.9]]),
    dict(box=[13.0, 9.5, 0.6], at=[-1.15, 0, -3.2], colour=DARK),
    base="outer face of the wall; behind the slot lies a dark slide",
)
shape("key_light", dict(rz=[[0, -2.6], [1.8, -2.6], [1.8, 0.8], [1.5, 1.1], [0, 1.1]]), base="outer face of the wall")

# ---- 6. PLACES -----------------------------------------------------------------------------------------------------------
P.place(
    "bottom_case", "body", float(W) / 2, float(D) / 2, 0, note="its outlines count from the desk: put their z = 0 on the desk"
)
P.place(
    "top_cover",
    "cover",
    float(W) / 2,
    float(D) / 2,
    est(44.5, "underside of the plate: top face less the estimated wall of 2.0", 0.6),
)
P.place(
    "cover_skirt",
    "skirt",
    float(W) / 2,
    float(D) / 2,
    re_(33.38, "lowest point of the skirt, under the light balls"),
    parent="cover",
    note="one moulding with the top plate",
)
for n, x, y, w in (
    ("front_left", 54.0, 225.12, "f"),
    ("front_right", 271.5, 225.12, "f"),
    ("rear_left", 57.2, 16.05, "r"),
    ("rear_right", 268.3, 16.05, "r"),
):
    fx, fy = photo(
        x,
        "FRONT+PH_UNDER" if w == "f" else "REAR+PH_UNDER",
        "foot on the straight render through its solved camera; the photo from below agrees",
        0.5,
    ), (
        le(y, "foot in both side drawings")
        if w == "f"
        else photo(y, "SIDE_L+SIDE_R+PH_UNDER", "foot on both straight side renders; the photo from below agrees", 0.4)
    )
    if w == "f":
        P.place("foot_boss", f"boss_{n}", fx, fy, le(3.5, "lower edge of the ring"), parent="body")
    P.place("foot", f"foot_{n}", fx, fy, 0, parent="body")
for i, (x, y, z) in enumerate(WELLS):
    P.place(
        "case_screw",
        f"screw_{('left' if x < CX else 'right') + ('_end' if i < 8 else '_inner')}_{(7.3, 85.6, 153.8, 241.8).index(y) + 1}",
        photo(x, "PH_UNDER", "middle of the well on the photo from below, mean of the left and the right one", 0.5),
        (
            le(y, "front well in the side drawing", 0.3)
            if y > 240
            else photo(y, "SIDE_L+SIDE_R+PH_UNDER", "row of wells on the straight side renders; the photo from below agrees", 0.4)
        ),
        est(30.0, f"head at the bottom of the well, all at the same height; the mouth of this well lies at z {z}", 8),
        parent="body",
        face="bottom",
    )
P.place(
    "rating_label",
    "rating_label",
    photo((LX0 + LX1) / 2, "PH_UNDER+PH_LABEL", "middle of the label", 0.4),
    photo((LY0 + LY1) / 2, "PH_UNDER+PH_LABEL", "middle of the label", 0.4),
    est(11.3, "floor of its sunk field", 0.15),
    parent="body",
    face="bottom",
    note="read with the rear edge of the unit on top",
)
P.place(
    "serial_label",
    "serial_label",
    photo((SX0 + SX1) / 2, "PH_UNDER+PH_LABEL3", "middle of the label", 0.4),
    photo((SY0 + SY1) / 2, "PH_UNDER+PH_LABEL3", "middle of the label", 0.4),
    est(11.3, "floor of its sunk field", 0.15),
    parent="body",
    face="bottom",
    note="read with the rear edge of the unit on top",
)

# SPEAKER BLOCK
P.put(
    "grille_plate",
    "speakers.grille",
    (d(162.735, "middle of the plate"), d(29.76, "middle of the plate")),
    "speakers",
    "Speaker grille",
    z_base=H - 1.4,
    h=drw(0.0, "LEFT_D+SIDE_D", "flush with the top face", 0.2),
    manual_ref="top 20",
)
P.put(
    "grille_badge",
    "speakers.badge",
    (d(162.8, "x 121.2 to 204.4"), d(27.3, "y 20.1 to 34.5")),
    "speakers",
    "Raised maker word (leave blank)",
)
for s, (x, y) in zip(("left", "right"), SPK):
    P.place(
        "speaker",
        f"speaker_{s}",
        x,
        y,
        est(17.5, "the driver hangs under the plate", 4),
        parent="cover",
        note="the edge of the driver, radius 25.5, shows through the open holes",
    )

# LIGHT BALLS
BALLS = (("1", 130.71), ("2", 162.74), ("3", 194.78))
for n, x in BALLS:
    P.put(
        "light_ball",
        f"rear.light_{n}",
        (d(x, "middle of the arc from above", 0.1), re_(32.88, "middle of the round opening", 0.1)),
        "rear",
        f"Party light {n}",
        face="rear",
        manual_ref="rear: party balls",
    )
    P.place(
        "ball_led",
        f"rear.led_{n}",
        photo(x, "PH_REAR", "on the axis of the ball", 0.6),
        photo(
            4.7,
            "PH_REAR",
            "the sight lines to the three bright points cross the axes of the balls 4.1, 4.8 and 5.3 mm behind the wall",
            0.8,
        ),
        photo(32.88, "PH_REAR", "on the axis of the ball: 32.6 to 33.1", 0.5),
        parent="body",
        face="rear",
    )

# decks
SH = dict(
    deck_left=dict(
        pads=("F10966", "F10968", "F10975", "F10978"),
        mode="F10970",
        sync="F10980",
        cue="F10985",
        play="F10989",
        jog="F9936",
        px=100.215,
        wx=81.545,
        dig=0.0,
    ),
    deck_right=dict(
        pads=("F10993", "F10995", "F11002", "F11005"),
        mode="F10997",
        sync="F11007",
        cue="F11012",
        play="F11016",
        jog="F9941",
        px=304.795,
        wx=286.745,
        dig=205.08,
    ),
)
for i, (s, q) in enumerate(SH.items()):
    P.put("jog_rim", f"{s}.jog", T[q["jog"]], s, "Jog wheel", manual_ref="top 12")
    P.place("jog_ring", f"{s}.jog_ring", T[q["jog"]].x, T[q["jog"]].y, H + le(10.6, "0.1 mm above the plate"), parent=f"{s}.jog")
    P.place(
        "jog_plate",
        f"{s}.jog_plate",
        T[q["jog"]].x,
        T[q["jog"]].y,
        H + le(10.5, "top of the plate level with the rim"),
        parent=f"{s}.jog",
        rot=0,
    )
    for n, f in enumerate(q["pads"]):
        P.put(
            "pad",
            f"{s}.pad{n + 1}",
            T[f],
            s,
            f"Pad {n + 1}",
            cap_text=str(n + 1),
            cap_text_place="rear left corner of the field",
            manual_ref="top 17",
        )
    P.put(
        "key_mode",
        f"{s}.pad_mode",
        T[q["mode"]],
        s,
        "Pad mode",
        cap_icon="four squares",
        group_label="PAD MODE",
        manual_ref="top 18",
    )
    P.put("key_sync", f"{s}.sync", T[q["sync"]], s, "Sync", cap_text="SYNC", manual_ref="top 14")
    P.put("key_cue", f"{s}.cue", T[q["cue"]], s, "Cue", cap_text="CUE", manual_ref="top 15")
    P.put("key_play", f"{s}.play", T[q["play"]], s, "Play / pause", cap_icon="play_pause", manual_ref="top 16")
    for n, (w, y) in enumerate((("HOT CUE", 201.615), ("LOOP", 206.61), ("SAMPLE", 211.61), ("EFFECT", 216.635))):
        P.put(
            "led_window",
            f"{s}.mode_led_{n + 1}",
            (d(q["wx"], "eight windows", 0.1), d(y, "eight windows", 0.1)),
            s,
            f"{w.title()} mode lamp",
            label=w,
            lit=n == 0,
            h=photo(-0.35, "PH_LEFT+PH_DECK", "sunk below the top face", 0.2),
            z_base=H - 2.0,
            manual_ref="top 19",
        )
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        (d(q["px"], "middle of the cap and of its slot", 0.1), d(215.55, "middle of the cap", 0.1)),
        s,
        "Pitch",
        slot=dict(x=q["px"], y0=189.26, y1=241.85, w=3.06),
        scale=dict(
            x0=(89.87, 294.77)[i],
            x1=(109.85, 314.7)[i],
            y0=193.67,
            y1=237.4,
            ticks=19,
            major_every=18,
            line_mm=0.27,
            major_line_mm=1.0,
            note="every line runs on to both edges of the slot (drawing and real photo) and stops there: nothing is printed on the walls of the slot",
        ),
        manual_ref="top 13",
    )

# mixer
ROW = dict(
    level=("Channel level", "LEVEL", "F4463", "F4920", 5),
    treble=("High EQ", "TREBLE", "F4281", "F4723", 6),
    bass=("Low EQ", "BASS", "F2793", "F3315", 7),
    filter=("Filter", "FILTER", "F2622", "F3144", 8),
)
for k, (n, w, a, b, ref) in ROW.items():
    for c, f in ((1, a), (2, b)):
        P.put("knob", f"mixer.{k}_{c}", T[f], "mixer", f"{n}, channel {c}", label=w, angle_deg=0, manual_ref=f"top {ref}")
P.put("knob", "mixer.headphone_level", T["F2967"], "mixer", "Headphone level", label="HEADPHONE", angle_deg=0, manual_ref="top 4")
P.put("knob", "mixer.main_level", T["F2489"], "mixer", "Main level", label="MAIN", angle_deg=0, manual_ref="top 3")
P.put("browse_knob", "mixer.browse", T["F4615"], "mixer", "Browse", label="BROWSE", manual_ref="top 1")
for c, f, x in ((1, "F4416", 133.715), (2, "F4675", 191.76)):
    P.put("key_load", f"mixer.load_{c}", T[f], "mixer", f"Load, deck {c}", cap_text=str(c), label="LOAD", manual_ref="top 2")
    P.put(
        "key_phones",
        f"mixer.phones_{c}",
        T[("F2902", "F2908")[c - 1]],
        "mixer",
        f"Headphone cue, channel {c}",
        cap_icon="headphones",
        manual_ref="top 11",
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (d(x, "middle of the cap and of its slot", 0.1), d(195.23, "middle of the cap", 0.1)),
        "mixer",
        f"Channel volume {c}",
        slot=dict(x=x, y0=169.03, y1=221.55, w=3.0),
        scale=dict(
            x0=(122.86, 180.91)[c - 1],
            x1=(144.5, 202.55)[c - 1],
            y0=173.38,
            y1=217.55,
            ticks=10,
            major_every=9,
            line_mm=0.35,
            major_line_mm=0.71,
            note="every line runs on to both edges of the slot and stops there: nothing is printed on the walls of the slot",
        ),
        manual_ref="top 9",
    )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (d(162.765, "middle of the cap", 0.1), d(235.635, "middle of the cap and of its slot", 0.1)),
    "mixer",
    "Crossfader",
    cap=dict(
        w=d(9.0, "x 158.27 to 167.26", 0.15),
        d=d(20.05, "y 225.61 to 245.66", 0.15),
        h=photo(
            17.0,
            "PH_FRONT+PH_ENDL",
            "16.9 on the maker's close-up of a real unit (corner marks, lower edge at 0.9), 17.0 on the straight photo of the left end; the same piece as the channel caps",
            0.4,
        ),
        color="#1a1a1b",
        finish="satin",
        line=True,
        line_color=WHITE,
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=235.635, x0=136.45, x1=189.02, w=3.11),
    scale=dict(
        x0=140.18,
        x1=185.18,
        y0=225.61,
        y1=246.19,
        ticks=3,
        major_every=2,
        line_mm=0.76,
        major_line_mm=0.53,
        note="three lines square to the slot, each runs on to both its edges and stops there (nothing on the walls of the slot); the middle one is the thickest",
    ),
    manual_ref="top 10",
)

# REAR AND SIDE PARTS (y as on the top, z above the desk)
P.put(
    "usb_b",
    "left.usb",
    (
        le(170.13, "middle of the shell and of the opening for the plug", 0.1),
        le(39.23, "middle of the shell and of the opening for the plug", 0.1),
    ),
    "left",
    "USB",
    face="left",
    manual_ref="left 1",
    note="its name USB is printed on the top face beside it",
)
P.put(
    "jack_3_5",
    "left.main_out",
    (le(186.13, "middle of the jack", 0.1), le(36.33, "middle of the jack", 0.1)),
    "left",
    "Main out",
    face="left",
    manual_ref="left 2",
    note="MAIN is printed on the top face",
)
P.put(
    "jack_3_5",
    "left.phones",
    (le(202.14, "middle of the jack", 0.1), le(36.33, "middle of the jack", 0.1)),
    "left",
    "Headphones",
    face="left",
    manual_ref="left 3",
    note="a headphone mark is printed on the top face",
)
P.put(
    "switch_speakers",
    "left.speakers",
    (le(218.14, "middle of the knob, drawn at OFF", 0.1), le(36.88, "middle of the knob", 0.1)),
    "left",
    "Speakers on/off",
    face="left",
    manual_ref="left 4",
    slot_yz=[213.09, 33.94, 221.09, 39.84],
    note="the renders show the knob 0.7 mm lower in its slot: the slider has play",
)
P.put(
    "key_light",
    "right.light_mode",
    (ri(176.1, "middle of the button", 0.1), ri(37.96, "middle of the button", 0.1)),
    "right",
    "Party light mode",
    face="right",
    manual_ref="right 3",
)
P.put(
    "dc_jack",
    "right.power_in",
    (
        ri(189.6, "middle of the body and of its round mouth", 0.1),
        ri(40.26, "middle of the round mouth; the body's middle is at 39.26", 0.1),
    ),
    "right",
    "Power input",
    face="right",
    manual_ref="right 2",
)
P.put(
    "switch_power",
    "right.power",
    (ri(206.3, "middle of the knob, drawn at ON", 0.1), ri(37.06, "middle of the knob", 0.1)),
    "right",
    "Power switch",
    face="right",
    manual_ref="right 1",
    slot_yz=[202.9, 33.67, 212.0, 40.46],
    note="the slot fits the real photo; the knob sits 0.6 mm higher there and 0.7 mm lower on the renders: the slider has play",
)

# ---- 7. PRINTING ---------------------------------------------------------------------------------------------------------
NARROW, LIGHT, WIDE = "narrow bold", "narrow light", "wide bold"  # three styles of lettering, described in P.brief


def say(text, x0, y0, x1, y1, dx=0.0, turn=0, size=None, dy=0.0, src="TOP", **k):
    """a printed word: the box round its letters is measured on the drawing; turn = 90 clockwise, -90 counter-clockwise; dy = moved on the real unit"""
    k.setdefault("font", NARROW)
    q = TP.box(x0 + dx, y0, x1 + dx, y1)
    r = [q.rect[0], round(q.rect[1] + dy, 2), q.rect[2], round(q.rect[3] + dy, 2)]
    P.print(
        "printed_text",
        r,
        src,
        text=text,
        size_mm=size or (q.w if turn else q.h),
        text_size=round(float(size or (q.w if turn else q.h)) / 0.716, 2),
        color=k.pop("color", WHITE),
        **({"rot_deg": turn} if turn else {}),
        **k,
    )


def real(text, r, src, size=None, **k):
    """a printed word whose place was read from photos of the real unit through their solved cameras"""
    k.setdefault("font", NARROW)
    P.print(
        "printed_text",
        r,
        src,
        text=text,
        size_mm=size or round(r[3] - r[1], 2),
        text_size=round((size or r[3] - r[1]) / 0.716, 2),
        color=WHITE,
        tol_mm=0.2,
        **k,
    )


def outline(x0, y0, x1, y1):
    """the drawn outlines of a small mark in mm; they lie on the marks of the real unit within 0.3 mm"""
    return [
        simplify([[round(a, 2), round(b, 2)] for a, b in q["pts"]], 0.03)
        for q in TP.inside(x0, y0, x1, y1)
        if q.get("pts") and q["closed"] and q["w"] < 9
    ]


def mark(cx, cy, deg, r0, r1, w, src="TOP", **k):
    s, c = math.sin(math.radians(deg)), math.cos(math.radians(deg))
    A, B = (cx + r0 * s, cy - r0 * c), (cx + r1 * s, cy - r1 * c)
    P.print(
        "printed_line",
        [min(A[0], B[0]) - w / 2, min(A[1], B[1]) - w / 2, max(A[0], B[0]) + w / 2, max(A[1], B[1]) + w / 2],
        src,
        points=[A, B],
        line_mm=w,
        color=WHITE,
        **k,
    )


for i, (s, q) in enumerate(SH.items()):
    dx = 205.08 * i
    n = str(i + 1)
    fr, dg = (
        ([101.46, 167.74, 112.48, 178.78], [105.24, 170.60, 107.98, 175.92]),
        ([305.92, 167.76, 316.94, 178.72], [309.36, 170.36, 313.60, 175.68]),
    )[i]
    P.print(
        "printed_frame",
        fr,
        "PH_TOP+PH_DECK+HERO",
        what=f"frame round the deck number {n}",
        color=WHITE,
        line_mm=0.75,
        corner_r=1.6,
        tol_mm=0.2,
        note="rounded square round the deck number; real photos and render agree, the manual drawing has an older place 2.9 mm nearer the player",
    )
    real(n, dg, "PH_TOP+PH_DECK+HERO", font=WIDE)
    say("PAD MODE", 68.4, 194.8, 81.6, 197.6, dx, color="#111111", note="black letters on the white field")
    f = TP.box(65.0 + dx, 193.9, 84.7 + dx, 198.6)
    P.print("printed_fill", f.rect, "TOP", color=WHITE, corner_r=0.3, note="white field behind PAD MODE")
    for w, y0, y1 in (("HOT CUE", 200.5, 202.8), ("LOOP", 205.6, 207.7), ("SAMPLE", 210.5, 212.7), ("EFFECT", 215.6, 217.7)):
        say(w, 70.2, y0, 78.2, y1, dx)
    ln = TP.box(16.4 + dx, 222.4, 85.2 + dx, 223.2)
    P.print("printed_line", ln.rect, "TOP", color=WHITE, line_mm=0.35, note="line between pads and transport keys")
    px = (110.6, 315.5)[i]
    say("−%", px, 192.4, px + 4.9, 194.8), say("0%", px, 214.3, px + 4.9, 216.7), say("+%", px, 236.2, px + 4.9, 238.6)
    for y0, y1, w in ((211.0, 213.5, "up"), (217.6, 220.1, "down")):
        t = TP.box(px + 1.0, y0, px + 4.2, y1)
        P.print(
            "printed_icon",
            t.rect,
            "TOP",
            icon=f"arrow_{w}",
            color=WHITE,
            outlines=outline(px + 1.0, y0, px + 4.2, y1),
            note="plain triangle",
        )
    c = TP.box((89.6, 294.5)[i], 215.0, (110.2, 315.0)[i], 216.0)
    P.print(
        "printed_line",
        c.rect,
        "TOP",
        color=WHITE,
        line_mm=0.53,
        note="middle line of the pitch scale, thicker than its neighbours",
    )
    # letters on the keys: they stand 2.0 mm above the top face
    on = lambda k: dict(on=f"{s}.{k}", level=2.0)
    for t, x0, y0, x1, y1, k in (
        ("1", 19.5, 186.5, 22.1, 190.8, "pad1"),
        ("2", 43.4, 186.4, 47.5, 190.9, "pad2"),
        ("3", 19.0, 205.6, 23.2, 210.2, "pad3"),
        ("4", 43.4, 205.6, 47.5, 210.1, "pad4"),
    ):
        say(t, x0, y0, x1, y1, dx, color=RED, font=WIDE, **on(k))
    say("SYNC", 19.8, 232.0, 33.4, 237.4, dx, color=BLUE_T, **on("sync")), say(
        "CUE", 45.8, 232.0, 55.8, 237.4, dx, color=RED, **on("cue")
    )
    t = TP.box(70.2 + dx, 232.0, 79.4 + dx, 237.4)
    P.print(
        "printed_icon",
        t.rect,
        "TOP",
        icon="play_pause",
        text="play and pause mark",
        color=GREEN,
        outlines=outline(70.2 + dx, 232.0, 79.4 + dx, 237.4),
        **on("play"),
    )
    t = TP.box(67.5 + dx, 186.2, 82.0 + dx, 191.0)
    P.print(
        "printed_icon",
        t.rect,
        "TOP",
        icon="four rounded squares, two by two",
        color=RED,
        outlines=outline(67.5 + dx, 186.2, 82.0 + dx, 191.0),
        note="on the real unit each square is 3.0 x 1.9 mm with gaps of 0.5 mm, so the four look a little fuller than drawn",
        **on("pad_mode"),
    )
    # centre print of the jog, drawn with the needle to the rear as on the pictures
    cx, cy = float(T[q["jog"]].x), float(T[q["jog"]].y)
    jp = dict(on=f"{s}.jog", level=11.3, color="#b4b6bc")
    ring = lambda r0, r1, gap: P.print(
        "printed_arc",
        [cx - r1, cy - r1, cx + r1, cy + r1],
        "TOP",
        centre=[cx, cy],
        arcs=[dict(a0=gap, a1=360 - gap)],
        r_outer=r1,
        w_centre=round(r1 - r0, 2),
        w_ends=round(r1 - r0, 2),
        **jp,
    )
    ring(13.4, 13.8, 0.8), ring(19.7, 20.05, 4.6)
    for a, w in (
        ([round(180 + 6.27 * k, 2) for k in range(-27, 28)], 1.06),
        ([round(180 + e * (3.13 + 6.27 * k), 2) for e in (-1, 1) for k in range(28)], 0.3),
    ):
        P.print(
            "printed_dots",
            [cx - 18, cy - 18, cx + 18, cy + 18],
            "TOP",
            centre=[cx, cy],
            r_mm=16.75,
            dot_mm=0,
            angles_deg=[],
            end_dashes=dict(angles_deg=sorted(a), r0=15.49, r1=18.0, w=w),
            note=f"{len(a)} radial ticks {w} mm wide; angles from the needle, clockwise",
            **jp,
        )
    for x0, x1 in ((-1.6, -0.55), (0.55, 1.6)):
        P.print("printed_line", [cx + x0, cy - 43.95, cx + x1, cy - 19.6], "TOP", line_mm=1.05, note="needle bar", **jp)
    P.print(
        "printed_line",
        [cx - 0.19, cy - 18.0, cx + 0.19, cy - 13.7],
        "TOP",
        line_mm=0.38,
        note="thin line between the needle bars and the inner ring",
        **jp,
    )
    P.brand(
        [cx - 11.5, cy - 11.5, cx + 11.5, cy + 11.5], "HERO", "round maker emblem in the middle of the jog plate", on=f"{s}.jog"
    )

REAL = "PH_TOP+TOP"
for c, x in ((0, 0.0), (1, 58.02)):
    for k in ("level", "treble", "bass"):
        f = T[ROW[k][2 + c]]
        mark(
            f.x,
            f.y,
            0,
            8.05,
            9.7,
            0.6,
            REAL,
            tol_mm=0.4,
            note=f"middle mark, {ROW[k][1]}: the drawing has it upright 0.3 mm left of the axis, the renders 0.2 mm right of it and leaning to the right; on the real photo the knob hides it",
        )
        mark(f.x, f.y, -155.5 if k == "level" else -150.5, 8.05, 9.2 if k == "level" else 9.5, 0.45, REAL, note="MIN end"), mark(
            f.x, f.y, 155.5, 8.05, 9.45, 0.9, REAL, note="MAX end"
        )
    up = dict(dy=-0.4, src=REAL, tol_mm=0.2)  # on the real unit this row of words stands 0.4 mm nearer the rear than drawn
    say("MIN", 126.8, 89.1, 130.45, 91.1, x, **up), say("MAX", 137.3, 89.1, 141.4, 91.1, x, **up), say(
        "LEVEL", 130.2, 91.15, 137.3, 93.6, x, **up
    )
    for w, y in (("TREBLE", 112.9), ("BASS", 136.8)):
        say("−∞", 126.0, y, 129.6, y + 2.1, x), say("+6dB", 136.8, y, 141.6, y + 2.1, x)
    say("TREBLE", 129.3, 115.0, 137.9, 117.5, x), say("BASS", 130.2, 138.8, 136.8, 141.4, x)
    f = T[ROW["filter"][2 + c]]
    tick = [
        [e * round(5.38 * k, 1), 9.13, round(9.62 + max(0.0, 5.38 * k - 21.5) * 0.0156, 2)] for e in (-1, 1) for k in range(1, 28)
    ]
    P.print(
        "printed_dots",
        [f.x - 11.6, f.y - 11.6, f.x + 11.6, f.y + 11.6],
        "PH_TOP+TOP",
        centre=[f.x, f.y],
        r_mm=10.3,
        dot_mm=0,
        angles_deg=[],
        end_dashes=dict(angles_deg=sorted(t[0] for t in tick), r0=9.13, r1=10.6, w=0.47),
        ticks=sorted(tick),
        color=WHITE,
        tol_mm=0.2,
        note="ring of 54 ticks round FILTER, 27 to each side, none at the top; ticks lists [angle, inner radius, outer radius]: they grow longer from the top to both ends. Radii from the real unit; drawing and renders have the ring 0.5 mm nearer the knob",
    )
    for w, cx, cy, a in (("LO", 129.73, 161.66, 20), ("HI", 138.05, 161.60, -20)):
        real(
            w,
            [round(cx + x - 1.1, 2), round(cy - 0.95, 2), round(cx + x + 1.1, 2), round(cy + 0.95, 2)],
            "PH_TOP+TOP",
            size=1.55,
            rot_deg=a,
            note="follows the ring",
        )
    say("FILTER", 130.0, 163.4, 137.6, 165.9, x)
for f, y0, y1 in ((T["F2967"], 137.5, 139.6), (T["F2489"], 185.4, 187.4)):
    mark(f.x, f.y, -150, 8.05, 9.7, 0.45, REAL, note="MIN end"), mark(f.x, f.y, 152.5, 8.05, 9.8, 1.0, REAL, note="MAX end")
    say("MIN", 154.3, y0, 158.5, y1), say("MAX", 167.0, y0, 171.7, y1)
say("HEADPHONE", 156.2, 140.6, 169.7, 143.1), say("MAIN", 158.7, 188.5, 165.9, 191.4)
real(
    "BROWSE",
    [155.2, 94.45, 169.75, 97.6],
    "PH_TOP",
    note="on the real unit 1.2 mm nearer the player than in the drawing, to clear the wider white ring",
)
say("LOAD", 152.3, 109.9, 159.0, 112.8), say("LOAD", 166.6, 109.9, 173.4, 112.8)
for c, x0, x1 in ((1, 154.3, 156.7), (2, 168.2, 171.4)):
    say(str(c), x0, 102.2, x1, 106.0, on=f"mixer.load_{c}", level=1.8, font=WIDE, color="#bcc4c6")
for c, f in ((1, "F10729"), (2, "F10731")):
    P.print(
        "printed_icon",
        T[f].rect,
        "TOP",
        icon="headphones",
        color=RED,
        outlines=outline(*[v + e for v, e in zip(T[f].rect, (-0.05, -0.05, 0.05, 0.05))]),
        on=f"mixer.phones_{c}",
        level=2.0,
    )
P.print(
    "printed_arc",
    [162.76 - 13.5, 80.07 - 13.5, 162.76 + 13.5, 80.07 + 13.5],
    "PH_TOP",
    centre=[162.76, 80.07],
    arcs=[dict(a0=0, a1=360)],
    r_outer=13.5,
    w_centre=1.4,
    w_ends=1.4,
    r=12.8,
    line_mm=1.4,
    from_deg=0,
    to_deg=360,
    color=WHITE,
    tol_mm=0.2,
    note="printed white ring round the browse knob, 1.4 mm wide (24.2 to 27.0 mm), on the real unit; the drawing (22.1 to 24.0) shows an older artwork",
)
for t, x in (("1", 126.6), ("2", 191.4)):
    b = TP.box(x, 231.8, x + 7.6, 239.5)
    P.print(
        "printed_frame", b.rect, "TOP", what=f"frame round the {t} beside the crossfader", color=WHITE, line_mm=0.55, corner_r=1.2
    )
    say(t, x + 1.2, 233.4, x + 6.4, 238.0, font=WIDE)
say("PARTY DJ CONTROLLER", 247.6, 62.2, 283.1, 66.6, font=LIGHT)
P.brand([44.7, 61.1, 75.7, 66.6], "TOP", "maker word, rear left of the left deck"), P.brand(
    [147.6, 199.4, 177.9, 210.0], "TOP", "model name with a small red pattern of squares, in the middle of the mixer"
)
P.brand([BADGE[0], BADGE[1], BADGE[2], BADGE[3]], "TOP", "raised maker word on the grille (piece grille_badge)")
# the holes of grille_plate by its formula: not printing, but listed here with their centres, so that every flat picture of the panel has them
HOLES = {True: [], False: []}
for k in range(129):
    for n in range(17 - k % 2):
        x, y = 3.486 + 2.4884 * k, (3.786 + 3.2415 * n) if k % 2 == 0 else (5.31 + 3.2409 * n)
        if not (BADGE[0] < x < BADGE[2] and BADGE[1] < y < BADGE[3]):
            HOLES[any(j in OPEN and OPEN[j][0] <= n <= OPEN[j][1] for j in (k, 128 - k))].append([round(x, 2), round(y, 2)])
assert len(HOLES[True]) == 472
for through, words, tone in (
    (True, "open holes, 236 over each speaker", "#050505"),
    (False, "blind dimples, 0.45 mm deep; those under the raised word are left out", "#161617"),
):
    P.print(
        "printed_dots",
        [2.06, 2.06, 323.41, 57.46],
        "TOP+PH_REAR",
        points=HOLES[through],
        dot_mm=2.0,
        level=0.02,
        color=tone,
        on="speakers.grille",
        note=f"NOT PRINTED: centres of the {len(HOLES[through])} {words} (piece grille_plate)",
    )
for s, dx in (("left", 0.0), ("right", 205.0)):
    for L in (CRES_A, turn(CRES_A, 60.254, 124.272)):
        L = [[round(x + dx, 2), y] for x, y in L]
        P.print(
            "sunk_shape",
            [min(x for x, y in L), min(y for x, y in L), max(x for x, y in L), max(y for x, y in L)],
            "TOP+PH_DECK",
            outline=L,
            depth_mm=1.2,
            color="#0e0e0f",
            note=f"NOT PRINTED: sunk crescent beside the {s} jog (piece top_cover)",
        )
# words beside the sockets: turned, so that they are read from the ends of the unit
for t, *b in (
    ("USB", 4.0, 167.4, 7.0, 173.0),
    ("MAIN", 4.0, 182.6, 7.0, 189.6),
    ("SPEAKERS", 4.0, 211.2, 7.0, 225.0),
    ("ON/OFF", 1.4, 214.8, 3.4, 221.5),
):
    say(t, *b, turn=90, note="read from the left end")
P.print(
    "printed_icon",
    TP.box(3.8, 199.2, 9.2, 205.0).rect,
    "TOP",
    icon="headphones",
    rot_deg=90,
    color=WHITE,
    outlines=outline(3.8, 199.2, 9.2, 205.0),
)
for y0, y1, k in ((169.0, 171.3, "USB"), (184.9, 187.3, "MAIN"), (200.9, 203.2, "headphones")):
    P.print(
        "printed_icon",
        TP.box(1.1, y0, 2.9, y1).rect,
        "TOP",
        icon="arrow_left",
        color=WHITE,
        outlines=outline(1.1, y0, 2.9, y1),
        note=f"points at the {k} socket",
    )
say(
    "OFF/ON",
    322.2,
    202.7,
    324.4,
    209.7,
    turn=-90,
    note="read from the right end; OFF lies toward the player. The renders print ON/OFF, a real photo agrees with the drawing",
)
say(
    "POWER",
    322.3,
    186.0,
    324.6,
    192.8,
    turn=-90,
    note="read from the right end, beside the DC socket. On the manual drawing and on used units 1 and 3; the maker's photos show an early unit without it",
)
P.print(
    "printed_icon",
    TP.box(320.4, 173.1, 324.4, 178.8).rect,
    "TOP",
    icon="half sun with rays (party light)",
    color=WHITE,
    outlines=outline(320.4, 173.1, 324.4, 178.8),
    note="bar, half ring and five short rays",
)
# walls
P.brand([127.9, 19.7, 204.1, 33.2], "FRONT", "maker word on the front wall, white or silver", face="front")
P.brand([233.3, 18.5, 284.2, 27.7], "REAR", "maker word on the rear wall", face="rear")
P.brand([41.6, 15.4, 80.5, 27.2], "REAR", "model name with a small red pattern on the rear wall", face="rear")

# underside: the printing of both labels, with its places on the unit
line = lambda text, x0, x1, y0, h, note=None: dict(
    kind="printed_text",
    text=text,
    x0=x0,
    x1=x1,
    y0=y0,
    y1=round(y0 + h, 2),
    size_mm=h,
    color=WHITE,
    **({"note": note} if note else {}),
)
blank = lambda what, x0, x1, y0, y1: dict(kind="brand_mark", what=what, x0=x0, x1=x1, y0=y0, y1=y1, note="leave blank")
P.extra["bottom_panel"] = dict(
    reads="Seen from below with the rear edge of the unit on top x runs to the left. x0 = middle of the first letter's outer edge, x1 = end of the last letter, y0 = top of the capitals (nearer the rear), y1 = their foot; all in unit coordinates, mm.",
    c="photo",
    src="PH_LABEL+PH_LABEL3+PH_UNDER",
    tol_mm=0.4,
    rating_label=dict(
        rect=[LX0, LY0, LX1, LY1],
        z=11.2,
        colour="#101011",
        font="plain sans serif capitals, bold (Helvetica Bold kind)",
        prints=[
            blank("maker word", 188.4, 160.8, 170.0, 175.0),
            blank("model name with a pattern of small squares", 156.7, 141.5, 170.3, 175.0),
            dict(kind="printed_line", x0=188.7, x1=137.4, y0=176.15, y1=176.65, line_mm=0.5, color=WHITE),
            line("THIS DEVICE COMPLIES WITH PART 15 OF THE FCC RULES. OPERATION", 188.6, 141.2, 178.5, 1.21),
            line("IS SUBJECT TO THE FOLLOWING TWO CONDITIONS: (1)THIS DEVICE MAY", 188.6, 140.4, 179.96, 1.21),
            line("NOT CAUSE HARMFUL INTERFERENCE,AND (2) THIS DEVICE MUST", 188.6, 144.5, 181.38, 1.21),
            line("ACCEPT ANY INTERFERENCE RECEIVED, INCLUDING INTERFERENCE THAT", 188.6, 138.6, 182.71, 1.21),
            line("MAY CAUSE UNDESIRED OPERATION.   CAN ICES-003(B) / NMB-003(B)", 188.6, 140.7, 184.12, 1.21),
            dict(kind="approval_mark", what="CE mark", x0=188.1, x1=179.7, y0=188.0, y1=194.0, color=WHITE),
            dict(
                kind="approval_mark",
                what="RCM mark: tick in a triangle with round corners",
                x0=177.4,
                x1=168.5,
                y0=187.3,
                y1=193.8,
                color=WHITE,
            ),
            dict(
                kind="approval_mark",
                what="crossed-out bin with a bar under it (bar y 192.4 to 193.75)",
                x0=166.0,
                x1=161.0,
                y0=186.7,
                y1=193.75,
                color=WHITE,
            ),
            dict(kind="approval_mark", what="UKCA mark, UK over CA", x0=158.9, x1=152.3, y0=187.25, y1=193.75, color=WHITE),
            line("INPUT: 12VDC, 1.5A", 150.5, 139.0, 189.0, 1.21),
            line("MADE IN CHINA", 150.6, 141.0, 190.6, 1.21),
            blank("two address lines of the maker (they differ between units)", 188.4, 141.2, 194.7, 198.5),
        ],
    ),
    serial_label=dict(
        rect=[SX0, SY0, SX1, SY1],
        z=11.2,
        colour="#f2f2f0",
        prints=[
            dict(
                kind="bar_code",
                what="upright black bars, Code 128 look; draw made-up bars",
                x0=185.5,
                x1=140.4,
                y0=218.0,
                y1=225.8,
                color="#111111",
            ),
            dict(
                kind="printed_text",
                text="(21)N00000000000000",
                x0=176.4,
                x1=149.4,
                y0=227.0,
                y1=228.85,
                size_mm=1.85,
                color="#111111",
                note="made-up number of the same length: every unit has its own",
            ),
        ],
    ),
)

# ---- 8. PROOF AND WORDS --------------------------------------------------------------------------------------------------
P.gaps = [
    "inside: no teardown, service manual, exploded view, spare part or FCC photo was found (searched: maker, shops, reviews, 20 shops and archives of fetch.py search, used listings, fccid.io), so boards, drivers, wall thickness and the way the light balls are held are unknown.",
    "case_screw: sixteen round wells are seen from below on two used units (four of them close up on two more), never a screw: the wells are deeper than the light reaches. The screw and its depth are estimates.",
    "ball_led: hidden behind the ball; its place is measured from three bright points, its size is that of a common RGB lamp.",
    "Pictures: two pages refused the tool and were left alone (a shop page, http 403; the quick-start pdf on the Serato site, http 403).",
    "Production units and the maker's own photos differ in one word: POWER beside the DC socket is on the manual drawing and on used units 1 and 3, not on the maker's photos (an early unit). The packet has it.",
    "The real units differ from the manual drawing and the renders. The packet follows the real units: place of the deck number frames, white ring and word round BROWSE, ring round FILTER, the row MIN LEVEL MAX, size of the pitch caps, height of the channel caps, which grille holes are open, black jacks.",
    "Channel and crossfader cap: one piece. Its top stands 16.7 to 17.65 mm above the panel on four photos of real units (mean 17.0), 16.1 in the side drawing, about 15.4 on the renders; the caps are push fits, so 0.4 mm of play is real.",
    "Pitch cap: 16.4 x 17.3 x 12.5 mm on three real photos (12.0 high on a fourth), 15.3 x 16.2 x 11.7 in the drawings, 10.8 to 11.3 high on the renders.",
    "Keys: 2.0 mm high in both side drawings; 2.0 to 2.2 on three large real photos, 2.3 on a small photo of the left end.",
    "Jog rim: the manual drawing looks as if the rim had scoops. The drawings from above and from the side only agree when the 23 shapes stand out by 1.8 mm, and the real photos show them standing out. The Party Mix II and the first Party Mix have the same wheel.",
    "Spare parts: instrumentalparts.com lists eight spare parts of the sister unit Party Mix (fader knobs 54120003-N and 20120017-N, rotary knobs 20210165-N and 20210166-N, rotary potentiometers 15010518-N and 15010519-N, slide potentiometers 15020027-N crossfader and 15020028-N channel and pitch), without any picture and without saying which knob is which, so none of the numbers is tied to a piece here.",
    "The straight front render leaves out the two tall bosses under the front and the deep rear part; the side renders, the real side photo and three photos from below show them. The manual's side drawings are cut off above the deep rear part: it is measured on the side renders and proved on the photo from below.",
    "The words at the power switch read OFF/ON on the drawing and on every real photo, ON/OFF on the renders.",
    "Underside: the photo was taken at an angle of 37 degrees with a phone (0.3 mm per pixel), so places there are good to 0.4 mm; the depth of the two label fields (0.3 mm) is an estimate.",
    "Accessories in the box (black plug-in adapter 12 V, 1.5 A and a USB cable) are pictured but not measured: they are not part of the unit.",
    "Estimates with no picture to check them: wall and plate thickness, depth of the jog well, depth of the screw wells, travel of the keys, everything in the solids that lies below the top face or behind a wall (it only keeps gaps from showing).",
]
P.brief = dict(
    summary="Small black two-deck controller with a speaker in each rear corner and three clear light balls in its rear wall. Red, green and blue lit keys with black printed tops, black jog wheels with 23 raised egg-shaped grips round the rim, a silver ring and a printed centre, plain black fluted knobs.",
    start_from="The Mixtrack Pro FX build: same maker, same family of jog wheel (jog_scalloped_print), same way of making the lit keys. The two smaller siblings (Party Mix II and the first Party Mix) use the same deck and mixer moulding: build deck and mixer as one group, the speaker block and the light balls as two more.",
    new_shapes=[
        "Speaker grille plate: 129 staggered columns of 2.0 mm holes over the whole width; only 236 holes over each speaker go through (a rounded hexagon), all others are 0.45 mm deep dimples with a rounded mouth.",
        "Jog rim: a hollow side with 23 raised grips in the shape of an egg, broad end down. The engine calls this look scalloped; the grips stand out, they are not scoops.",
        "Light ball: smooth clear dome with a 12-fold faceted inner skin (corner rings in the piece light_ball), one RGB lamp on its axis.",
        "Case with a hollow curve cut away under both ends, a deep rear part and two tall bosses for the front feet; sixteen deep screw wells, a black rating label and a white serial label on the underside.",
        "Knobs with a dished top and a pointer that climbs over the rim.",
        "Lettering, three styles. Narrow bold: plain capitals about half as wide as high, stroke 0.19 of the height (all labels, SYNC, CUE; a free font such as Roboto Condensed Bold, fitted to each box, comes close). Wide bold: the numbers on pads, LOAD keys and deck frames, stroke 0.24 of the height (Helvetica Bold kind). Narrow light: only PARTY DJ CONTROLLER, straight-sided letters 3.85 mm high with a 0.33 mm stroke.",
        "Small marks (play/pause, four squares, headphones, half sun): their outlines in mm are in dossier.json, field outlines of each printed_icon.",
        "Fader cap with an open slot in both ends of the top that runs down the end faces, white inside.",
    ],
)
P.play = [
    "Top 1 BROWSE: turn to move through the library, push to open. Top 2 LOAD 1 / 2: put the chosen track on deck 1 or 2.",
    "Top 3 MAIN: main level. Top 4 HEADPHONE: headphone level.",
    "Top 5 LEVEL, 6 TREBLE, 7 BASS, 8 FILTER: gain, two-band EQ and filter of each channel.",
    "Top 9: channel volume. Top 10: crossfader between deck 1 and deck 2. Top 11 headphones key: sends the channel to the headphones.",
    "Top 12: jog wheel, touch the top to scratch, turn the rim to nudge. Top 13: pitch fader, speed of the track.",
    "Top 14 SYNC, 15 CUE, 16 PLAY/PAUSE. Top 17: four pads per deck. Top 18 PAD MODE steps through hot cue, loop, sample and effect; the four lamps (19) show which one.",
    "Top 20: speakers. Left 4 switches them on or off; left 1 USB, 2 main out, 3 headphones.",
    "Right 1: power switch. Right 2: power input. Right 3: party light mode. Rear: the three party lights.",
]
P.flat_file(
    "FLAT",
    "work/flat.json",
    note="The others are tall pieces: this picture is taken from close by, so knob, jog and cap tops lean outwards by up to 1.5 mm, and the search caught the top or a shadow instead of the foot. By eye at three times zoom every foot, opening and word sits on its edge.",
)
HOW = "fitted to the drawn edges themselves (slots, scale lines, grooves, seams and lower case edge); tested on marks set by hand that the fit did not use"
for k, f, n in (
    ("HERO", "hero", "Render, three-quarter view"),
    ("PH_TOP", "ph_top", "Real photo from above"),
    ("PH_DECK", "ph_deck", "Real photo of the right deck"),
    ("PH_SIDE", "ph_side", "Real photo of the right side"),
    ("PH_REAR", "ph_rear", "Real photo of the rear corner"),
):
    P.camera_file(
        k,
        f"work/cam-{f}.json",
        name=n,
        note=(
            HOW
            if k != "PH_REAR"
            else "solved from 9 points and 16 line marks set by hand; tested on edge points of the drawing that the solve did not use"
        ),
    )
BIG = "fitted to the drawn edges and to every second corner of the key fields; tested on the other corners"
P.camera_file("PH_LEFT", "work/cam-ph_left.json", name="Real photo of the left wall", note=BIG)
P.camera_file("PH_FRONT", "work/cam-ph_front.json", name="Real photo of the front with all caps", note=BIG)
P.camera_file("PH_MIX", "work/cam-ph_mix.json", name="Real photo of the mixer knobs", note=BIG + "; the fit also uses knob tops")
P.camera_file(
    "PH_GRILLE",
    "work/cam-ph_grille.json",
    name="Real photo of the speaker grille",
    note="solved from 987 numbered holes of the grille; tested on 915 points of the grooves it did not use",
)
P.camera_file(
    "PH_UNDER",
    "work/cam-ph_under.json",
    name="Real photo of the whole underside",
    note="fitted to the drawn edges of the bottom case and the screw wells; solved once more without the two middle rows, it met those eight wells within 0.26 mm",
)
P.camera(
    "FRONT",
    {
        (0.15, 247.1, 38.75): (398.7, 916.0),
        (325.35, 247.1, 38.75): (2597.0, 916.2),
        (120.77, 249.0, 46.4): (1210.5, 864.5),
        (204.76, 249.0, 46.4): (1782.0, 864.5),
        (162.76, 249.0, 11.1): (1497.4, 1103.2),
        (162.76, 245.3, 62.4): (1497.3, 758.2),
        (133.71, 156.5, 66.48): (1332.0, 765.3),
        (191.73, 156.5, 66.48): (1663.5, 764.9),
        (93.2, 216.6, 58.0): (1053.5, 802.0),
        (107.2, 214.4, 58.0): (1143.5, 802.0),
        (298.2, 214.4, 58.0): (2356.5, 802.0),
        (312.2, 216.6, 58.0): (2448.0, 802.5),
        (124.05, 198.0, 61.6): (1259.3, 777.0),
        (201.45, 198.0, 61.6): (1735.0, 777.0),
    },
    test=("x120.77 y249 z46.4", "x191.73 y156.5 z66.48", "x93.2 y216.6 z58", "x298.2 y214.4 z58"),
    name="Render, straight front",
    note="marks set by hand at seam ends, groove ends, knob tops and cap corners; tested on one groove end, one knob top and a corner of both pitch caps",
    overlay=False,
)
P.camera(
    "REAR",
    {
        (325.35, 2.1, 38.75): (401.3, 890.2),
        (0.15, 2.1, 38.75): (2593.4, 890.2),
        (191.73, 73.2, 66.4): (1325.4, 734.6),
        (133.71, 73.2, 66.4): (1668.5, 734.5),
        (170.05, 80.07, 65.9): (1456.4, 737.0),
        (155.45, 80.07, 65.9): (1539.0, 737.0),
        (162.75, 73.5, 66.48): (1497.6, 732.5),
        (162.75, 0.3, 3.95): (1497.5, 1121.8),
        (194.78, 3.66, 32.88): (1284.4, 929.4),
        (130.71, 3.66, 32.88): (1713.0, 931.3),
        (325.2, 2.1, 46.3): (401.5, 838.5),
        (0.3, 2.1, 46.3): (2593.2, 838.5),
    },
    test=("x194.78 y3.66 z32.88", "x130.71 y3.66 z32.88"),
    name="Render, straight rear",
    note="marks set by hand at seam ends, top corners, knob tops and lower edge; tested on two ball centres",
    overlay=False,
)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
