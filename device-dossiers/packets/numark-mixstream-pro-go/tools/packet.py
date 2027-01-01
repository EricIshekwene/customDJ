"""Numark Mixstream Pro Go packet.  Run:  python3 packet.py [out folder]   (needs the private raw folder; see sources.json)

The battery model of the family. It has the case, the layout, the keys, knobs, jogs and sockets of the Mixstream Pro (one common user
guide, v5.0.0, with one drawing for all; checked on this unit's own pictures). Its own are: metallic dark grey instead of black, black
keys with blue, green and warm white lamps, black FX levers, blue meters, the CHARGING lamp, 19 V input and the printed names."""

import copy, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID, MODEL = "numark-mixstream-pro-go", "Mixstream Pro Go"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ==== FINISH: every colour of the unit in one place (hex read off pictures) =================================================
FINISH = dict(
    case="#55565a",  # metallic dark grey with a fine sparkle, the same on top, walls and ends
    plate="#5a5b5e",  # mixer plate: the same grey, brushed left to right
    grille="#47484b",  # perforated sheet, dark grey metallic
    glass="#08090a",  # gloss black border round the screen
    foot="#0d0d0e",
    knob="#1a1b1d",  # corner, LEVEL, BROWSE and FILTER knobs
    knob_eq="#76787c",  # TREBLE, MID, BASS
    pointer="#f2f2f2",
    dark_key="#141416",  # BACK, VIEW, LOAD, PITCH BEND, LIGHTING, control centre
    gloss_key="#0c0c0e",  # SYNC, CUE, PLAY (real units; the maker's renders show brushed metal)
    silver_key="#b9b9bc",  # SHIFT
    key_top="#19191b",  # pads, mode, FX, SCRATCH and headphone keys
    pad_line="#8f9aa5",  # frame line of a pad with the lamp off
    blue="#35b4ff",
    green="#2be05a",
    warm="#fff3cf",
    white="#f4f5f6",
    red="#e0202a",
    meter="#2f9dff",
    jog_rim="#141516",
    jog_plate="#0b0b0d",
    jog_edge="#d2d3d5",
    lever="#0e0e10",
    cap="#141517",
    nickel="#b9b7b0",
    gold="#c9a24a",
    steel="#8e9094",
    print="#eceded",
    print_red="#d2232e",
)
C = FINISH

# ==== NAMES: printed names that differ between the family members ===========================================================
NAMES = dict(top="MIXSTREAM PRO GO", rear="MIXSTREAM PRO GO")

# ---- sources -------------------------------------------------------------------------------------------------------------
G21, G50 = (
    "manual/Mixstream_Pro_-_User_Guide_-_v2.1.0.pdf",
    "manual/Mixstream_Pro_Mixstream_Pro_Mixstream_Pro_Go_-_User_Guide_-_v5.0.0.pdf",
)
P.source(
    "U7",
    G21,
    page=7,
    title="User guide v2.1.0 of the Mixstream Pro (same case and layout) p.7: line drawing of the top with every edge",
    tag="drw",
    tol=0.15,
)
P.source(
    "V7",
    G50,
    page=7,
    title="User guide v5.0.0 (Mixstream Pro, Pro+ and Pro Go) p.7: left deck with all printed words",
    tag="drw",
    tol=0.15,
)
P.source(
    "V6",
    G50,
    page=6,
    title="User guide v5.0.0 (Mixstream Pro, Pro+ and Pro Go) p.6: whole top with all printed words",
    tag="drw",
    tol=0.15,
)
P.source(
    "G9f", G50, page=9, title="User guide v5.0.0 (Mixstream Pro, Pro+ and Pro Go) p.9: front view drawing", tag="drw", tol=0.2
)
P.source(
    "S9r",
    G50,
    page=9,
    title="User guide v5.0.0 (Mixstream Pro, Pro+ and Pro Go) p.9: rear view drawing; it shows the Pro Go with its CHARGING lamp",
    tag="drw",
    tol=0.15,
)
P.source("SPEC", G50, page=43, title="User guide v5.0.0 p.43: size, weight, power, display, radio")
P.source("SPEC1", G50, page=42, title="User guide v5.0.0 p.42: audio and file formats")
P.source("V8", G50, page=8, title="User guide v5.0.0 p.8: what the deck controls do")
P.source("V9", G50, page=9, title="User guide v5.0.0 p.9: what the front and rear parts are; lamp 10 exists on the Pro Go only")
for key, f, t in (
    ("TOP", "shopify_Mixstream-Pro-Go-Top-Ortho-High-Res.jpg", "Maker picture, straight-on top view, 2000 px"),
    ("TOPWEB", "numark_Mixstream-Pro-Go-Top-Ortho-Web.jpg", "Maker picture, straight-on top view, 1200 px"),
    ("TOPS", "sera_top-down-flat-xl.jpg", "Straight-on top view, 1800 px (Serato hardware page)"),
    ("TOPB", "co_Mixstream-Pro-Go-Top-e1683316883947.png", "Maker picture, straight-on top view on black, 2275 px"),
    ("HERO", "sera_hero-xl.jpg", "Straight top view on a dark ground, 1800 px (Serato hardware page)"),
    ("CDECK", "co_Mixstream-Pro-Go-deck.jpg", "Maker picture: left deck from above"),
    ("CMIX", "co_Mixstream-Pro-Go-mixer.jpg", "Maker picture: mixer from above"),
    ("CSCREEN", "co_Mixstream-Pro-Go-screen.jpg", "Maker picture: touch glass from above"),
    ("ANGLE", "djkit_Mixstream_Pro_Go_Right_Angle.jpg", "Maker picture, three-quarter view from the front right, 2000 px"),
    ("ANGLEL", "numark_Mixstream-Pro-Go-Left-Angle-Web.jpg", "Maker picture, three-quarter view from the front left, 1200 px"),
    ("ANGLES", "sera_top-left-angle-xl.jpg", "Three-quarter view from the front left, 1800 px (Serato hardware page)"),
    ("ANGLEW", "numark_Mixstream-Pro-Go-Right-Angle-Web.jpg", "Maker picture, three-quarter view from the front right, 1200 px"),
    (
        "CSPK",
        "co_Mixstream_Pro_Go_Speaker-2048x1249.jpg",
        "Maker picture: left grille, left deck and lower left corner close up, 2048 px",
    ),
    ("FRONT", "djkit_Mixstream-Pro-Go-Front-High-Res.jpg", "Maker picture, straight front view, 2000 px"),
    ("REAR", "djkit_Mixstream-Pro-Go-Back-High-Res.jpg", "Maker picture, straight rear view, 2000 px"),
    ("SFRONT", "sera_front-xl.jpg", "Front view, 1800 px (Serato hardware page)"),
    ("SREAR", "sera_back-xl.jpg", "Rear view, 1800 px (Serato hardware page)"),
    ("CREAR", "co_Mixstream-Pro-Go-Rear-I_O.jpg", "Maker picture: rear sockets with the CHARGING lamp lit"),
    (
        "BEACH",
        "co_MixstreamProGo-Beach-Amazon-Screen-2048x1365.jpg",
        "Maker photo of a real Pro Go in daylight: screen, mixer, both FILTER knobs, levers, 2048 px",
    ),
    (
        "DSCREEN",
        "delamar_numark_mixstream_pro_go_test_05.jpg",
        "Maker photo of a real Pro Go: touch glass and FILTER knobs, 1920 px",
    ),
    ("DBACK", "delamar_numark_mixstream_pro_go_test_06.jpg", "Maker photo of a real Pro Go from behind and above, 1920 px"),
    (
        "DBLUE",
        "delamar_numark_mixstream_pro_go_test_07.jpg",
        "Maker photo of a real Pro Go: right deck and right end in blue light, 1920 px",
    ),
    ("DCHARGE", "digitaldjtips_charging.jpg", "Real Pro Go (test page): rear wall with sockets and CHARGING lamp"),
    ("DSPK", "digitaldjtips_speakers.jpg", "Real Pro Go (test page) straight from above: keys lit and unlit"),
    ("MTOP", "marktplaats_56b4d7a1-0943-4bae-beb0-d6cf34a4241d.jpg", "Used Pro Go straight from above, all lamps off"),
    (
        "MDECK",
        "marktplaats_d23ac9d3-46e2-4bb6-a0e0-1d1790b680ec.jpg",
        "Used Pro Go: left deck, mixer and grille close up, running",
    ),
    ("MREAR", "marktplaats_1a87be3c-1375-44e9-ada6-a610551e4566.jpg", "Used Pro Go: rear wall and lettering"),
    ("MANGLE", "marktplaats_4abab5a6-994a-4c62-87a5-095ba0783259.jpg", "Used Pro Go from the front left, running"),
):
    P.source(key, f, title=t)
# The Mixstream Pro and the Pro+ have the same case and the same pieces: their studio photos and close-ups are used for shapes that no
# picture of the Pro Go shows as well (underside, ends, speakers, knob flutes, hole pattern). Colours never come from them.
for k, u, t in (
    (
        "EXPL",
        "https://cdn.inmusicbrands.com/Numark/SZJEFZNJGHJQ/4-Mixstream-Pro-Angle-Left-Exploded-3-HiRes.jpg",
        "Maker picture, grilles and speakers lifted out, 2000 px",
    ),
    (
        "EXPL2",
        "https://www.numark.com/images/product_large/3-Mixstream-Pro-Angle-Left-Exploded-2-Web.jpg",
        "Maker picture, exploded speakers and grilles, 1200 px",
    ),
    (
        "SPKBAN",
        "https://cdn.inmusicbrands.com/Numark/SZJEFZNJGHJQ/3-Features-Banner-Speaker.jpg",
        "Maker banner: grille and speaker close up",
    ),
    (
        "TOUCHBAN",
        "https://cdn.inmusicbrands.com/Numark/SZJEFZNJGHJQ/4-Features-Banner-Touchscreen.jpg",
        "Maker banner: screen close up",
    ),
    (
        "LEFT",
        "https://cf1.zzounds.com/media/productmedia/Mixstream_Left_High_Res_840530-d8a5a29321bfa7d78c4364c5b8cb06cb.jpg",
        "Maker picture, left end straight on, 2887 px",
    ),
    (
        "RIGHT",
        "https://cf1.zzounds.com/media/productmedia/Mixstream_Right_High_Res_840528-5d0e5ad53de6091296d290f16a7871f5.jpg",
        "Maker picture, right end straight on, 2784 px",
    ),
    (
        "B08",
        "https://cdn-image.bonedo.de/wp-media-folder-bonedo/2021/11/08_NUMARK_MIXSTREAM_PRO.jpg",
        "Real Mixstream Pro (2021), Bonedo test: front and lower half from above, light off, 2032 px",
    ),
    (
        "B09",
        "https://cdn-image.bonedo.de/wp-media-folder-bonedo/2021/11/09_NUMARK_MIXSTREAM_PRO.jpg",
        "Real Mixstream Pro (2021), Bonedo test: mixer close up, light off, 2032 px",
    ),
    (
        "B10",
        "https://cdn-image.bonedo.de/wp-media-folder-bonedo/2021/11/10_NUMARK_MIXSTREAM_PRO.jpg",
        "Real Mixstream Pro (2021), Bonedo test: left deck close up, light off, 2032 px",
    ),
    (
        "B11",
        "https://cdn-image.bonedo.de/wp-media-folder-bonedo/2021/11/11_NUMARK_MIXSTREAM_PRO.jpg",
        "Real Mixstream Pro (2021), Bonedo test: FILTER knob and LIGHTING key close up, 2032 px",
    ),
    (
        "B14",
        "https://cdn-image.bonedo.de/wp-media-folder-bonedo/2021/11/14_NUMARK_MIXSTREAM_PRO.jpg",
        "Real Mixstream Pro (2021), Bonedo test: right deck and right grille, light off, 2032 px",
    ),
    (
        "B17",
        "https://cdn-image.bonedo.de/wp-media-folder-bonedo/2021/11/17_NUMARK_MIXSTREAM_PRO.jpg",
        "Real Mixstream Pro (2021), Bonedo test: whole unit from behind, 2032 px",
    ),
    (
        "B18",
        "https://cdn-image.bonedo.de/wp-media-folder-bonedo/2021/11/18_NUMARK_MIXSTREAM_PRO.jpg",
        "Real Mixstream Pro (2021), Bonedo test: all rear sockets close up, 2032 px",
    ),
    (
        "T_REAR",
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17970122.jpg",
        "Thomann studio photo of the Pro+ (same case), rear straight on, 3000 px",
    ),
    (
        "T_FRONT",
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17970123.jpg",
        "Thomann studio photo of the Pro+ (same case), front straight on, 3000 px",
    ),
    (
        "T_BOTTOM",
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17970132.jpg",
        "Thomann studio photo of the Pro+ (same case), underside straight on, 3000 px",
    ),
    (
        "T_TOP",
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17970142.jpg",
        "Thomann studio photo of the Pro+ (same case), top straight on, 3000 px",
    ),
    (
        "T_DECK",
        "https://images.static-thomann.de/pics/bdb/_55/559714/17970172_800.jpg",
        "Thomann studio photo of the Pro+: left deck, mixer and grille close up",
    ),
    (
        "T_MIX",
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17970177.jpg",
        "Thomann studio photo of the Pro+: mixer and front close up",
    ),
    (
        "T_DECKR",
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17970182.jpg",
        "Thomann studio photo of the Pro+: right deck close up",
    ),
    (
        "T_MID",
        "https://images.static-thomann.de/pics/bdb/_55/559714/17970183_800.jpg",
        "Thomann studio photo of the Pro+: screen and mixer close up",
    ),
    (
        "T_LOW",
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17970146.jpg",
        "Thomann studio photo of the Pro+: from behind left, left end with the hand grip",
    ),
    (
        "T_BACK",
        "https://images.static-thomann.de/pics/bdb/_55/559714/17970152_800.jpg",
        "Thomann studio photo of the Pro+: from above and behind",
    ),
    (
        "GA",
        "https://cf1.zzounds.com/media/productmedia/mixstream-pro_detail-04_streaming_media_840518-4e9edccadf9dd05dcfab895de41129ac.jpg",
        "Maker photo of a real unit (2021), from the front left: left deck, grille, mixer, 3000 px",
    ),
    (
        "GB",
        "https://cf1.zzounds.com/media/productmedia/mixstream-pro_detail-06_platter_media_840520-3a84f0663ff2a3d457aaaa2ab6ce17ff.jpg",
        "Maker photo of a real unit (2021), from the front right: screen, mixer, right FILTER knob, MIC knob, right grille, 3000 px",
    ),
    (
        "GC",
        "https://cf1.zzounds.com/media/productmedia/mixstream-pro_detail-02_touchscreen_media_840516-dbc7d5169635351cdae1d4e6e51ee291.jpg",
        "Maker photo of a real unit (2021) from straight above: screen, mixer, half of both decks, 3000 px",
    ),
    (
        "GD",
        "https://cf1.zzounds.com/media/productmedia/mixstream-pro_lifestyle-03_media_840524-e825c6e10e49a78b45f253bcbfe745f6.jpg",
        "Maker photo of a real unit (2021), low from the front left: right deck, mixer, front, 3000 px",
    ),
    (
        "GE",
        "https://cf1.zzounds.com/media/productmedia/mixstream-pro_lifestyle-05_media_840526-c221f849418203778cc47d4534b58a9e.jpg",
        "Maker photo of a real unit (2021) from straight above, nothing in the way: screen, mixer, half of both decks, 3000 px",
    ),
    (
        "GS",
        "https://cf1.zzounds.com/media/productmedia/mixstream-pro_detail-05-Speaker_media_840519-358eec01f1a7ee6c260a48e382ae675e.jpg",
        "Maker photo of a real unit (2021): right deck, pads and right grille with the round speaker behind it, 3000 px",
    ),
    (
        "GP",
        "https://cf1.zzounds.com/media/productmedia/mixstream-pro_detail-08_pads_media_840522-03eaadd20dbfc77ef8daabba0c2ceb07.jpg",
        "Maker photo of a real unit (2021), low from the front left: right deck, mixer knobs and caps, 3000 px",
    ),
    (
        "GT",
        "https://cf1.zzounds.com/media/productmedia/mixstream-pro_detail-07_toggle_media_840521-92bb658a538214ee53f01e7a802c8a5c.jpg",
        "Maker photo of a real unit (2021): left jog, screen and mixer close up, 3000 px",
    ),
    (
        "GF",
        "https://djtechtools.com/wp-content/uploads/2021/10/mixstream-pro_lifestyle-05-scaled.jpg",
        "Maker photo of a real unit (2021) from straight above: the whole top with both grilles, running, 2560 px",
    ),
    (
        "GH",
        "https://cdn.digitaldjtips.com/app/uploads/2023/12/08011350/speaker.jpg",
        "Maker photo of a real unit (2021): right grille close up, every hole visible, round speaker behind it, 1208 px",
    ),
    (
        "GR",
        "https://cf1.zzounds.com/media/productmedia/mixstream-pro_detail-01_back_media_840515-b6d95153730253583d70f2b73c1825b7.jpg",
        "Maker photo of a real unit (2021): all rear sockets close up, power lead plugged in and clamped, 3000 px",
    ),
    (
        "TEAR",
        "https://i.ytimg.com/vi/vZPtAi44wR8/maxresdefault.jpg",
        "Real Mixstream Pro (2021) opened from below, picture of a repair video: boards, speaker box, jog from below, 1280 px",
    ),
    (
        "R_REAR1",
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/16863455.jpg",
        "Real Mixstream Pro (2021) in a case: sockets, screen and left deck from behind",
    ),
    (
        "R_REAR2",
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/16863456.jpg",
        "Real Mixstream Pro (2021) in a case: right deck and rear lettering from behind",
    ),
    (
        "R_END",
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/16863510.jpg",
        "Real Mixstream Pro (2021) in a case: right end, keys and jogs from the side",
    ),
    (
        "D_END",
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/16975815.jpg",
        "Real Mixstream Pro (2021) under a dust cover: left end straight on, with the hand grip, 3000 px",
    ),
    (
        "D_FRONT",
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/16975827.jpg",
        "Real Mixstream Pro (2021) under a dust cover: front straight on, 3000 px",
    ),
    (
        "D_REAR",
        "https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/16975816.jpg",
        "Real Mixstream Pro (2021) under a dust cover: rear straight on, 3000 px",
    ),
    (
        "P_FRONT",
        "https://cdn.inmusicbrands.com/Numark/SZJEFZNJGHJQ/5-Mixstream-Pro-Side-Front-HiRes.jpg",
        "Maker picture, straight front view, 2000 px",
    ),
):
    P.source(k, url=u, title="Sister unit in the same case (Mixstream Pro or Pro+): " + t, kind="photo")
P.source(
    "SPARES",
    url="https://instrumentalparts.com/shop-by-brand/numark-spare-parts/numark-mixstream-pro-spare-parts/",
    title="Spare parts list for the Mixstream Pro, sister unit (jog plate, touchscreen, boards)",
    kind="page",
)
P.source(
    "REV_RC",
    url="https://www.recordcase.de/numark-mixstream-pro-im-test",
    title="Recordcase test of the Mixstream Pro (German): the case is hard plastic, two drivers on each side",
    kind="page",
)
P.source(
    "REV_PM",
    url="https://promobile.org.uk/issues/reviews/165/REVIEWED-Numark-Mixstream-PRO",
    title="Pro Mobile review of the Mixstream Pro: metal speaker grilles on the front, four small speakers",
    kind="page",
)
T, F, R = P.drawing("work/top.json", "U7"), P.drawing("work/front.json", "G9f"), P.drawing("work/rear5.json", "S9r")
L7, A6 = P.drawing("work/print_deck.json", "V7"), P.drawing("work/print_all.json", "V6")


# ---- small helpers -------------------------------------------------------------------------------------------------------
class Box:
    """a rectangle read off a drawing (U7 unless said otherwise): x, y, w, d with source and tolerance"""

    def __init__(s, x0, x1, y0, y1, what, src="U7", tol=0.15, tag=drw):
        n = lambda v, t: tag(v, src, f"{what}, {t}", tol)
        s.x, s.y = n((x0 + x1) / 2, f"x {x0:g} to {x1:g}"), n((y0 + y1) / 2, f"y {y0:g} to {y1:g}")
        s.w, s.d = n(x1 - x0, f"x {x0:g} to {x1:g}"), n(y1 - y0, f"y {y0:g} to {y1:g}")
        s.rect = [x0, y0, x1, y1]


top = lambda v, how, tol=0.15: drw(v, "U7", how, tol)
fr = lambda v, how, tol=0.2: drw(v, "G9f", how, tol)
rr = lambda v, how, tol=0.2: drw(v, "S9r", how, tol)
pic = lambda v, src, how, tol=0.3: photo(v, src, how, tol)
DX = top(369.49, "right deck minus left deck, measured on the jogs, keys and pads", 0.1)  # every deck piece repeats at this step
dx_ = float(DX)
# all four walls lean in by 1.5 degrees; the front and rear edge above them is a quarter circle of 2.45 mm
LEAN = 0.0262
behind = lambda z: round(LEAN * (float(z) - 2.03), 2)  # how far a wall lies inside its lowest edge at the height z above the desk
arc = lambda y2, s=1, r=2.45, h=52.05: [
    [round(y2 + s * r * math.cos(math.radians(t)), 2), round(h + r * math.sin(math.radians(t)), 2)]
    for t in (1.5, 19.2, 36.9, 54.6, 72.3, 90)
]  # from the wall up to the flat top


def twin(old, new, name, **changes):
    """a piece that differs from another one only by what is given"""
    P.parts[new] = dict(copy.deepcopy(P.parts[old]), id=new, name=name, **changes)


# ---- body ----------------------------------------------------------------------------------------------------------------
W, D, H, FOOT = (
    pub(566, "SPEC"),
    top(283.86, "case outline, y 0 to 283.86", 0.2),
    fr(56.53, "top face above the desk"),
    fr(2.03, "outer feet"),
)
P.identity = dict(
    brand="Numark",
    model=MODEL,
    maker="Numark (inMusic Brands)",
    category="all-in-one",
    decks=2,
    mixer_channels=2,
    year_released=photo(2023, "TOPB", "the name of the picture carries a time stamp of 5 May 2023", 1),
    status="sold by shops in 2023 and later",
    naming='Show as "in the style of a standalone 2-channel DJ system"; never as the maker\'s product.',
    colours=["metallic dark grey"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(2.0, "corner of the case outline", 0.3),
    published=dict(
        width_mm=pub(566, "SPEC"),
        depth_mm=pub(284, "SPEC"),
        height_mm=pub(74, "SPEC", "desk to the knob pointers"),
        weight_kg=pub(3.68, "SPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=fr(73.63, "top of the knob pointers"),
        top_edge_radius_mm=top(
            2.45, "front and rear: the flat top begins at y 3.78 and ends at 279.98, the walls end at 1.33 and 282.48", 0.3
        ),
        wall_lean_deg=top(
            1.5,
            "all four walls lean in on their way up: rear y 0 to 1.33, front 283.86 to 282.48, ends x 0 to 0.98; the real rear photo gives 1.55 at the ends",
            0.15,
        ),
        wall_lean_note="front and rear printing and the places of the sockets count on the upright plane y 0 or y 283.86; the wall itself lies (z - 2.03) x 0.0262 mm further in",
        end_cove=dict(
            top_z_mm=fr(17.1, "widest level of the ends"),
            inset_at_bottom_mm=fr(14.9, "x of the lower corner"),
            note="below z 17 both ends are cut away by a hollow curve down to x 14.9 at the bottom",
        ),
    ),
    feet=dict(
        count=6,
        size_mm=[26.0, 26.0],
        centres_mm=[[39.35, 23.6], [283.3, 23.6], [527.0, 23.6], [39.35, 257.5], [283.3, 257.5], [527.0, 257.5]],
        note="square; the two middle feet end 0.47 mm above the desk",
    ),
    engine=dict(
        body_color=C["case"],
        face_color=C["case"],
        top_color=C["case"],
        legend_color=C["print"],
        legend_dim_color="#c9cacc",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[0, 195.2], finish="metallic dark grey, fine sparkle"),
        dict(id="mixer", x=[195.2, 370.8], finish="dark grey, brushed left to right", color=C["plate"]),
        dict(id="deck_right", x=[370.8, 566], finish="metallic dark grey, fine sparkle"),
    ],
    seams=[dict(x=195.2, y0=0, y1=283.86), dict(x=370.8, y0=0, y1=283.86), dict(y=114.5, x0=195.2, x1=370.8)],
    side_insets=[
        dict(
            face=f,
            y0=pic(99.9, "LEFT+D_END", "clear opening of the hand grip", 0.3),
            y1=pic(183.9, "LEFT+D_END", "clear opening of the hand grip", 0.3),
            z0=FOOT,
            z1=pic(25.4, "LEFT", "upper edge of the opening above the desk", 0.3),
            r_top=pic(0.6, "LEFT", "rounded lip", 0.3),
            depth_mm=pic(43.3, "T_BOTTOM+LEFT", "from the end to the foot of the inner wall", 0.5),
            holds=[],
            note="hand grip, open to the side and below; the piece bottom_tray has it cut out with its slots and dots, so an engine that uses the solids of case and bottom_tray must not cut it twice",
        )
        for f in ("left", "right")
    ],
)
P.materials = [
    dict(
        part="case",
        material="hard plastic, most likely ABS",
        finish="metallic dark grey paint with a fine sparkle",
        color=C["case"],
        src="REV_RC+MDECK+BEACH",
    ),
    dict(
        part="mixer plate",
        material="brushed sheet, aluminium or brushed film (est)",
        finish="hairlines run left to right",
        color=C["plate"],
        src="BEACH+MDECK",
    ),
    dict(
        part="grilles",
        material="perforated metal, painted; steel is likely",
        finish="dark grey metallic, holes dark",
        color=C["grille"],
        src="MDECK+DSPK",
    ),
    dict(
        part="jog plate",
        material="printed sheet",
        finish="matt black with white and bare metal print",
        color=C["jog_plate"],
        src="R_REAR1",
    ),
]
P.specs = dict(
    power="DC 19 V 3.42 A, centre positive; battery inside (its place cannot be seen)",
    weight_kg=3.68,
    display="7 inch (178 mm) colour touchscreen",
    wifi="802.11 a/b/g/n/ac, 2.4 and 5 GHz",
    bluetooth="5.0",
    speakers="two drivers on each side behind the grilles",
    jog="touch sensitive, 6 inch class",
    media="SD card, 2 USB drives, USB to a computer",
)
P.io = [
    dict(panel="rear", what="XLR male, main out balanced, right and left", count=2),
    dict(panel="rear", what="RCA, main out unbalanced, pair", count=2),
    dict(panel="rear", what="SD card slot", count=1),
    dict(panel="rear", what="USB type A for drives", count=2),
    dict(panel="rear", what="USB type B to a computer", count=1),
    dict(panel="rear", what="DC power input with cable clamp", count=1),
    dict(panel="rear", what="power button", count=1),
    dict(panel="rear", what="charging lamp, red", count=1),
    dict(panel="front", what="headphones 6.35 mm and 3.5 mm", count=2),
    dict(panel="front", what="microphone 6.35 mm with level knob", count=1),
]
P.check("case depth on the top view drawing", D, 284, "SPEC", 0.5)
P.check("overall height on the front drawing, desk to knob pointer", fr(73.63, "top of the knob pointers"), 74, "SPEC", 1.0)
P.check("overall height on the rear drawing", rr(73.5, "top of the knob pointers"), 74, "SPEC", 1.0)
P.check("screen diagonal on the top view drawing", (151.48**2 + 94.96**2) ** 0.5, 178, "SPEC", 1.0)
P.check(
    "case height without feet: drawing against the straight maker picture of the front (149 px at 2.7208 px/mm)",
    54.5,
    54.76,
    "FRONT",
    0.5,
)
P.check("case height without feet: drawing against the straight rear picture (150 px at 2.7420 px/mm)", 54.5, 54.7, "REAR", 0.5)
P.check(
    "width of the top face on the drawing (x 0.98 to 565.02) against the straight top picture (1536 px at 2.7271 px/mm, scale from 16 printed words)",
    564.04,
    563.2,
    "TOP",
    0.5,
)

# ---- case pieces ---------------------------------------------------------------------------------------------------------
_L = [
    (2.49, 56.53),
    (1.7, 56.27),
    (1.11, 55.6),
    (0.98, 54.18),
    (0, 17.1),
    (0.13, 16.9),
    (0.52, 16.05),
    (1.11, 15.72),
    (4.0, 14.48),
    (6.75, 12.71),
    (9.11, 10.68),
    (11.33, 8.32),
    (13.1, 5.57),
    (14.41, 2.69),
    (14.87, 2.16),
    (15.26, 2.03),
]
OUT = [[x, z] for x, z in _L] + [[round(566 - x, 2), z] for x, z in reversed(_L)] + [[2.49, 56.53]]
P.part(
    "case",
    "Case, upper shell",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        top_edge_r=top(2.45, "front and rear edge; the end edges are smaller, 1.5 mm", 0.3),
        end_wall_bottom_z=fr(17.1, "widest level"),
        end_wall_lean=fr(1.0, "x 0 at z 17.1 to 0.98 at z 54.18; the straight end pictures show the same"),
        rear_wall_lean=top(1.33, "y 0 at the bottom to 1.33 at z 54.1", 0.15),
        front_wall_lean=top(1.38, "y 283.86 at the bottom to 282.48 at z 54.1", 0.15),
        wall_thickness=pic(
            2.45, "T_BOTTOM", "the seam of the tray runs this far in from the front and rear edge; 2.2 at the ends", 0.3
        ),
        lower_edge_r=pic(1.0, "D_FRONT", "seen from 10 degrees above, the front ends 0.9 mm higher than its lowest line", 0.5),
        corner_r=top(2.0, "corner in plan", 0.3),
        jog_recess_dia=top(160.05, "F9239", 0.15),
        jog_recess_wall_dia=top(158.55, "F9126", 0.2),
        jog_recess_depth=est(
            4.0, "the rim goes on below the panel; its foot and the floor of the recess stay in the dark on every picture", 2
        ),
        pocket_w=pic(
            176.4,
            "GA+T_MIX+T_MID",
            "one shallow bed for the touch glass and the mixer plate: the plate is 175.6 wide and a dark gap of about 0.4 shows on both sides, x 194.8 to 371.2",
            0.4,
        ),
        pocket_d=top(280.46, "y 3.4 to the front edge, where the plate bends over"),
        pocket_depth=est(1.1, "as deep as the glass and the plate are thick; both lie level with the decks", 0.5),
        pocket_x0=pic(194.8, "GA+T_MIX+T_MID", "left side", 0.2),
        pocket_y0=top(3.4, "rear edge of the glass"),
        pocket_gap=pic(
            0.4,
            "GA+T_MIX+T_MID+GB",
            "dark gap on both sides of the plate; the dark line reads 0.4 to 0.6 wide and its middle lies 0.1 to 0.3 outside the plate; beside the glass the gap is 1.2 (glass from x 196.0)",
            0.2,
        ),
        grip_opening_y0=pic(99.9, "LEFT+D_END", "clear opening of the hand grip in the end wall; drawn 99.5", 0.3),
        grip_opening_y1=pic(183.9, "LEFT+D_END", "clear opening of the hand grip in the end wall; drawn 184.3", 0.3),
        grip_opening_top_z=pic(25.4, "LEFT", "upper edge of the opening above the desk", 0.3),
        grip_lip_r=pic(0.6, "LEFT", "rounded lip round the opening, 0.4 to 0.8", 0.3),
        grille_bed_depth=pic(1.0, "EXPL", "the strip under the grille lies about this much lower than the deck", 0.7),
        speaker_round_hole=pic(40.9, "EXPL", "hole in the sloping wall, fitted on both sides at once", 1.0),
        speaker_square_hole=pic(40.5, "EXPL", "hole in the upright wall, fitted on both sides at once", 1.0),
        speaker_wall_tilt=pic(52, "EXPL", "the wall of the round driver leans back; 0 would face the front, 90 up", 2),
        speaker_wall_y=pic(273.1, "EXPL", "upright wall of the square driver", 1.0),
    ),
    profile=dict(
        kind="solids",
        what="front_outline: front elevation of the body, x from the left end, z above the desk; the walls and the tray both follow it. solids: the shell itself, counted from the middle of the case and from its lowest point, 2.03 mm above the desk",
        front_outline=OUT,
        c="drw",
        src="G9f",
        tol=0.2,
    ),
    look=dict(type="chassis"),
    material="hard plastic (a test of the sister unit says so), most likely ABS",
    colour=C["case"],
    finish="metallic dark grey paint with a fine light sparkle; the same on the walls, the ends and the top",
    detail=[
        "The end walls stop at z 17. Below them the ends are hollowed out by a curve that runs in to x 14.9, so the unit seems to float at both sides.",
        "All four walls lean in by 1.5 degrees on their way up; the top front and rear edges are rounded 2.45 mm.",
        "Both jogs stand in a sunk ring with a 0.75 mm wide bevel.",
        "No visible screws on the top, front and ends; all case screws sit in the underside.",
        "Behind each grille: a sloping scoop with the round hole at x 65.4, y 260.3, z 38.1 (right side 500.6), about 78 mm wide at the front and 25 mm at the back; beside it an upright recess with the second hole at x 147.6, y 273.1, z 32.7 (right side 418.4). Four blind screw holes sit round each hole on a 48.8 mm circle. Only seen with the grilles off.",
        "The front and rear walls go down to the tray and carry the hollow end curve as an edge about 2 mm thick.",
        "The glass and the mixer plate lie in one shallow bed (pocket_...); the walls are flat, nothing on them is raised or sunk except the sockets.",
        "From below the front and rear wall show as a strip 2.45 mm wide with a thin dark seam to the tray; at both lower corners of the ends that seam is an open gap of about 1 mm.",
    ],
    refs=[
        ("G9f", "front outline with the cut-away ends"),
        ("U7", "plan with every opening"),
        ("ANGLE", "top, front and left end"),
        ("R_REAR1", "sister unit: rear wall, surface and edge"),
        ("GD", "sister unit: surface of the deck close up"),
        ("D_END", "left end of a real unit straight on: wall, step and hollow end"),
        ("LEFT", "left end straight on: leaning walls, grip"),
        ("B11", "sister unit: fine texture of the deck"),
        ("B18", "sister unit: rear wall"),
    ],
    build=[
        "Extrude the outline along the full depth.",
        "Lean the front and rear wall in by 1.35 mm, round the long top edges 2.45 mm and the vertical corners 2 mm.",
        "Cut the two jog rings, the openings of the keys and knobs, the L-shaped grille openings and the shallow pocket of the mixer plate and screen.",
    ],
    unknown=["wall thickness inside", "floor of the jog recess"],
)
GRIP = [
    (43.3, 2.0),
    (43.3, 11.0),
    (43.06, 11.1),
    (42.35, 13.8),
    (40.95, 16.6),
    (39.5, 18.8),
    (38.0, 20.45),
    (35.75, 22.1),
    (33.3, 23.3),
    (28.5, 25.3),
    (23.5, 26.3),
]  # inner wall of the hand grip: mm from the end of the unit, z above the desk
P.part(
    "bottom_tray",
    "Bottom tray",
    "panel",
    dict(
        w=pic(561.6, "T_BOTTOM", "seam 2.2 mm in from both ends", 0.4),
        d=pic(279.0, "T_BOTTOM", "seam 2.45 mm in from the front and rear edge", 0.4),
        h=fr(15.07, "z 2.03 to 17.1"),
    ),
    dims=dict(
        flat_floor_from_end=pic(15.1, "T_BOTTOM", "the flat floor begins 14.9 to 15.3 from the ends; drawn 14.9", 0.3),
        grip_y0=pic(99.9, "LEFT+D_END", "opening of the hand grip", 0.3),
        grip_y1=pic(183.9, "LEFT+D_END", "opening of the hand grip", 0.3),
        grip_depth=pic(43.3, "T_BOTTOM+LEFT", "from the end to the foot of the inner wall", 0.5),
        grip_ceiling_z=pic(26.3, "D_END+LEFT+EXPL", "ceiling of the grip above the desk", 0.5),
        grip_side_y0_at_end=pic(100.15, "T_BOTTOM", "side wall at the end", 0.4),
        grip_side_y1_at_end=pic(184.6, "T_BOTTOM", "side wall at the end", 0.4),
        grip_inner_y0=pic(106.3, "T_BOTTOM", "side wall where it meets the inner wall", 0.4),
        grip_inner_y1=pic(177.5, "T_BOTTOM", "side wall where it meets the inner wall", 0.4),
        grip_slot_count=pic(21, "T_BOTTOM+D_END", "slots counted in one grip", 0.4),
        grip_slot_pitch=pic(3.244, "T_BOTTOM+LEFT", "over 21 slots, first centre y 108.6, last 173.5", 0.02),
        grip_slot_w=pic(1.7, "T_BOTTOM+LEFT", "one slot", 0.2),
        grip_slot_low_z=pic(9.7, "LEFT+D_END", "lower end of the slots on the wall", 0.4),
        grip_slot_from_end=pic(24.7, "T_BOTTOM", "round end of the slots in the ceiling", 0.4),
        grip_dot_dia=pic(2.0, "T_BOTTOM", "raised round dots on the ceiling of the grip", 0.2),
        grip_dot_h=est(0.4, "they catch a little light at their edge", 0.2),
        grip_dot_columns=pic(3, "T_BOTTOM", "6.2, 11.2 and 16.2 mm from the end", 0.1),
        grip_dot_rows=pic(13, "T_BOTTOM", "y 105.5 to 176.1", 0.1),
        grip_dot_pitch=pic(5.884, "T_BOTTOM", "row to row", 0.02),
        screw_well_dia=pic(
            9.15,
            "T_BOTTOM",
            "the seven large wells; 8.1 along the front, 7.45 in the grips, 6.75 for the one behind the middle",
            0.25,
        ),
        screw_well_rim_dia=pic(10.2, "T_BOTTOM", "fine ring round the large wells, a small chamfer", 0.4),
    ),
    look=dict(type="panel"),
    material="hard plastic, most likely ABS",
    colour=C["case"],
    finish="fine matt texture; the maker name stands in the middle in large sunk glossy letters (leave blank)",
    detail=[
        "A plate of its own, let into the walls: a thin black seam runs round it, 2.45 mm in from the front and rear edge and 2.2 mm from the ends.",
        "Its ends form the hollow curve under the end walls.",
        "One hand grip in the middle of each end: open below and to the side, side walls spread to the outside, ceiling with three columns and thirteen rows of small raised dots (the middle column leaves two places free for the screw wells), inner wall upright below and bent over into the ceiling above, with 21 vent slots that run round the bend.",
        "Inner wall of the grip from bottom to top, mm from the end of the unit / z above the desk: "
        + ", ".join(f"{a:g}/{b:g}" for a, b in GRIP)
        + " (photo T_BOTTOM and LEFT, 0.5 mm).",
        "In the lower third of every slot a lighter wall shows right behind it.",
        "Sixteen round screw wells: eight in the floor, one in every corner (they cut the hollow curve, so each shows as a rounded triangle from the side) and two in the ceiling of each grip.",
        "Blank zone for the maker name: x 141.4 to 425.5, y 112.3 to 162.5 in plan.",
    ],
    refs=[
        ("T_BOTTOM", "whole underside: seam, grips, wells, feet, labels"),
        ("D_END", "sister unit: grip, slots, wells and hollow end seen from the left"),
        ("LEFT", "left end straight on: grip opening, slots"),
        ("RIGHT", "right end straight on: grip opening, slots"),
        ("T_LOW", "grip at a low angle"),
        ("SREAR", "lower corner and foot from behind"),
    ],
    build=[
        "Flat floor at z 2.03 with the hollow end curve of the case outline.",
        "Cut the two grips by the numbers, side walls spread from 71.2 mm inside to 84.5 mm outside.",
        "Inner wall by the points in the details, 21 slots 1.7 mm wide.",
        "37 dots on the ceiling of each grip.",
        "Round wells for the screws with a small chamfer.",
    ],
    unknown=["depth of the screw wells", "ribs inside"],
)
P.part(
    "mixer_plate",
    "Mixer plate, bent over the front",
    "plate",
    dict(
        w=top(175.6, "x 195.2 to 370.8"),
        d=top(169.36, "y 114.5 to the front edge"),
        h=fr(54.5, "from the lower edge of its front face to the top"),
    ),
    dims=dict(
        sheet=est(1.0, "usual sheet or film carrier; its edge shows as one fine line", 0.5),
        front_face_h=fr(54.5, "runs down to the lower edge of the front"),
        front_x0=fr(194.9, "line on the front"),
        front_x1=fr(370.6, "line on the front"),
        bend_r=top(2.45, "as the edge of the case", 0.3),
        front_lean=top(1.38, "its front face leans in with the wall, y 283.86 at the bottom to 282.48 at z 54.1", 0.15),
        hairline_w=pic(0.15, "T_MIX+GE", "one line, 0.1 to 0.2 on the photo laid flat", 0.06),
        hairline_pitch=pic(0.45, "T_MIX", "mean way from line to line across them, read at 15 px per mm", 0.15),
        hairline_len=pic(
            6, "T_MIX+GE+GA", "most run 2 to 12 mm, a few 20; half of the likeness is lost after 1 mm, nine tenths after 5", 4
        ),
        hairline_dir=pic(0, "T_MIX+GA+GE", "degrees from the x axis, 0.3 at most", 0.3),
        mic_opening_dia=pic(
            12.3,
            "D_FRONT+T_MIX",
            "round opening for the MIC knob: 12.34 on the 2021 unit, 12.2 to 12.3 on the Pro+; drawn 11.92",
            0.2,
        ),
        jack_opening_dia=est(10.9, "just larger than the collar of the jack", 0.2),
    ),
    profile=dict(
        kind="outline_yz",
        what="side outline: y from its middle (minus = rear), height above its own lower edge",
        pts=[[-84.68, 54.5]] + arc(80.8)[::-1] + [[84.68, 0], [83.68, 0]] + arc(80.8, r=1.45) + [[-84.68, 53.5], [-84.68, 54.5]],
        c="drw",
        src="U7+G9f",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="brushed sheet (aluminium or film on plastic, not proven)",
    colour=C["plate"],
    finish="dark grey metal look, fine hairlines from left to right on the top and on the front face",
    detail=[
        "One piece: it covers the mixer from the screen to the front edge, bends over and forms the middle of the front wall.",
        "Level with the decks; only a fine line shows on both sides.",
        "Brushed: straight hairlines along x, 0.1 to 0.2 mm wide, light and dark mixed, one every 0.45 mm on average, most of them 2 to 12 mm long with soft ends. Same on the front face, there too from left to right.",
        "How much they show depends on the light: brightness changes by 4 percent of its mean in soft studio light (T_MIX, T_TOP), by 20 percent with low light from the front (GE), and with light from above they vanish (GC). So make them a roughness or normal map (noise stretched about 1 to 20 along x), not a drawing.",
        "In the bend itself the lines end in a fine glittering grain (T_MIX).",
    ],
    refs=[
        ("U7", "side lines and every opening"),
        ("G9f", "front face between the grilles"),
        ("GA", "sister unit: hairlines, side gap and deck edge close up"),
        ("R_REAR1", "sister unit: hairlines beside BACK"),
        ("T_MIX", "plate and front face close up"),
        ("B09", "sister unit: plate and openings close up"),
        ("B08", "sister unit: bend and front face"),
        ("FRONT", "hairlines on the front"),
    ],
    build=[
        "Sheet 175.6 wide from y 114.5 to y 280, bend radius 2.45, then down the front, leaning 1.5 degrees (1.38 mm out at the foot).",
        "Cut one opening for every control.",
        "Hairlines as a roughness and normal map: noise stretched along x, 0.45 mm from line to line, 6 mm long.",
    ],
    unknown=["true thickness and material"],
)
# the holes: one flat punched sheet, bent over the front edge. The rows of the front stand where the rows of the top lead to (within 0.1 mm on the left, 0.4 on the right)
HOLE_P, HOLE_Q, BEND_Y, BEND_R, BEND_A = 1.812, 1.557, 279.98, 2.45, math.radians(88.5)
HOLE_RULE = "Rule: row k = 0 to 62 lies s = 233.47 + 1.557 k along the sheet (right grille 233.63 + 1.557 k). Up to s 279.98 that is y on the flat top. Then comes the bend: angle a = (s - 279.98) / 2.45 in radians up to 88.5 degrees, y = 279.98 + 2.45 sin a, height = 56.53 - 2.45 (1 - cos a). From s 283.76 on it is the front: height = 54.14 - (s - 283.76). In x the holes stand 1.812 mm apart, even about the middle of the sheet (100.73, right 465.27): 104 holes in the odd rows and 103 in the even rows of the left grille, the other way round on the right one. Leave out what lies nearer than 0.7 mm to the hollow lower corner."


def grille_holes(right=False):
    """middles of the holes of one grille: seen from above [x, y] (rows 0 to 31) and seen from the front [x, z] (rows 32 to 62), and how many there are"""
    mid, s0, up, front, n = 465.27 if right else 100.73, 233.63 if right else 233.47, [], [], 0
    edge = [(566 - a, b) if right else (a, b) for a, b in _g]

    def clear(x, z):  # way from the hollow corner, minus = outside
        if z > 20.5:
            return 9
        d = min(
            math.hypot(x - (a[0] + t * (b[0] - a[0])), z - (a[1] + t * (b[1] - a[1])))
            for a, b in zip(edge, edge[1:])
            for t in (0, 0.25, 0.5, 0.75, 1)
        )
        inner = [a[0] + (z - a[1]) / (b[1] - a[1]) * (b[0] - a[0]) for a, b in zip(edge, edge[1:]) if b[1] <= z <= a[1]]
        return d if not inner or (x < inner[0] if right else x > inner[0]) else -d

    for k in range(63):
        s, m = s0 + HOLE_Q * k, 104 if (k + right) % 2 else 103
        a = (s - BEND_Y) / BEND_R
        z = 56.53 if a <= 0 else 56.53 - BEND_R * (1 - math.cos(a)) if a < BEND_A else 54.14 - (s - BEND_Y - BEND_R * BEND_A)
        y = s if a <= 0 else BEND_Y + BEND_R * math.sin(min(a, BEND_A))
        for i in range(m):
            x = mid + (i - (m - 1) / 2) * HOLE_P
            if clear(x, z) < 0.7:
                continue
            n += 1
            (up if k < 32 else front).append([round(x, 2), round(y if k < 32 else z, 2)])
    return up, front, n


_g = [(6.55, 18.94), (7.07, 18.47), (10.42, 16.18), (13.49, 13.36), (16.05, 10.15), (18.21, 6.55), (18.5, 6.0)]
GRILLE_HOLES = {"left": grille_holes(), "right": grille_holes(True)}
HOLE_COUNT = GRILLE_HOLES["left"][2]
P.part(
    "grille_left",
    "Speaker grille, left, bent over the front edge",
    "grille",
    dict(w=top(188.35, "x 6.55 to 194.9"), d=top(51.41, "y 232.45 to the front edge"), h=fr(50.53, "front part, z 6.0 to 56.53")),
    dims=dict(
        hole_dia=pic(1.3, "T_MIX", "mean of many holes on the photo laid flat; 1.1 to 1.27 on three softer photos", 0.15),
        hole_pitch=pic(
            1.812,
            "GA+GE+T_TOP+T_DECK+T_FRONT",
            "hole to hole in a row along x; fitted to 1,100 to 3,300 holes at once: 1.817 and 1.810 on the 2021 unit, 1.809 to 1.818 on the Pro+; the rule in the details has the third decimal",
            0.01,
        ),
        long_row_span=pic(186.64, "GA+GE+T_TOP+T_DECK+T_FRONT", "first to last hole of a row of 104: 103 steps of 1.812", 0.5),
        row_pitch=pic(
            1.557, "GA+GE+T_TOP+T_DECK", "row to row, the same fits: 1.559 on the 2021 unit, 1.555 and 1.556 on the Pro+", 0.01
        ),
        rows_span=pic(96.53, "GA+GE+T_TOP+T_DECK", "row 0 to row 62 along the sheet: 62 steps of 1.557", 0.3),
        row_shift=pic(0.906, "GA+T_MIX", "every second row is moved by half a pitch", 0.01),
        rows=pic(
            63,
            "T_TOP+T_FRONT",
            "counted from the rear edge to the lower edge: row 0 lies in the rear fold and is cut, rows 1 to 29 on the flat top, 30 to 32 in the bend, 33 to 62 on the front",
            0.5,
        ),
        holes_long_row=pic(
            104, "T_TOP+T_FRONT", "counted; its first and last hole lie on the fold of the edge and are open to the gap", 0.5
        ),
        holes_short_row=pic(103, "T_TOP+T_FRONT", "counted, every second row", 0.5),
        row0_from_rear_edge=pic(
            0.82,
            "T_TOP",
            "middle of row 0 behind the edge of the sheet at y 232.65, measured along the sheet; the right grille 0.98",
            0.4,
        ),
        hole_edge_r=pic(
            0.15,
            "GE+GB+T_MIX",
            "painted, slightly rounded rim: each hole shows a fine light crescent on the side away from the light",
            0.08,
        ),
        edge_gap=top(0.2, "fine gap between the case and the sheet, y 232.45 to 232.65", 0.15),
        edge_roll=top(0.78, "rounded edge of the sheet without holes, y 232.65 to 233.43", 0.2),
        corner_r=top(1.5, "corners in plan", 0.4),
        sheet=pic(0.4, "T_MIX", "from the holes looking 0.3 to 0.4 mm shorter along the view at 45 degrees", 0.2),
        bend_r=top(2.45, "as the edge of the case", 0.3),
        front_lean=top(1.28, "its front part leans in with the wall", 0.15),
    ),
    profile=dict(
        kind="outline_xz",
        what="front part seen from the front, x from the middle of the piece, height above its own lower edge (z 6.0 above the desk)",
        pts=[
            [round(x - 100.73, 2), round(z - 6.0, 2)]
            for x, z in [(6.55, 56.53)] + _g + [(194.9, 6.0), (194.9, 56.53), (6.55, 56.53)]
        ],
        c="drw",
        src="G9f",
        tol=0.2,
    ),
    look=dict(
        type="grille",
        style="perforated",
        cap_color=C["grille"],
        pattern=dict(kind="round holes, staggered 60 degrees, rows along x", dx_mm=1.812, dy_mm=1.557, hole_mm=1.3),
    ),
    material="perforated metal sheet, painted; steel is likely",
    colour=C["grille"],
    finish="dark grey metallic, holes black",
    detail=[
        "One sheet covers the front strip of the deck and the whole front wall beside the mixer.",
        "The lower outer corner follows the hollow end of the case.",
        "Black cloth or the dark inside shows through the holes; the speaker frames can be seen behind the front part.",
        "The holes are round, 1.3 mm wide, 1.812 mm apart in rows along x, the rows 1.557 mm apart, every second row moved by half a pitch; the same on the 2021 unit and on the Pro+. The maker's renders show another mesh, six-sided holes in upright columns (1.41 x 1.555 mm): do not copy that.",
        HOLE_RULE,
        "The holes run out over all edges. Where the pattern begins differs from unit to unit by up to half a pitch (the sheet is cut out of a larger one); the numbers here are from T_TOP and T_FRONT, the same unit from above and from the front.",
        "Seen from the side against the light the web between the holes looks like a honeycomb; the holes are round all the same.",
        "The edge of the sheet turns down: on photos it is a black line about 1 mm wide between the case and the first holes, and the holes beside it are cut off in half.",
    ],
    refs=[
        ("G9f", "front outline"),
        ("U7", "part on the top"),
        ("GA", "sister unit: holes and edge close up"),
        ("T_DECK", "holes close up"),
        ("T_MIX", "front part close up"),
        ("D_FRONT", "sister unit: both grilles straight on, every hole visible"),
        ("B14", "sister unit: right grille from above"),
        ("GH", "sister unit: every hole of the right grille close up, round speaker behind it"),
        ("GS", "sister unit: right grille close up"),
        ("T_TOP", "both grilles straight from above: every row counted"),
        ("T_FRONT", "both grilles straight from the front: every row counted"),
        ("GF", "sister unit: both grilles from above"),
        ("SPKBAN", "maker close-up of grille and speaker"),
        ("EXPL", "both grilles lifted off"),
    ],
    build=[
        "Plate 188.35 x 51.41 on the top, bent down 2.45 mm round, 50.5 high in front, leaning in by 1.5 degrees with the wall.",
        "Cut the outer lower corner by the outline.",
        "Punch the flat sheet by the rule in the details (63 rows of 103 and 104 holes), then bend it; or place the holes by the lists of printed_dots on the top and on the front, which hold the same middles.",
        "Turn the outer 0.8 mm of the sheet down and leave a 0.2 mm gap to the case.",
        f"Use an alpha map or instanced cylinders; one grille has {HOLE_COUNT:,} holes.",
    ],
    unknown=["sheet thickness", "how it is held"],
)
_f = P.parts["grille_left"]["profile"]
twin(
    "grille_left",
    "grille_right",
    "Speaker grille, right, bent over the front edge",
    profile=dict(_f, pts=[[-a, b] for a, b in _f["pts"]], what=_f["what"] + "; mirror image of the left one"),
    same_as="mirror image of grille_left",
)
P.part(
    "screen_glass",
    "Touch glass with black border",
    "lens",
    dict(w=top(173.8, "x 196.0 to 369.8"), d=top(111.1, "y 3.4 to 114.5"), h=est(1.1, "usual cover glass", 0.5)),
    dims=dict(corner_r=top(2.0, "corner in plan", 0.5), active_w=top(151.48, "lit area"), active_d=top(94.96, "lit area")),
    look=dict(type="lens", style="gloss"),
    material="glass, black print behind",
    colour=C["glass"],
    finish="gloss, clear over the lit area",
    maker_part="OTUMOH9522MD-T (touch and display assembly)",
    detail=[
        "Lies level with the decks; the mixer plate starts at its front edge.",
        "A round red tab at one corner on some shop photos is the pull tab of the protective film, not a part.",
    ],
    refs=[
        ("U7", "glass and lit area"),
        ("GC", "sister unit from above, lit"),
        ("GB", "sister unit, glass edge and screen at an angle"),
        ("R_REAR1", "sister unit, screen off, with the film still on"),
        ("TOUCHBAN", "maker close-up"),
        ("T_MID", "real screen lit"),
    ],
    build=["Flat rounded slab, level with the top.", "Clear window 151.48 x 94.96, black outside it."],
    unknown=["glass thickness"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        w=pic(26.0, "T_BOTTOM+T_REAR", "26.3 on the underside photo, 25.7 on the rear photo; drawn 25.0", 0.4),
        d=pic(26.0, "T_BOTTOM", "square", 0.4),
        h=FOOT,
    ),
    dims=dict(corner_r=pic(2.0, "T_BOTTOM", "corners", 0.4)),
    look=dict(type="foot"),
    material="rubber",
    colour=C["foot"],
    finish="matt",
    standard="rubber_feet_self_adhesive_3m",
    detail=["Six the same. The two in the middle end 0.47 mm above the desk."],
    refs=[
        ("T_BOTTOM", "six square feet"),
        ("G9f", "width and height"),
        ("T_REAR", "feet of a real unit from behind"),
        ("T_FRONT", "feet of a real unit from the front"),
    ],
    build=["Square pad with 2 mm corners, small edge bevel."],
    unknown=["how deep it sits in the tray"],
)
P.part(
    "case_screw",
    "Case screw in the underside",
    "screw",
    dict(
        dia=pic(5.2, "T_BOTTOM", "five heads that catch light in their wells", 0.4),
        h=est(2.0, "usual pan head of this width", 0.6),
    ),
    dims=dict(well_dia=pic(9.15, "T_BOTTOM", "wells: see screw_well_dia of the tray", 0.25)),
    look=dict(type="screw"),
    material="steel",
    colour="#161617",
    finish="black, cross recess",
    standard="screw_pan_phillips_iso7045",
    refs=[
        ("T_BOTTOM", "sixteen wells, cross heads visible in five of them"),
        ("D_END", "sister unit: two corner wells cut into the hollow end"),
    ],
    build=["Pan head with a cross recess, deep in a round well."],
    unknown=["thread", "depth of eleven of the sixteen heads"],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(
        w=pic(129.9, "T_BOTTOM", "x 269.8 to 399.7", 0.3),
        d=pic(29.45, "T_BOTTOM", "y 186.25 to 215.7", 0.3),
        h=est(0.1, "film", 0.05),
    ),
    look=dict(type="label"),
    dims=dict(
        field_w=pic(131.8, "T_BOTTOM", "fine line round its place on the tray, x 268.7 to 400.5", 0.3),
        field_d=pic(30.9, "T_BOTTOM", "y 185.25 to 216.15", 0.3),
        caution_frame_w=pic(56.35, "T_BOTTOM", "white frame, x 340.4 to 396.75", 0.4),
        caution_frame_d=pic(25.95, "T_BOTTOM", "white frame, y 188.05 to 214.0", 0.4),
    ),
    material="black film",
    colour="#0a0a0a",
    finish="satin, white print",
    detail=[
        "Lies in a field with a fine line round it.",
        "One white frame holds the warning: CAUTION, RISK OF ELECTRIC SHOCK, DO NOT OPEN between two warning triangles; then WARNING: SHOCK HAZARD - DO NOT OPEN / AVIS: RISQUE DE CHOC ELECTRIQUE - NE PAS OUVRIR and the rain and moisture warning in English and French.",
        "The other half holds small print: radio rules part 15, dripping water, CAN ICES-003(B)/NMB-003(B), the approval signs (UKCA, FCC, RCM, CE, bin), MADE IN TAIWAN and three company lines. Leave the company lines out.",
    ],
    refs=[("T_BOTTOM", "black label on the underside, readable at 3000 px")],
    build=["Flat decal with neutral text."],
)
P.part(
    "fcc_label",
    "Small approval label",
    "label",
    dict(
        w=pic(20.0, "T_BOTTOM", "x 248.0 to 268.0", 0.3),
        d=pic(15.0, "T_BOTTOM", "y 201.15 to 216.15", 0.3),
        h=est(0.1, "film", 0.05),
    ),
    look=dict(type="label"),
    material="black film",
    colour="#0a0a0a",
    finish="satin, white print",
    detail=["Three short lines: a part number, FCC ID and IC number of the radio."],
    refs=[("T_BOTTOM", "small label beside the rating label")],
    build=["Flat decal with three dummy lines."],
)
P.part(
    "serial_label",
    "Serial number sticker",
    "label",
    dict(
        w=pic(70.35, "T_BOTTOM", "x 167.75 to 238.1", 0.3),
        d=pic(15.6, "T_BOTTOM", "y 191.75 to 207.35", 0.3),
        h=est(0.1, "paper", 0.05),
    ),
    look=dict(type="label"),
    dims=dict(
        field_w=pic(72.5, "T_BOTTOM", "fine line round its place, x 166.3 to 238.8", 0.3),
        field_d=pic(16.6, "T_BOTTOM", "y 191.0 to 207.6", 0.3),
    ),
    material="white paper",
    colour="#f4f4f2",
    finish="matt, black bar code, round corners",
    refs=[("T_BOTTOM", "white sticker on the underside")],
    build=["Flat decal: bar pattern and a dummy number."],
    unknown=["number (it belongs to one unit)"],
)

# ---- knobs ---------------------------------------------------------------------------------------------------------------
# The drawings and the maker's renders show the knobs pushed down a little further than real units do. h is the real height; up is the
# lift against the drawing, h_on_drawing the drawn height (all knobs level at 16.56).
SMALL = [
    [5.93, 0],
    [5.92, 2.43],
    [5.01, 4.52],
    [5.0, 4.7],
    [4.69, 16.1],
    [4.54, 16.23],
    [4.0, 16.56],
    [3.85, 16.56],
    [3.43, 16.2],
    [0, 16.2],
]
lift = lambda rz, up: rz if not up else [[rz[0][0], 0]] + [[a, round(b + up, 2)] for a, b in rz]


def small_knob(id, name, colour, refs, pointer=True, h=None, up=0.0, **kw):
    detail = [
        f"Smooth skirt up to {4.7 + up:.1f} mm. Above it grooves with a flat floor and sloped sides, 32.7 degrees apart"
        + (": ten of them, the pointer takes the place of the eleventh." if pointer else ", eleven in all.")
        + " They start at nothing just above the skirt and grow to 0.4 mm depth and 1.5 mm width at the top, where they run out through the upper edge; from above it looks notched. The ridges between them are 1.1 mm wide there.",
        "The top is a flat ring with a shallow dish 6.85 mm wide.",
    ]
    if pointer:
        detail.append(
            "White rib 0.72 mm wide: starts in the middle of the top, runs over the edge and down the side to the panel; it stands 0.5 mm above the cap."
        )
    P.part(
        id,
        name,
        kw.pop("kind", "knob"),
        dict(
            dia=fr(11.86, "skirt at the panel"),
            h=h or fr(16.56, "rim of the cap above the top face; the real units show the same"),
            top_dia=fr(9.08, "cap below its chamfer"),
        ),
        look=dict(
            dict(
                type="knob",
                style="knob_pointer fluted" if pointer else "fluted no_pointer",
                body_color=colour,
                cap_color=colour,
                ribs=11,
            ),
            **kw.pop("look", {}),
        ),
        dims=dict(
            opening_dia=top(13.36, "hole in the panel", 0.15),
            opening_edge_dia=top(13.21, "inner edge of the hole", 0.15),
            h_on_drawing=fr(16.56, "rim of the cap above the top face on the drawings and renders"),
            skirt_h=fr(round(4.52 + up, 2), "upper end of the slope"),
            body_dia_bottom=fr(10.0, "above the slope"),
            body_dia_top=fr(9.38, "below the chamfer of the cap"),
            flute_count=top(
                10 if pointer else 11,
                "counted on the plan and in both side views" + ("; the pointer stands at the eleventh place" if pointer else ""),
                0.1,
            ),
            flute_pitch_deg=top(32.73, "360 / 11", 0.2),
            flute_depth=top(0.42, "at the upper end; 0 at the lower end", 0.1),
            flute_floor_w=top(0.68, "flat floor, the same all the way up", 0.15),
            flute_w=top(1.56, "mouth at the upper end, on radius 4.65", 0.2),
            flute_floor_r_bottom=fr(5.0, "floor line at the lower end", 0.1),
            flute_floor_r_top=top(4.28, "floor at the upper end", 0.1),
            top_ring_dia=top(7.8, "flat ring", 0.2),
            dish_dia=top(6.85, "dish", 0.2),
            **(
                dict(
                    pointer_w=fr(0.72, "rib", 0.15),
                    pointer_len=top(
                        4.6, "on the top, from the middle to the rim; on the plan it goes on down the side to 6.2 mm", 0.2
                    ),
                    pointer_rises_above_cap=fr(0.54, "upper edge of the rib against the rim", 0.15),
                )
                if pointer
                else {}
            ),
        ),
        profile=dict(
            kind="revolve",
            rz=lift(SMALL, up),
            base="top face of the case",
            c="drw",
            src="G9f+S9r",
            tol=0.2,
            note=f"drawn outline, lifted by {up:g} mm; the skirt goes on down into the hole" if up else None,
        ),
        material="plastic, soft-touch look",
        colour=colour,
        finish="satin" + (", white pointer" if pointer else ", no pointer"),
        detail=detail,
        motion=kw.pop(
            "motion",
            dict(
                kind="rotate",
                axis="z",
                range_deg=est(300, "usual pot travel; the marks MIN and MAX stand at about 5 and 7 o'clock", 15),
            ),
        ),
        mount="push fit on the shaft of a pot (est)",
        refs=refs,
        build=[
            "Revolve the profile.",
            f"Cut {10 if pointer else 11} grooves from {4.7 + up:.1f} mm up through the upper edge: floor 0.68 mm wide, on radius 5.0 at the lower end and 4.28 at the top, sides sloped out to 1.56 mm.",
        ]
        + (["Add the white rib over the top and down the side."] if pointer else []),
        unknown=["shaft bore"],
        **kw,
    )


small_knob(
    "knob_small",
    "Small knob, black",
    C["knob"],
    [
        ("G9f", "side outline at the front row"),
        ("U7", "plan with flutes and pointer"),
        ("T_DECK", "LEVEL knob close up"),
        ("GA", "sister unit: LEVEL knob close up"),
        ("B14", "sister unit: LEVEL knob, light off"),
        ("GB", "sister unit: LEVEL knobs from the front right"),
        ("R_REAR2", "corner knobs from behind"),
    ],
    h=pic(
        17.56,
        "GA+GB+GD+R_REAR2+R_END+T_REAR",
        "real units show the rim 0.7 to 1.4 mm above the drawn height, corner and LEVEL knobs alike; 1.0 taken",
        0.5,
    ),
    up=1.0,
    maker_part='PT1110659301 (dealer list: small knob; the list also has a "VR knob" PT11106794)',
)
small_knob(
    "knob_eq",
    "Small knob, grey (TREBLE, MID, BASS)",
    C["knob_eq"],
    [
        ("G9f", "side outline"),
        ("U7", "plan"),
        ("T_DECK", "three grey knobs close up"),
        ("B09", "sister unit: grey knobs close up"),
        ("GB", "sister unit: six grey knobs close up"),
        ("GD", "sister unit: low view"),
        ("R_END", "grey against black knobs"),
    ],
    h=pic(
        18.06,
        "GA+GB+GD+T_DECK+T_MIX+T_DECKR+T_MID+R_END",
        "real units show the rim 1.35 to 2.0 mm above the drawn height on eight solved pictures; 1.5 taken",
        0.4,
    ),
    up=1.5,
)
small_knob(
    "knob_browse",
    "BROWSE knob",
    C["knob"],
    [
        ("S9r", "side outline"),
        ("U7", "plan without a pointer"),
        ("B09", "sister unit: knob close up"),
        ("GC", "sister unit from above"),
        ("GD", "sister unit from the side"),
        ("T_DECK", "knob between the LOAD keys"),
        ("T_MID", "knob below the screen"),
    ],
    pointer=False,
    kind="encoder",
    look=dict(type="encoder", style="encoder_small fluted"),
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of a push encoder", 0.3)),
)
P.part(
    "knob_filter",
    "FILTER knob",
    "knob",
    dict(
        dia=fr(17.94, "foot at the panel"),
        h=pic(
            17.0,
            "GA+GB+GD+R_REAR1+R_REAR2+T_REAR",
            "real units show the rim 0 to 1.2 mm above the drawn height, 0.2 to 0.4 on the sharpest pictures; 0.4 taken",
            0.5,
        ),
        top_dia=fr(15.1, "flat top"),
    ),
    look=dict(type="knob", style="knob_pointer fluted", body_color=C["knob"], cap_color=C["knob"], ribs=11),
    dims=dict(
        opening_dia=top(19.96, "hole in the panel"),
        h_on_drawing=fr(16.6, "16.5 on the rear and 16.7 on the front drawing"),
        foot_dia=fr(17.94, "foot at the panel"),
        body_dia_bottom=fr(17.46, "at 4.25 mm"),
        body_dia_top=fr(17.3, "at 15.8 mm"),
        notch_count=top(10, "notches round the top edge, 32.7 degrees apart; the pointer stands at the eleventh place", 0.1),
        notch_depth=top(0.6, "at the upper edge; 0 at the lower end, 4.7 mm above the panel", 0.12),
        notch_floor_w=top(1.32, "flat floor", 0.2),
        notch_w=top(2.3, "mouth at the upper edge", 0.3),
        notch_floor_r_top=top(8.08, "floor at the upper end; 8.73 at the lower end", 0.12),
        dish_outer_dia=top(14.85, "dish"),
        dish_inner_dia=top(12.96, "dish"),
        pointer_w=top(1.55, "x 179.6 to 181.2"),
        pointer_len=top(9.2, "on the plan from 0.7 mm behind the middle to the rim", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=lift(
            [
                [8.97, 0],
                [8.93, 1.1],
                [8.73, 4.25],
                [8.65, 15.84],
                [8.46, 15.92],
                [7.55, 16.6],
                [7.42, 16.6],
                [6.48, 16.1],
                [0, 16.1],
            ],
            0.4,
        ),
        base="top face of the case",
        c="drw",
        src="G9f+S9r",
        tol=0.2,
        note="drawn outline, lifted by 0.4 mm",
    ),
    material="plastic",
    colour=C["knob"],
    finish="satin black, top spun, white pointer",
    detail=[
        "Ten shallow grooves with a flat floor, 2.3 mm wide at the upper edge, 32.7 degrees apart, with the pointer at the eleventh place; they fade out downwards and end 4.7 mm above the panel.",
        "White bar 1.55 mm wide from just past the centre to the rim and down the side; it stands a little out of the top.",
        "The top disc is finely spun: it shows a bright fan of light on both sides of the bar, and a thin ring runs round it.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=top(300, "the printed scale ends at about 210 and 150 degrees", 5)),
    mount="push fit on the shaft of a pot (est)",
    refs=[
        ("B11", "sister unit: left knob close up, spun top, grooves, white bar"),
        ("G9f", "side outline"),
        ("U7", "plan with notches and pointer"),
        ("GC", "both knobs from above: spun top and white bar"),
        ("GB", "right knob from the side"),
        ("R_REAR1", "left knob close up from behind"),
        ("R_REAR2", "right knob from behind"),
    ],
    build=[
        "Revolve the profile.",
        "Cut ten grooves: floor 1.32 mm wide, on radius 8.73 at 4.65 mm and 8.08 at the top, sides sloped out to 2.3 mm.",
        "White inlay line over the top and down the side.",
    ],
    unknown=["shaft bore"],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
OFF = "Light off: the letters stay readable as dark grey on the black key. No clear edge can be seen, on or off: only the letters light."
PRESS = lambda: dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch or rubber dome under the key", 0.3))


def rect_key(
    id,
    name,
    opening,
    body,
    flat,
    h,
    bevel,
    style,
    colour,
    finish,
    refs,
    light=None,
    kind="button",
    material="translucent plastic, printed top",
    **kw,
):
    """opening, body and top are Box: the hole in the panel, the key at its widest and its flat top"""
    P.part(
        id,
        name,
        kind,
        dict(w=body.w, d=body.d, h=h, corner_r=top(1.0, "corner in plan", 0.3)),
        look=dict(
            dict(type="button", style=style, hole=dict(w=plain(opening.w), d=plain(opening.d))),
            **({"light": light} if light else {}),
            **kw.pop("look", {}),
        ),
        dims=dict(
            opening_w=opening.w,
            opening_d=opening.d,
            opening_corner_r=top(1.0, "corner in plan", 0.3),
            top_w=flat.w,
            top_d=flat.d,
            top_bevel=drw(bevel, h.src, "last step of the side outline", 0.15),
            **kw.pop("dims", {}),
        ),
        material=material,
        colour=colour,
        finish=finish,
        detail=kw.pop("detail", []) + ([OFF] if light else []),
        light=(
            dict(colour=light, where=kw.pop("where", "clear edge all round and the letters; the top stays dark"))
            if light
            else None
        ),
        motion=PRESS(),
        refs=refs,
        build=kw.pop(
            "build", ["Rounded box with a small bevel at the top.", "Cut the opening in the panel by opening_w and opening_d."]
        ),
        **kw,
    )


def round_key(id, name, hole, dia, flat, h, style, colour, finish, refs, light=None, material="plastic, printed top", **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        look=dict(
            dict(type="button", style=style, hole_dia=plain(hole)), **({"light": light} if light else {}), **kw.pop("look", {})
        ),
        dims=dict(opening_dia=hole, top_dia=flat, top_bevel=est(0.5, "as the other keys", 0.2), **kw.pop("dims", {})),
        material=material,
        colour=colour,
        finish=finish,
        detail=kw.pop("detail", []) + ([OFF] if light else []),
        light=dict(colour=light, where=kw.pop("where", "clear edge and the letters")) if light else None,
        motion=PRESS(),
        refs=refs,
        build=kw.pop("build", ["Low cylinder with a small bevel at the top.", "Cut the hole in the panel by opening_dia."]),
        **kw,
    )


seen = lambda v, how="upper edge matched on the solved close-up photo", src="T_DECK", tol=0.3: photo(
    v, src, how, tol
)  # keys that hide behind others in the drawings

K_SYNC = (
    Box(12.18, 33.19, 173.97, 182.95, "SYNC opening"),
    Box(12.91, 32.55, 174.66, 182.37, "SYNC key"),
    Box(13.36, 32.01, 175.1, 181.82, "SYNC top"),
)
K_CUE = (
    Box(12.18, 33.19, 189.73, 204.76, "CUE opening"),
    Box(12.91, 32.55, 190.37, 204.12, "CUE key"),
    Box(13.36, 32.01, 190.91, 203.63, "CUE top"),
)
K_PLAY = (
    Box(12.18, 33.19, 211.43, 226.56, "PLAY opening"),
    Box(12.91, 32.55, 212.17, 225.82, "PLAY key"),
    Box(13.36, 32.01, 212.61, 225.28, "PLAY top"),
)
K_SHIFT = (
    Box(45.74, 63.78, 181.63, 189.71, "SHIFT opening"),
    Box(46.2, 63.34, 182.17, 189.24, "SHIFT key"),
    Box(46.75, 62.8, 182.61, 188.8, "SHIFT top"),
)
K_MODE = (
    Box(42.52, 67.0, 198.79, 206.23, "mode key opening"),
    Box(42.77, 66.78, 199.01, 205.98, "mode key"),
    Box(43.21, 66.24, 199.55, 205.54, "mode key top"),
)
K_PAD = (
    Box(42.52, 67.0, 210.75, 227.25, "pad opening"),
    Box(42.77, 66.78, 210.99, 227.0, "pad"),
    Box(43.21, 66.24, 211.53, 226.56, "pad top"),
)
K_BACK = (
    Box(228.57, 247.6, 120.69, 129.68, "BACK opening"),
    Box(229.55, 246.69, 121.5, 128.7, "BACK key"),
    Box(230.09, 246.15, 122.07, 128.25, "BACK top"),
)
K_VIEW = (
    Box(318.38, 337.4, 120.69, 129.68, "VIEW opening"),
    Box(319.31, 336.35, 121.5, 128.7, "VIEW key"),
    Box(319.75, 335.91, 122.07, 128.25, "VIEW top"),
)
K_FX = (
    Box(268.74, 281.26, 147.41, 155.9, "FX key opening"),
    Box(268.98, 280.96, 147.65, 155.6, "FX key"),
    Box(269.52, 280.42, 148.19, 155.16, "FX key top"),
)
GLOSS = (
    "gloss black like smoked glass, it mirrors the light in a fan; the letters light from below, dark grey when the lamp is off"
)
rect_key(
    "key_sync",
    "SYNC key",
    *K_SYNC,
    seen(
        2.2,
        "upper edge matched on five solved pictures, 2.10 to 2.30; the CUE and PLAY keys read 2.00 to 2.10 there against 2.03 drawn",
        "T_DECK+T_DECKR+T_MIX+T_MID+R_END+GA+GD",
        0.2,
    ),
    0.5,
    "gloss",
    C["gloss_key"],
    GLOSS,
    [
        ("MTOP", "used unit, lamp off: gloss black, dark letters"),
        ("DSPK", "lit light blue"),
        ("MDECK", "close up, lit"),
        ("U7", "plan: opening, key and top"),
        ("GD", "sister unit, low view"),
        ("T_DECK", "key close up, lit"),
        ("R_END", "sister unit, light off"),
        ("TOP", "place and word; the render shows brushed metal, real units are gloss black"),
    ],
    light=C["blue"],
    where="only the letters",
    look=dict(cap_color=C["gloss_key"]),
    material="smoked clear plastic, black behind, letters clear (est)",
    detail=["The maker's renders show a brushed metal cap. Three real units (DSPK, MDECK, MTOP) show gloss black: use that."],
)
rect_key(
    "key_transport",
    "CUE and PLAY key",
    *K_PLAY,
    fr(2.03, "upper edge of PLAY above the top face"),
    0.52,
    "gloss",
    C["gloss_key"],
    GLOSS,
    [
        ("MTOP", "used unit, lamp off: gloss black, dark signs"),
        ("DSPK", "CUE lit light blue, PLAY green"),
        ("MDECK", "CUE close up, lit"),
        ("U7", "plan: opening, key and top"),
        ("G9f", "height"),
        ("GD", "sister unit, low view"),
        ("T_DECK", "both keys close up, lit"),
        ("R_END", "sister unit, light off"),
        ("TOP", "place and signs; the render shows brushed metal, real units are gloss black"),
    ],
    light=C["blue"],
    where="only the letters: CUE light blue, PLAY sign green",
    look=dict(cap_color=C["gloss_key"]),
    material="smoked clear plastic, black behind, letters clear (est)",
    detail=["The maker's renders show a brushed metal cap. Three real units (DSPK, MDECK, MTOP) show gloss black: use that."],
)
rect_key(
    "key_shift",
    "SHIFT key",
    *K_SHIFT,
    seen(
        1.6,
        "upper edge matched on five solved pictures of the sister units, 1.40 to 1.75",
        "T_DECK+T_DECKR+T_MIX+T_MID+R_END",
        0.2,
    ),
    0.5,
    "silver",
    C["silver_key"],
    "light silver-grey, satin, red letters",
    [
        ("MTOP", "used unit from above"),
        ("DSPK", "key from above"),
        ("MDECK", "key close up"),
        ("U7", "plan: opening, key and top"),
        ("TOP", "the render shows it darker"),
        ("GD", "sister unit: height and sides"),
    ],
    look=dict(cap_color=C["silver_key"]),
    material="painted plastic, printed letters",
    detail=["No lamp: the word is a red print.", "The sides are as light as the top."],
)
rect_key(
    "key_mode",
    "Pad mode key",
    *K_MODE,
    seen(2.3, "level with the pads beside them on five solved pictures, within 0.2", "T_DECK+T_DECKR+T_MIX+T_MID+R_END", 0.25),
    0.5,
    "rubber",
    C["key_top"],
    "satin black all over, letters clear",
    [
        ("MTOP", "used unit, lamps off: dark grey words"),
        ("DSPK", "one lit warm white, three off"),
        ("MDECK", "four keys close up"),
        ("U7", "plan"),
        ("GD", "sister unit, one off and one lit"),
        ("T_DECK", "four keys close up, lit"),
        ("TOP", "letters"),
    ],
    light=C["warm"],
    where="only the letters",
    look=dict(cap_color=C["key_top"]),
    detail=["The lit word is warm white, with a yellow touch at a low angle."],
)
rect_key(
    "pad",
    "Performance pad",
    *K_PAD,
    fr(2.3, "upper edge above the top face"),
    0.53,
    "framed",
    C["key_top"],
    "satin black, one thin clear line runs round the top like a picture frame",
    [
        ("DSPK", "four pads lit, frame line white; the right deck shows it unlit"),
        ("MTOP", "used unit, lamps off: thin grey-blue line"),
        ("MDECK", "pads close up, one lit"),
        ("U7", "plan"),
        ("G9f", "height"),
        ("T_DECK", "pads close up, lit"),
        ("R_END", "light off: grey clear edges"),
        ("GD", "sister unit, low view"),
    ],
    light=C["white"],
    where="only the frame line",
    kind="pad",
    look=dict(type="performance_pad", photo_color=C["white"], cap_color=C["key_top"]),
    material="rubber or soft plastic, black, with a clear line in the top (est)",
    dims=dict(
        frame_outer_w=photo(
            21.6, "DSPK", "outer edge of the line, 235 of 261 px of the 24.0 mm wide pad; the used unit reads 21.5", 0.3
        ),
        frame_outer_d=photo(
            14.1, "DSPK", "outer edge of the line, 153 of 174 px of the 16.0 mm deep pad; the used unit reads 13.7", 0.4
        ),
        frame_line_w=photo(0.9, "DSPK+MTOP", "about 1.0 when lit, 0.6 to 0.8 when off; 1.2 on the render", 0.25),
    ),
    detail=[
        "Same width as the mode key above it.",
        "The frame line lies about 1.2 mm inside the edge of the pad and has nearly sharp corners. Lit it is white or the colour of the cue; off it is a dull grey-blue.",
        "The render puts the line right at the edge of the top; real units have it further in: use that.",
    ],
)
rect_key(
    "key_fx",
    "FX key (ECHO, FLNGR, DELAY, PHSR)",
    *K_FX,
    fr(2.3, "upper edge above the top face"),
    0.53,
    "rubber",
    C["key_top"],
    "satin black all over, letters clear",
    [
        ("BEACH", "four keys close up in daylight"),
        ("DSPK", "ECHO lit, three off"),
        ("MTOP", "used unit, lamps off"),
        ("U7", "plan"),
        ("G9f", "height"),
        ("T_DECK", "four keys close up, ECHO lit"),
        ("TOP", "letters"),
    ],
    light=C["warm"],
    where="only the letters",
    look=dict(cap_color=C["key_top"]),
    detail=[
        "The lit word is warm white, orange-yellow at a low angle.",
        "Its upright corners look a little rounder on photos than on the plan: 1.0 to 1.5 mm.",
    ],
)
rect_key(
    "key_nav",
    "BACK and VIEW key",
    *K_BACK,
    fr(1.77, "upper edge above the top face; 1.84 on the 2021 rear drawing"),
    0.5,
    "rubber",
    C["dark_key"],
    "satin black, white letters, no light",
    [
        ("B09", "sister unit: BACK and VIEW close up"),
        ("U7", "plan"),
        ("G9f", "height"),
        ("GA", "sister unit: BACK close up"),
        ("GC", "BACK and VIEW from above"),
        ("R_REAR1", "BACK close up from behind"),
        ("T_DECK", "BACK close up"),
        ("TOP", "both keys from above"),
    ],
    material="black plastic",
    look=dict(cap_color=C["dark_key"]),
)
round_key(
    "key_round_small",
    "LOAD and PITCH BEND key",
    top(9.08, "hole"),
    top(8.1, "key"),
    top(6.95, "flat top"),
    fr(1.44, "LOAD, upper edge above the top face"),
    "rubber",
    C["dark_key"],
    "satin black, white sign, no light",
    [
        ("B09", "sister unit: both LOAD keys close up"),
        ("B10", "sister unit: both PITCH BEND keys"),
        ("U7", "plan"),
        ("G9f", "height of LOAD"),
        ("GA", "sister unit: PITCH BEND and LOAD close up"),
        ("R_REAR1", "LOAD 1 and 2 close up"),
        ("T_DECK", "PITCH BEND and LOAD close up"),
    ],
    material="black plastic",
    look=dict(cap_color=C["dark_key"]),
)
round_key(
    "key_icon",
    "LIGHTING and control centre key",
    top(13.01, "hole"),
    top(11.85, "key, 11.72 to 11.98 at its foot"),
    top(10.75, "flat top"),
    fr(1.71, "upper edge above the top face"),
    "rubber",
    C["dark_key"],
    "satin black, white sign, no light",
    [
        ("B11", "sister unit: LIGHTING key close up"),
        ("U7", "plan"),
        ("G9f", "height"),
        ("T_DECK", "LIGHTING key close up"),
        ("GC", "sister unit: both keys from above"),
        ("R_REAR1", "LIGHTING key behind the FILTER knob"),
        ("TOP", "both keys from above"),
    ],
    material="black plastic",
    look=dict(cap_color=C["dark_key"]),
)
round_key(
    "key_scratch",
    "SCRATCH key",
    top(12.96, "hole"),
    top(11.84, "key, 11.69 to 11.98"),
    top(10.78, "flat top"),
    seen(
        1.7,
        "upper edge matched on four solved pictures, 1.59 to 1.76, against the headphone keys",
        "T_DECK+T_DECKR+T_MIX+T_MID",
        0.2,
    ),
    "round_icon",
    C["key_top"],
    "satin black all over, word clear",
    [
        ("DSPK", "word lit white"),
        ("MTOP", "used unit, lamp off"),
        ("MDECK", "close up, lit"),
        ("U7", "plan with the dished ring"),
        ("GD", "sister unit, low view"),
        ("T_DECK", "key close up, lit"),
        ("TOP", "word from above"),
    ],
    light=C["white"],
    where="only the word",
    material="black plastic, clear letters",
    dims=dict(ring_outer_dia=top(17.48, "dished ring in the panel"), ring_inner_dia=top(16.5, "dished ring in the panel")),
    detail=["It stands in a dished ring 17.5 mm wide."],
    build=["Low cylinder with a small bevel at the top.", "Dish the panel from 17.5 mm down to the 13 mm hole."],
)
round_key(
    "key_cue_phones",
    "Headphone preview key",
    top(8.5, "hole"),
    top(8.0, "key"),
    top(6.95, "flat top"),
    fr(1.44, "upper edge above the top face"),
    "round_icon",
    C["key_top"],
    "satin black all over, sign clear",
    [
        ("DSPK", "both keys lit white"),
        ("MTOP", "used unit, lamps off"),
        ("BEACH", "both keys at an angle"),
        ("U7", "plan"),
        ("G9f", "height"),
        ("T_DECK", "both keys lit"),
        ("TOP", "headphones sign from above"),
    ],
    light=C["white"],
    where="only the sign",
    material="black plastic, clear sign",
)

# ---- FX toggles, faders, meters ------------------------------------------------------------------------------------------
B_FRAME, B_WELL = Box(235.85, 257.05, 142.0, 173.66, "toggle frame"), Box(237.63, 255.33, 144.31, 171.32, "toggle well")
LEVER_H = seen(10.0, "top of the upright lever on eight solved photos", "GA+GB+GC+GD+T_DECK+T_MIX+T_DECKR+T_MID", 0.3)
P.part(
    "fx_lever",
    "FX toggle lever",
    "lever",
    dict(
        w=rr(14.7, "at the panel, x 239.1 to 253.8"),
        d=pic(5.4, "GA+GB+GD+T_DECK+T_MIX+T_MID", "thickness below the bevels, nearly the same down to the drum", 0.5),
        h=LEVER_H,
    ),
    look=dict(type="paddle_lever", style="gloss black", cap=dict(color=C["lever"])),
    dims=dict(
        w_top=rr(12.1, "top of the lever, x 240.5 to 252.6"),
        d_top=pic(3.7, "GA+GB+GC+GD", "flat top, y 155.4 to 158.9 when it stands upright", 0.4),
        d_bottom=pic(5.6, "GA+GD", "thickness where it meets the drum", 0.6),
        top_chamfer_w=pic(1.1, "GA+GB+GD", "bevel on both long upper edges, measured across", 0.3),
        top_chamfer_h=pic(1.2, "GA+GB+GD", "the bevel starts at 8.8 mm", 0.3),
        upright_edge_r=pic(1.0, "GA", "the four upright edges are rounded", 0.4),
        centre_behind_well=pic(0.7, "GC+GA", "middle of the lever at y 157.1, the well has its middle at 157.8", 0.5),
        pivot_below_panel=pic(11.5, "GB+GC+GD", "axis of the drum it turns with", 0.7),
        opening_w=B_WELL.w,
        opening_d=B_WELL.d,
    ),
    profile=dict(
        kind="two outlines",
        what="wide: seen from the front, x from the middle; narrow: seen from the end, y from the middle of the lever; z from the top face, the foot goes down to the drum",
        wide=[[-7.4, -2.4], [-7.35, 0], [-6.05, 10], [6.05, 10], [7.35, 0], [7.4, -2.4]],
        narrow=[[-2.8, -2.4], [-2.7, 8.8], [-1.85, 10], [1.85, 10], [2.7, 8.8], [2.8, -2.4]],
        base="top face of the case",
        c="photo",
        src="GA+GB+GC+GD+S9r",
        tol=0.5,
    ),
    material="plastic, black (est)",
    colour=C["lever"],
    finish="gloss black; long soft highlights on the bevels and on the drum",
    detail=[
        "Flat paddle with a plain flat top 3.7 mm deep, a bevel of 1.1 x 1.2 mm on both long upper edges and rounded upright edges.",
        "It stands on a drum of the same gloss black (its own piece here) which closes the well below it; the paddle runs down to the drum, 2.4 mm below the panel.",
        "At rest it stands upright. Pushed away from the player it stays (printed HOLD), pulled to the player it springs back when let go (printed ON).",
    ],
    motion=dict(
        kind="tilt",
        axis="x",
        range_deg=est(40, "20 degrees to each side; the drawings and renders show it tipped to the rear", 10),
        positions=3,
    ),
    refs=[
        ("BEACH", "both levers and drums close up in daylight"),
        ("MTOP", "used unit from above"),
        ("B09", "sister unit: both levers, drums and wells close up"),
        ("GA", "sister unit: lever and frame close up"),
        ("GB", "sister unit: both levers and drums"),
        ("GC", "sister unit from above: flat top and drum"),
        ("T_DECK", "lever and drum close up"),
        ("T_MIX", "both toggles from the front"),
        ("S9r", "width from behind"),
        ("U7", "well and lever, tipped to the rear"),
    ],
    build=[
        "Loft the paddle by the two outlines; round the upright edges by 1 mm.",
        "Join it to the drum and turn both about the axis of the drum, 11.5 mm below the panel.",
    ],
    unknown=["exact angle of each position"],
)
_drum = [
    [round(9.2 * math.sin(math.radians(10 * a)), 2), round(9.2 - 9.2 * math.cos(math.radians(10 * a)), 2)] for a in range(37)
]
P.part(
    "fx_drum",
    "Drum under the FX toggle",
    "other",
    dict(
        w=pic(15.5, "GC+GB", "seen in the well", 0.6),
        d=pic(18.4, "GB+GC+GD", "circle through its surface on three solved photos, radius 9.2", 0.8),
        h=pic(18.4, "GB+GC+GD", "full cylinder; only its upper part can be seen", 0.8),
    ),
    look=dict(type="drum"),
    dims=dict(
        radius=pic(9.2, "GB+GC+GD", "circle through its surface", 0.4),
        crown_below_panel=pic(2.3, "GB+GC+GD", "highest line of the drum", 0.5),
        axis_below_panel=pic(11.5, "GB+GC+GD", "2.3 + 9.2", 0.7),
    ),
    profile=dict(
        kind="outline_yz",
        what="circle seen from the end; y from the axis, height above its lowest line",
        pts=_drum,
        c="photo",
        src="GB+GC+GD",
        tol=0.4,
    ),
    material="plastic, black (est)",
    colour=C["lever"],
    finish="gloss black like the lever",
    detail=[
        "Cylinder lying along x under the lever; lever and drum are most likely one moulding.",
        "It stays the same when the lever tips, so the well never opens.",
    ],
    motion=dict(kind="tilt", axis="x", range_deg=est(40, "turns with the lever", 10)),
    refs=[
        ("B09", "sister unit: drum in front of the lever"),
        ("GC", "sister unit from above: drum on both sides of the lever"),
        ("GB", "sister unit: drums in the wells"),
        ("GD", "sister unit, low view"),
        ("T_DECK", "drum close up"),
    ],
    build=[
        "Cylinder along x, radius 9.2 mm, 15.5 mm wide.",
        "Only the upper third shows; close the well below it with a dark floor.",
    ],
    unknown=["what is below its axis"],
)
P.part(
    "fx_frame",
    "FX toggle frame",
    "plate",
    dict(w=B_FRAME.w, d=B_FRAME.d, h=est(0.3, "nearly level with the plate; it shows as a fine step", 0.3)),
    dims=dict(
        inner_w=top(20.03, "x 236.43 to 256.46"),
        inner_d=top(30.45, "y 142.64 to 173.09"),
        opening_w=B_FRAME.w,
        opening_d=B_FRAME.d,
        well_w=B_WELL.w,
        well_d=B_WELL.d,
        well_depth=pic(6.0, "T_DECK", "sloping black walls down to the drum", 2.0),
    ),
    look=dict(type="plate"),
    material="black plastic",
    colour=C["plate"],
    finish="satin, the ring in the tone of the brushed plate, the walls of the well black (#0b0b0c)",
    detail=[
        "Ring let into the brushed plate, a fine black groove 0.58 mm wide round it (x 235.85 to 236.43).",
        "The four walls of the well slope inwards and are black.",
    ],
    refs=[
        ("B09", "sister unit: ring, groove and sloping walls of the well"),
        ("U7", "three nested rectangles"),
        ("GA", "sister unit: ring, groove and well close up"),
        ("GC", "sister unit from above"),
        ("T_DECK", "frame and well close up"),
        ("T_MIX", "both frames from the front"),
    ],
    build=["Rectangular ring.", "Four sloping walls down to the drum."],
    unknown=["depth of the well"],
)
CAPW = [
    [-9.96, 1.31],
    [-9.73, 14.4],
    [-9.45, 15.6],
    [-9.0, 16.32],
    [9.0, 16.32],
    [9.45, 15.6],
    [9.73, 14.4],
    [9.96, 1.31],
    [-9.96, 1.31],
]
CAPN = [
    [-4.45, 1.31],
    [-3.16, 14.55],
    [-2.5, 15.8],
    [-1.2, 16.32],
    [1.2, 16.32],
    [2.5, 15.8],
    [3.16, 14.55],
    [4.45, 1.31],
    [-4.45, 1.31],
]
P.part(
    "fader_cap",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=top(19.8, "x 236.6 to 256.4"),
            d=top(9.0, "y 184.2 to 193.2"),
            h=fr(16.32, "top of the channel caps above the panel"),
            color=C["cap"],
            finish="satin",
            shape="fin",
            line=True,
            line_color=C["pointer"],
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=fr(1.31, "lower edge of the channel caps; 2.23 on the crossfader"),
        base_w=fr(19.92, "at the lower edge"),
        upper_w=fr(19.46, "just below the top edge"),
        top_w=fr(18.9, "top"),
        side_base_d=fr(8.9, "at the lower edge, read on the crossfader"),
        side_top_d=fr(6.32, "at 14.5 mm"),
        top_edge_r=fr(1.9, "rounded top seen from the end", 0.3),
        groove_w=top(2.0, "groove at both ends", 0.2),
        groove_depth=fr(0.4, "groove", 0.2),
        groove_len=top(5.0, "from each end towards the middle", 0.3),
        line_w=pic(1.1, "T_MIX", "white line in the groove, 1.05 to 1.2", 0.2),
    ),
    profile=dict(kind="two outlines", wide=CAPW, narrow=CAPN, base="top face of the case", c="drw", src="G9f", tol=0.2),
    material="plastic",
    colour=C["cap"],
    finish="satin black, white line",
    detail=[
        "Tall wedge: 8.9 mm thick at the foot, 6.3 mm near the top, top rounded.",
        "A white line lies in a shallow groove at both ends: 5 mm on the top and all the way down the end face; the middle of the top stays black.",
    ],
    motion=dict(kind="slide", travel_mm=top(45.0, "printed scale, y 188.7 to 233.7", 0.4)),
    mount="push fit on a flat metal tongue (est)",
    refs=[
        ("B09", "sister unit: channel caps and crossfader close up"),
        ("G9f", "wide and narrow outline"),
        ("U7", "plan with the grooves"),
        ("GB", "sister unit: channel caps close up"),
        ("GA", "sister unit: cap from the left"),
        ("T_MIX", "three caps from the front"),
        ("T_DECK", "two caps close up"),
        ("R_END", "sister unit"),
    ],
    build=[
        "Loft the foot rectangle to the top rectangle by the two outlines.",
        "Round the top.",
        "Cut the 2 mm groove at both ends and lay the white line into it.",
    ],
    unknown=["hole for the tongue"],
)
SADDLE = [
    [-8.72, 1.58],
    [-8.72, 4.1],
    [-7.4, 4.6],
    [-5.9, 6.0],
    [-4.6, 8.2],
    [-3.6, 10.6],
    [-2.8, 11.5],
    [-1.9, 11.66],
    [1.9, 11.66],
    [2.8, 11.5],
    [3.6, 10.6],
    [4.6, 8.2],
    [5.9, 6.0],
    [7.4, 4.6],
    [8.72, 4.1],
    [8.72, 1.58],
    [-8.72, 1.58],
]
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=top(20.04, "x 163.58 to 183.62"),
            d=top(17.45, "y 164.45 to 181.9"),
            h=fr(11.66, "ridge above the top face"),
            color=C["cap"],
            finish="satin",
            shape="saddle",
            line=True,
            line_color=C["pointer"],
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=fr(1.58, "lower edge"),
        upper_w=fr(19.66, "below the top edge"),
        top_w=fr(19.0, "top"),
        lip_top=fr(4.2, "both lips, z 60.6 and 60.9"),
        ridge_d=top(6.5, "ridge, y 169.9 to 176.4", 0.3),
        ridge_flat_d=top(2.3, "flat top between the grooves, y 172.0 to 174.3", 0.4),
        groove_w=top(1.9, "groove at both ends, y 172.2 to 174.1", 0.2),
        groove_len=top(5.0, "from each end towards the middle", 0.3),
    ),
    profile=dict(
        kind="outline_yz",
        what="side outline of the saddle, y from its centre (minus = rear), z above the top face",
        pts=SADDLE,
        c="photo",
        src="T_DECK+T_DECKR+T_MID+R_END+G9f",
        tol=0.4,
    ),
    material="plastic",
    colour=C["cap"],
    finish="satin black, white line",
    detail=[
        "Saddle: a narrow ridge across the middle, both sides hollowed down to low lips.",
        "White line in a groove at both ends of the ridge: 5 mm on the top and down the end face.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=top(45.05, "two drawn positions, also the printed scale 173.2 to 218.2", 0.3)),
    mount="push fit on a flat metal tongue (est)",
    refs=[
        ("B10", "sister unit: saddle and white line"),
        ("G9f", "outline from the front"),
        ("U7", "plan"),
        ("GA", "sister unit: saddle, grooves and white line close up"),
        ("GC", "sister unit from above"),
        ("T_DECK", "saddle outline close up"),
        ("T_DECKR", "right cap close up"),
        ("R_END", "cap from the side on the sister unit"),
    ],
    build=[
        "Extrude the side outline across the width.",
        "Taper the ends 0.2 mm, round the ends of the ridge.",
        "Cut the 1.9 mm groove at both ends and lay the white line into it.",
    ],
    unknown=["hole for the tongue"],
)
P.part(
    "fader_tongue",
    "Fader tongue",
    "other",
    dict(
        w=top(1.3, "channel faders: x 245.9 to 247.2", 0.2),
        d=top(3.7, "channel faders: y 232.0 to 235.7", 0.3),
        h=fr(6.27, "top of the tongue above the top face, z 62.8"),
    ),
    look=dict(type="metal tongue"),
    dims=dict(
        crossfader_w=fr(4.1, "x 303.4 to 307.5"),
        crossfader_top=fr(9.5, "z 66.0"),
        pitch_w=top(1.2, "x 173.1 to 174.3", 0.2),
        pitch_d=top(4.9, "y 193.3 to 198.2", 0.3),
    ),
    material="steel",
    colour=C["steel"],
    finish="bare metal",
    detail=[
        "Stands under the middle of the cap and goes up into it: only the lowest 1 to 2 mm can be seen between panel and cap (exploded maker picture).",
        "The drawing shows it bare at a second place of each fader.",
    ],
    refs=[("U7", "bare tongues in the slots"), ("G9f", "bare tongues from the front")],
    build=["Thin upright plate in the slot; only needed when a cap is taken off."],
    standard="fader_alps_rs6011_60",
)
P.part(
    "meter",
    "Main level meter, one column",
    "led",
    dict(
        w=top(4.9, "trough, x 268.0 to 272.9"),
        d=top(35.9, "trough, y 195.8 to 231.7"),
        h=est(0.1, "the windows lie at the floor of the trough", 0.1),
    ),
    look=dict(type="led_meter", style="bar windows"),
    dims=dict(
        opening_w=top(4.9, "trough, x 268.0 to 272.9"),
        opening_d=top(35.9, "trough, y 195.8 to 231.7"),
        opening_corner_r=est(0.2, "sharp corners", 0.2),
        leds_below_window_top=pic(1.45, "T_MIX+T_MID", "windows at the floor of the trough", 0.4),
        trough_depth=pic(1.4, "T_MIX+T_MID", "floor of the trough below the plate, 1.37 and 1.43", 0.4),
        floor_w=top(1.9, "floor: the walls slope at 45 degrees", 0.2),
        floor_d=top(32.9, "floor", 0.2),
        bar_between_windows=top(2.1, "plate colour", 0.1),
        window_w=top(1.9, "window"),
        window_d=top(4.9, "window"),
        window_pitch=top(7.0, "window to window", 0.1),
        window_count=top(5, "windows", 0.1),
    ),
    light=dict(
        colour="one white window at the rear end, four blue ones; so on the renders and, as far as they are lit, on photos of a playing unit",
        count=5,
    ),
    material="clear plastic windows at the floor of a trough in the plate",
    colour="#8a92a5",
    finish="windows blue-grey (#8a92a5) when off; bars between them and the walls in the colour of the plate, the rear end wall catches the light",
    refs=[
        ("B09", "sister unit, light off: blue-grey windows in the trough"),
        ("U7", "trough and five windows"),
        ("BEACH", "lit blue on a real unit"),
        ("MTOP", "used unit, lamps off"),
        ("TOP", "lit: one white, four blue"),
        ("CMIX", "lit, close up"),
        ("T_MIX", "sister unit: both columns with the light off"),
    ],
    build=["Trough with sloping walls.", "Five rectangular windows with emissive colour; the white ones are at the rear end."],
    unknown=["whether a window can change its colour"],
)

# ---- jog wheel -----------------------------------------------------------------------------------------------------------
# measured wall points: 76.2/-2.0 (eight pictures), 73.75/0, 71.96/1.84, 71.04/3.08, 70.35/4.59, 69.43/7.54, 69.12/9.57, 68.79/11.01, 68.52/12.64 (front drawing); a smooth curve through them
RIM = [
    [76.5, -3.5],
    [76.5, -2.3],
    [76.2, -2.0],
    [75.67, -1.6],
    [75.15, -1.2],
    [74.66, -0.8],
    [74.2, -0.4],
    [73.75, 0],
    [73.32, 0.4],
    [72.92, 0.8],
    [72.53, 1.2],
    [72.17, 1.6],
    [71.83, 2],
    [71.43, 2.5],
    [71.09, 3],
    [70.82, 3.5],
    [70.59, 4],
    [70.35, 4.6],
    [70.09, 5.3],
    [69.85, 6],
    [69.55, 7],
    [69.35, 8],
    [69.21, 9],
    [69.03, 10],
    [68.79, 11],
    [68.61, 12],
    [68.52, 12.64],
    [68.25, 13.17],
    [67.46, 13.89],
    [67.2, 14.15],
    [66.05, 14.15],
    [65.9, 13.9],
]
BUMP = [[68.79, 11.01], [69.1, 10.4], [72.55, 5.17], [73.35, 3.04], [73.83, 2.02], [74.6, 0]]
P.part(
    "jog_rim",
    "Jog wheel, side ring with finger bumps",
    "jog",
    dict(
        dia=top(153.0, "lowest edge of the flare; a second line at 152.4", 0.4),
        top_dia=fr(134.4, "top edge"),
        h=fr(14.15, "top edge above the top face"),
        recess_dia=top(160.05, "ring in the case", 0.15),
        hub_dia=top(39.9, "printed centre ring", 0.2),
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped",
        top_finish="satin",
        top_color=C["jog_plate"],
        rim_color=C["jog_rim"],
        hub_color=C["jog_plate"],
        scallops=27,
        scallop_len_mm=10.3,
        scallop_kind="raised finger bumps, not dents",
        top_ring=dict(inner_dia=127.0, outer_dia=131.8, color=C["jog_edge"], lit=False),
    ),
    dims=dict(
        opening_dia=top(158.55, "wall of the ring in the case", 0.2),
        dia_at_panel=fr(147.5, "at the level of the top face"),
        waist_dia=fr(137.6, "just below the top edge"),
        inner_lip_dia=top(132.1, "inner edge of the ring", 0.2),
        bump_count=top(27, "counted on the plan", 0.1),
        bump_pitch_deg=top(13.33, "360 / 27", 0.1),
        first_bump_deg=top(270, "one bump points to the left end; angle from the rear edge, clockwise from above", 0.5),
        bump_w=top(10.3, "plan, outer line of the fillet", 0.2),
        bump_w_inner=top(8.1, "plan, inner line of the fillet", 0.2),
        bump_cross_r=drw(
            5.3, "U7+G9f", "from the ridge 2.4 above the wall and the two lines of the fillet, 8.1 and 10.3 mm apart", 0.7
        ),
        bump_fillet_r=drw(1.4, "U7+G9f", "the same", 0.4),
        lower_edge_z=pic(
            -2.0,
            "ANGLE+T_DECK+T_DECKR+T_MID+T_MIX+R_REAR1+R_REAR2+GC",
            "end of the lit wall: r 75.9 and 2.0 below the top face fit 32 readings on eight pictures seen from 28 to 81 degrees",
            0.3,
        ),
        recess_line_dia=top(
            154.94, "one more circle between the ring and the wall of the recess; on photos this zone is black", 0.15
        ),
        bump_len_plan=top(6.6, "r 68.95 to 75.54", 0.2),
        bump_proud=fr(2.4, "at 5.2 mm above the panel", 0.3),
        gap_to_recess=top(2.8, "black ring between the lower edge and the wall of the recess", 0.3),
    ),
    profile=dict(kind="revolve", rz=RIM, base="top face of the case; the rim goes on below it", c="drw", src="G9f+U7", tol=0.2),
    material="plastic",
    colour=C["jog_rim"],
    finish="satin black",
    detail=[
        "The wall flares out in one smooth hollow curve: steep at the top, 45 degrees where it passes the panel, and on to a sharp edge 153 mm wide that lies 2 mm below the top face. Outside it a black gap of 2.8 mm to the wall of the recess.",
        "27 raised bumps shaped like a drop: a soft point at the top, widest 5 mm above the panel, a steep lower end that dies into the flare 0.8 to 1.2 mm below the top face (r 74.7 to 75.1). The ridge runs straight from r 69.1 at 10.4 mm to r 72.55 at 5.2 mm. They are bumps, not dents, although photos can fool the eye: both line drawings show the ridge outside the wall at every angle, and test renders of both versions match a real photo only with bumps.",
        "Across, a bump is a part of a circle of about 5.3 mm radius; a fillet of about 1.4 mm radius joins it to the wall (outer line 10.3 mm wide, inner line 8.1).",
        "The ring turns: the bumps stand at any angle on photos. Red gleams on its front in photos are reflections of the lit keys, not a lamp.",
        "Ridge of a bump, radius and height above the top face: " + ", ".join(f"{r:g} / {z:g}" for r, z in BUMP) + " mm.",
        "Width of a bump by height above the top face, outer line / inner line of the fillet: 11.0: 0 / 0; 10.4: 3.4 / 0; 9.5: 5.6 / 3.3; 8.5: 7.1 / 4.8; 7.5: 8.1 / 6.0; 6.5: 8.9 / 6.8; 5.5: 9.6 / 7.5; 4.6: 10.2 / 8.0; 3.5: 10.3 / 8.1; 2.5: 10.2 / 8.1; 1.5: 9.7 / 7.5; 1.0: 9.3 / 6.8; 0.5: 8.6 / 5.7; 0: 7.9 / 4.4 mm; then it closes round at the bottom.",
        "It stands in a sunk ring 160 mm wide.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("B10", "sister unit: bumps and flare close up"),
        ("U7", "plan with 27 bumps"),
        ("G9f", "side outline"),
        ("GA", "sister unit: wall and bumps, sharp close-up"),
        ("GD", "sister unit: low view of the wall"),
        ("T_DECK", "bumps close up"),
        ("R_REAR2", "bumps on the sister unit"),
        ("R_END", "both jogs from the side"),
    ],
    build=[
        "Revolve the profile.",
        "Bump: loft along the ridge line with half-elliptic cross-sections, 0 wide at the top point, 10.3 wide at 5 mm, cut off below by the flare; copy 27 times round the axis.",
        "Drop the plate into the top.",
        "Sunk ring in the case with a 0.75 mm bevel.",
    ],
    unknown=["what the ring looks like more than 2 mm below the panel"],
)
P.part(
    "jog_plate",
    "Jog wheel, touch plate",
    "jog",
    dict(dia=top(131.8, "plate, F4123", 0.15), h=est(1.0, "printed sheet let into the ring", 0.6)),
    dims=dict(
        edge_ring_inner_dia=drw(127.0, "V6", "black print inside the bright edge", 0.2),
        outer_ring_dia=drw(57.6, "U7", "fine printed ring", 0.2),
        outer_ring_inner_dia=drw(56.4, "U7", "fine printed ring", 0.2),
        tick_r_inner=drw(22.36, "V7", "mean of 120", 0.1),
        tick_r_outer=drw(25.94, "V7", "mean of 120", 0.1),
        tick_count=drw(120, "V7", "counted", 0.1),
        tick_wide_deg=drw(3.15, "V7", "every second one", 0.1),
        tick_thin_deg=drw(1.08, "V7", "the ones between", 0.1),
        inner_ring_outer_dia=drw(39.88, "V7", "F358", 0.1),
        inner_ring_inner_dia=drw(38.8, "V7", "F271", 0.1),
        emblem_dia=drw(33.4, "V7", "zone of the maker's emblem, leave blank", 0.3),
        centre_dot_dia=drw(6.3, "V7", "F273", 0.1),
        top_above_panel=fr(14.15, "level with the ring"),
    ),
    look=dict(type="jog_plate"),
    material="printed metal or plastic sheet",
    colour=C["jog_plate"],
    finish="gloss black; the centre print and the edge ring are bright metal that shines in a fan",
    maker_part="NP311MAR280",
    detail=[
        "Bright silver-white edge ring from 127.0 to 131.8 mm: not a light.",
        "Centre print from the outside in: a fine ring, 120 ticks (60 wide and 60 thin in turn, 3 degrees apart), a ring 0.54 mm wide, then the maker's emblem (leave blank) and a dot.",
        "The red tabs on some photos are pull tabs of the protective film, not parts.",
    ],
    refs=[
        ("DSPK", "both plates from above"),
        ("MTOP", "used unit from above"),
        ("CDECK", "plate from above"),
        ("B10", "plate of the sister unit: bright metal edge, black field"),
        ("V7", "centre print"),
        ("U7", "rings"),
        ("GA", "plate of the sister unit close up"),
        ("GC", "plate of the sister unit from above: fan of light in the metal print"),
        ("T_DECK", "plate at an angle"),
        ("R_REAR1", "plate of the sister unit: metal print"),
    ],
    build=[
        "Flat disc 131.8 mm, level with the ring.",
        "Texture: black field 127.0 mm, bright edge, rings and 120 ticks by the numbers; centre emblem blank.",
        "Give the bright print a radial anisotropic metal finish.",
    ],
    unknown=["thickness", "metal or plastic"],
)

# ---- speakers (behind the grilles) ---------------------------------------------------------------------------------------
P.part(
    "speaker_round",
    "Round speaker driver",
    "other",
    dict(
        dia=pic(46.5, "EXPL", "outer edge of the round frame, laid flat with the solved camera", 0.8),
        h=pic(17.9, "EXPL", "front of the frame to the back of the magnet, from both sides of the picture", 1.5),
    ),
    look=dict(type="speaker"),
    dims=dict(
        cone_dia=pic(25.0, "EXPL", "flat dark cone", 0.6),
        surround_inner_dia=pic(25.4, "EXPL", "rubber roll", 0.6),
        surround_outer_dia=pic(36.4, "EXPL", "rubber roll", 0.6),
        step_ring_dia=pic(39.4, "EXPL", "step in the frame round the roll", 0.6),
        lug_circle_dia=pic(48.4, "EXPL", "four screw holes, 45 degrees from the axes", 0.5),
        lug_r=pic(3.2, "EXPL", "round lugs", 0.4),
        lug_hole_dia=pic(2.9, "EXPL", "holes", 0.3),
        frame_thickness=pic(2.9, "EXPL", "edge of a lug", 0.5),
        magnet_dia=pic(27.0, "EXPL", "pot behind the basket", 1.5),
        tilt_deg=pic(52, "EXPL", "leans back: 0 would face the front, 90 up; 51.8 for the wall and 52.2 for the driver", 2),
        screw_count=pic(4, "EXPL", "lugs", 0.1),
    ),
    material="black plastic or steel frame, rubber surround, polymer cone",
    colour="#151516",
    finish="satin frame, matt rubber roll, matt flat cone",
    refs=[
        ("EXPL", "both drivers lifted out"),
        ("EXPL2", "drivers and screws"),
        ("SPKBAN", "driver behind the grille"),
        ("P_FRONT", "driver seen through the grille"),
    ],
    build=[
        "Round frame 46.5 mm with four lugs on a 48.4 mm circle.",
        "Half-round rubber roll from 25.4 to 36.4 mm, flat cone 25 mm inside it, about 1 mm lower than the frame.",
        "Basket with windows behind it, then the pot 27 mm wide; 17.9 mm deep in all.",
        "Screw it to the sloping wall behind the bend of the grille, leaning back 52 degrees.",
    ],
    unknown=["maker and model", "power and impedance"],
)
P.part(
    "speaker_square",
    "Square speaker driver",
    "other",
    dict(
        w=pic(42.8, "EXPL+P_FRONT", "frame: 42.9 on the lifted driver, 42.8 seen through the grille", 0.5),
        hgt=pic(42.8, "EXPL+P_FRONT", "as wide as high", 0.5),
        d=pic(14.0, "EXPL", "front of the cone to the back of the magnet, from both sides of the picture", 1.8),
    ),
    look=dict(type="speaker"),
    dims=dict(
        corner_r=pic(3.2, "EXPL", "corners", 0.5),
        screw_pitch=pic(34.9, "EXPL+P_FRONT", "four screws, the same both ways; 35.2 and 34.7", 0.4),
        screw_pocket_dia=pic(5.4, "EXPL", "sunk round pocket for each head", 0.4),
        screw_hole_dia=pic(3.0, "EXPL", "hole in the pocket", 0.3),
        frame_thickness=pic(2.9, "EXPL", "edge", 0.3),
        groove_dia=pic(38.6, "EXPL", "fine ring in the frame", 0.5),
        surround_outer_dia=pic(36.4, "EXPL", "rubber roll", 0.5),
        surround_inner_dia=pic(25.2, "EXPL", "rubber roll; 24.3 on the front picture", 0.6),
        cone_dia=pic(24.7, "EXPL", "flat cone", 0.5),
        cone_above_frame=pic(1.6, "EXPL", "the cone stands out of the frame", 0.5),
        body_dia=pic(34, "EXPL", "round body behind the frame", 1.5),
        pocket_w=pic(60.5, "FRONT", "dark recess round it, x 117.0 to 177.5", 1.0),
    ),
    material="black frame, rubber surround, polymer cone",
    colour="#151516",
    finish="satin frame, matt cone",
    refs=[
        ("EXPL", "both drivers lifted out"),
        ("P_FRONT", "frame, rings and screws through the grille"),
        ("EXPL2", "drivers and screws"),
        ("SPKBAN", "driver behind the grille"),
    ],
    build=[
        "Square frame 42.8 mm, 2.9 thick, corners 3.2 mm round, a screw in a 5.4 mm pocket in each corner.",
        "Half-round rubber roll from 25.2 to 36.4 mm, flat cone inside it.",
        "Round body 34 mm behind it.",
        "Screw it upright to the wall at y 273.1; its frame then stands 7 mm behind the front part of the grille.",
    ],
    unknown=["maker and model", "power and impedance"],
)
P.part(
    "speaker_screw",
    "Speaker screw",
    "screw",
    dict(dia=pic(4.8, "P_FRONT", "ring round the screw behind the grille", 0.5), h=est(2.0, "usual pan head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1c",
    finish="black, cross recess",
    standard="screw_pan_phillips_iso7045",
    refs=[
        ("EXPL2", "four screws above each driver"),
        ("EXPL", "screws and drivers"),
        ("P_FRONT", "screws of the square driver through the grille"),
    ],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)

# ---- front parts ---------------------------------------------------------------------------------------------------------
P.part(
    "jack_635",
    "6.35 mm jack, front",
    "socket",
    dict(
        dia=fr(10.74, "outer circle of the black collar, F2352"),
        hole_dia=fr(6.4, "opening for the plug"),
        protrude=pic(
            0.5,
            "T_MIX",
            "edge of the bright ring against the print beside it, solved with the leaning front: 0.66 and 0.24 out of the wall; EXPL reads .7",
            0.3,
        ),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        bright_ring_dia=pic(
            9.05,
            "D_FRONT+T_MIX",
            "9.03 and 9.06 on the 2021 unit, 9.15 on the Pro+; the renders paint the whole 10.7 mm bright",
            0.15,
        ),
        mouth_behind_front=pic(0.4, "T_MIX", "the dark mouth lies 0.75 and 1.15 mm behind the bright edge", 0.3),
    ),
    material="black plastic collar, polished metal bush, black inside",
    colour=C["nickel"],
    finish="bush polished, collar satin black",
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
    detail=[
        "Real unit: a black collar 10.7 mm wide stands about half a millimetre out of the front; in it a bright metal bush 9 mm wide that falls in a smooth cone to the 6.4 mm hole.",
        "Behind the cone the hole is glossy black at once; two short bright marks at the top just inside it are lamp reflections or contact springs (not decided, not modelled).",
        "Maker renders show the whole 10.7 mm ring bright and no collar; follow the photo.",
        "Two the same: headphones on the left, microphone on the right.",
    ],
    refs=[
        ("T_MIX", "both jacks close up on a real unit: black collar, bright bush"),
        ("D_FRONT", "sister unit: both jacks straight on"),
        ("B08", "sister unit: both jacks"),
        ("G9f", "rings"),
    ],
    build=[
        "Black collar ring with a rounded front edge.",
        "Bright bush in it: small rounded lip, then a cone down to the 6.4 mm hole.",
        "Glossy black tube behind it, 14 mm deep (depth not measured).",
    ],
)
P.part(
    "jack_35",
    "3.5 mm headphone jack",
    "socket",
    dict(
        dia=fr(6.42, "outer ring, F2353"),
        hole_dia=fr(3.6, "opening for the plug"),
        protrude=pic(0.65, "T_MIX+EXPL", "the ring moves against the print between the two pictures", 0.3),
    ),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(ring_inner_dia=fr(4.39, "inner bevel")),
    material="metal bush",
    colour=C["nickel"],
    finish="polished metal",
    standard="jack_3_5_thread_lumberg_1503_09",
    refs=[
        ("G9f", "rings"),
        ("D_FRONT", "sister unit: jack straight on, bright ring"),
        ("B08", "sister unit"),
        ("T_MIX", "jack close up on the Pro+: thinner bright rings"),
    ],
    build=["Ring with a bevel inside, dark 3.6 mm hole."],
)
P.part(
    "mic_knob",
    "MIC level knob",
    "knob",
    dict(
        dia=fr(10.48, "knurled body; 10.25 on the photo T_MIX"),
        protrude=pic(
            6.64, "T_MIX+U7", "its face lies at y 289.7 on the solved photo, the wall there at 283.12; the plan shows 290.5", 0.4
        ),
    ),
    look=dict(type="knob", style="fluted", body_color=C["knob"], cap_color="#2a2b2d", pointer_color=C["pointer"]),
    dims=dict(
        ring_dia=pic(
            12.3, "D_FRONT+T_MIX", "dark opening in the front face: 12.34 on the 2021 unit, 12.2 on the Pro+; drawn 11.92", 0.2
        ),
        face_dia=fr(8.52, "flat face"),
        chamfer=top(1.1, "edge of the face"),
        pointer_w=fr(0.92, "line"),
        pointer_len=fr(4.06, "z 31.44 to 35.5"),
    ),
    profile=dict(
        kind="revolve",
        rz=[[5.24, 0], [5.24, 5.54], [4.26, 6.64], [0, 6.64]],
        base="front face of the case; the axis points to the player",
        c="drw",
        src="U7+G9f",
        tol=0.2,
    ),
    material="plastic",
    colour=C["knob"],
    finish="satin black, face spun, white line",
    detail=[
        "Round side with a very fine straight knurl (lines about 0.23 mm apart in the drawing); on photos it looks smooth.",
        "Glossy bevel round a satin face; the white line runs over the bevel to 1.2 mm short of the centre, not down the side.",
        "The maker renders of 2021 show a black line, the photos a white one.",
    ],
    motion=dict(kind="rotate", axis="y", range_deg=fr(300, "the marks MIN and MAX stand at about 5 and 7 o'clock", 15)),
    refs=[
        ("G9f", "rings and pointer"),
        ("U7", "stands 6.6 mm out of the front"),
        ("T_MIX", "knob close up: knurl, bevel, white line"),
        ("D_FRONT", "sister unit: knob straight on"),
        ("B08", "sister unit: knob"),
        ("FRONT", "knob straight on"),
    ],
    build=[
        "Revolve the profile, axis to the front.",
        "Very fine straight knurl on the side as a bump map.",
        "White line on the face and over the bevel.",
        "Round opening 12.3 mm wide in the front face, so a dark gap of 0.9 mm shows round its foot.",
    ],
)

# ==== REAR: sockets (sizes here, places further down) =======================================================================
P.part(
    "xlr_male",
    "XLR output, male",
    "socket",
    dict(
        dia=rr(22.03, "outer ring, F704"),
        protrude=pic(
            0.2, "R_REAR1", "level with the wall: on the real wall laid flat its ring does not move down against the print", 0.5
        ),
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        wall_hole_dia=pic(22.5, "D_REAR+R_REAR1", "hole in the wall, a thin dark gap round the shell", 0.3),
        inner_dia=rr(16.4, "opening; 16.4 on D_REAR too"),
        notch_dia=pic(
            2.2,
            "D_REAR+GR",
            "round index notch in the edge of the opening, upper right, its middle 8.3 from the centre at 45 degrees",
            0.4,
        ),
        contact_w=pic(
            1.5, "D_REAR", "light metal ground contact under the lower pin, 0.6 to the left of the middle, 6.9 below it", 0.3
        ),
        contact_h=pic(1.1, "D_REAR", "the same", 0.3),
        pin_dia=rr(2.39, "pins"),
        pin_spread_x=rr(8.12, "left to right pin"),
        pin_low_z=rr(3.95, "third pin below the centre"),
        well_depth=est(12.0, "standard XLR shell", 2),
    ),
    material="black plastic shell, gold pins",
    colour="#121213",
    finish="satin black, gold pins",
    standard="xlr_male_pcb_neutrik_a",
    detail=[
        "Round black shell without a square flange, held by two black screws at the upper left and lower right (seen from behind); the heads touch its rim.",
        "Seen on real units: a flat outer ring, a small round index notch in the edge of the opening at the upper right, gold pins with round tips, and right under the lower pin a black slot (2.6 x 2.3 mm) with a light metal ground contact in it.",
        "The floor of the shell carries small raised signs of the socket maker; leave them out.",
    ],
    refs=[
        ("S9r", "rings, pins and screws"),
        ("D_REAR", "sister unit: both sockets straight on, notch and ground contact"),
        ("GR", "sister unit: both sockets close up"),
        ("B18", "sister unit: both sockets"),
        ("REAR", "both sockets straight on"),
        ("R_REAR1", "both sockets on the sister unit"),
    ],
    build=[
        "Ring 22.0 / 16.4 mm, level with the wall in a 22.5 mm hole.",
        "Round notch 2.2 mm wide in the edge of the opening at the upper right.",
        "Three gold pins 2.4 mm: two level with the centre 4.06 mm to each side, one 3.95 mm below.",
    ],
)
P.part(
    "xlr_screw",
    "Screw of the XLR socket",
    "screw",
    dict(
        dia=pic(5.9, "D_REAR+T_REAR+R_REAR1", "four heads on both units; the drawing shows 5.3", 0.2),
        h=est(1.8, "usual pan head", 0.5),
    ),
    look=dict(type="screw"),
    dims=dict(cross_w=pic(3.2, "D_REAR+R_REAR1", "cross recess; drawn 4.0", 0.3)),
    material="steel",
    colour="#1a1a1b",
    finish="black, slightly glossy, cross recess",
    standard="screw_pan_phillips_iso7045",
    refs=[
        ("D_REAR", "sister unit: four heads straight on"),
        ("GR", "sister unit: black heads close up"),
        ("S9r", "four heads"),
        ("REAR", "heads close up"),
        ("R_REAR1", "black heads on the real unit"),
    ],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
P.part(
    "rca_white",
    "RCA output, white insert (left)",
    "socket",
    dict(dia=rr(8.65, "barrel"), protrude=top(5.3, "y -5.30")),
    look=dict(type="socket", style="rca_white"),
    dims=dict(
        insert_dia=rr(6.3, "coloured insert"),
        pin_hole_dia=rr(4.07, "dark hole"),
        collar_y=top(4.22, "a line round the barrel; from here the edge is rounded to the front", 0.2),
        front_flat_dia=top(6.7, "flat front ring between the rounded edges; the bright rim on the photo is 7.5 wide", 0.3),
    ),
    material="gold-coloured barrel, plastic insert",
    colour=f'{C["gold"]} barrel, #e8e8e8 insert',
    finish="polished",
    standard="rca_jack_pcb_single_kycon_klpx",
    refs=[
        ("S9r", "three circles each"),
        ("U7", "stands 5.3 mm out"),
        ("GR", "sister unit close up: gold barrels, dished inserts"),
        ("D_REAR", "sister unit straight on"),
        ("REAR", "red and white inserts"),
        ("R_REAR1", "sister unit close up"),
    ],
    build=["Barrel 8.65 mm, 5.3 mm out of the wall, coloured ring 6.3 mm, dark hole 4.07 mm."],
)
twin(
    "rca_white",
    "rca_red",
    "RCA output, red insert (right)",
    colour=f'{C["gold"]} barrel, #c8202a insert',
    look=dict(type="socket", style="rca_red"),
    same_as="rca_white with a red insert",
)
P.part(
    "sd_slot",
    "SD card slot",
    "socket",
    dict(
        w=rr(28.99, "recess, F745"),
        hgt=rr(6.1, "recess, F745"),
        recess=pic(
            1.5, "R_REAR1", "the inner edge of the lower bevel shows 1.1 mm higher than drawn, seen from above at 36 degrees", 0.6
        ),
    ),
    look=dict(type="socket", style="sd"),
    dims=dict(slot_w=rr(24.96, "slot, x 174.76 to 199.73"), slot_h=rr(3.0, "slot, z 10.95 to 14.0"), corner_r=rr(2.13, "F745.r")),
    material="opening in the case, metal holder inside",
    colour="#0a0a0b",
    finish="satin",
    standard="sd_card_slot",
    detail=["The drawing shows a card in it that stands 2.9 mm out; the real photo shows it empty."],
    refs=[
        ("S9r", "recess and slot"),
        ("GR", "sister unit: empty slot in its recess close up"),
        ("D_REAR", "sister unit straight on"),
        ("REAR", "slot with a card"),
        ("R_REAR1", "empty slot on the real unit"),
    ],
    build=["Bevelled recess with 2.1 mm corners, slot 25 x 3 mm in it."],
    unknown=["depth behind the slot"],
)
P.part(
    "usb_a",
    "USB type A socket",
    "socket",
    dict(
        w=pic(14.15, "R_REAR1", "metal shell over its flared lips; the same on both sockets", 0.3),
        hgt=pic(6.6, "R_REAR1", "metal shell over its flared lips", 0.3),
        recess=pic(0.5, "R_REAR1", "the lips sit 0.4 mm too high for the wall plane, so they lie behind it", 0.3),
    ),
    look=dict(type="socket", style="usb_a"),
    dims=dict(
        opening_w=rr(15.06, "dark opening in the case, x 125.9 to 140.96; 15.1 on the photo"),
        opening_h=rr(7.55, "dark opening in the case, z 11.23 to 18.78; 7.8 on the photo"),
        lip_w=pic(0.65, "R_REAR1", "visible width of the bent lip", 0.2),
        spring_gap=pic(5.9, "R_REAR1", "two contact springs in the lower wall, middle to middle", 0.4),
        spring_w=pic(2.0, "R_REAR1", "one spring", 0.4),
    ),
    material="nickel-plated steel shell, black tongue",
    colour="#a9a7a0",
    finish="bright metal",
    standard="usb_a_receptacle",
    detail=[
        "The shell has four lips bent outwards; its corners are cut at 45 degrees, so it reads as a thin eight-sided frame with a dark gap round it.",
        "Black tongue in the upper half, two bright springs in the lower wall.",
    ],
    refs=[
        ("S9r", "two openings"),
        ("GR", "sister unit: both sockets close up"),
        ("D_REAR", "sister unit straight on"),
        ("REAR", "both sockets straight on"),
        ("R_REAR1", "sister unit close up: lips, tongue, springs"),
    ],
    build=[
        "Opening 15.1 x 7.6 mm in the case.",
        "Shared USB-A socket behind it: inside 12.5 x 5.12 mm, lips flared to 14.15 x 6.6 mm, 0.5 mm behind the wall.",
    ],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=pic(11.7, "R_REAR1", "metal face", 0.3),
        hgt=pic(10.9, "R_REAR1", "metal face", 0.3),
        recess=pic(0.9, "R_REAR1", "the face sits 0.65 mm too high for the wall plane, so it lies behind it", 0.4),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_w=rr(12.6, "opening in the case, x 103.95 to 116.55"),
        opening_h=rr(11.31, "opening in the case, z 10.76 to 22.07"),
        rim_w=pic(0.9, "R_REAR1", "metal beside the black insert, left and right", 0.2),
        rim_low=pic(1.1, "R_REAR1", "metal under the black insert", 0.3),
    ),
    material="nickel-plated steel shell, black plastic insert",
    colour="#a9a7a0",
    finish="bright metal, black insert",
    standard="usb_b_receptacle",
    detail=[
        "A metal face with a large hole whose two upper corners are cut at 45 degrees; the black insert with the real socket opening and tongue shows in it."
    ],
    refs=[
        ("S9r", "opening"),
        ("GR", "sister unit: metal face and black insert close up"),
        ("D_REAR", "sister unit straight on"),
        ("REAR", "socket straight on"),
        ("R_REAR1", "sister unit close up: metal face, black insert"),
    ],
    build=[
        "Opening 12.6 x 11.3 mm in the case.",
        "Metal face 11.7 x 10.9 mm, 0.9 mm behind the wall, rim 0.9 mm; black insert with the shared USB-B opening (8.45 x 7.78 mm) and tongue.",
    ],
)
P.part(
    "restraint_clamp",
    "Cable clamp for the power lead",
    "other",
    dict(w=rr(9.15, "x 86.58 to 95.73"), hgt=rr(18.43, "z 5.75 to 24.18"), protrude=top(4.7, "y -4.7")),
    look=dict(type="clamp"),
    material="black plastic or painted metal",
    colour="#111112",
    finish="satin black",
    detail=["Bracket with a round upper end; its lower part folds round and holds the lead when the screw is tightened."],
    refs=[
        ("S9r", "outline from behind"),
        ("U7", "outline from above"),
        ("GR", "sister unit: clamp in use, holding the lead"),
        ("D_REAR", "sister unit straight on"),
        ("B18", "sister unit close up"),
        ("REAR", "clamp straight on"),
        ("R_REAR1", "sister unit close up"),
    ],
    build=["Plate 9.15 mm wide with a round top, 4.7 mm out of the wall.", "Loop for the lead at the lower end, z 5.8 to 10."],
    unknown=["shape behind the screw"],
)
P.part(
    "restraint_screw",
    "Knurled screw of the clamp",
    "screw",
    dict(dia=rr(8.0, "knurled head"), h=top(6.2, "head, y -3.3 to -9.5")),
    look=dict(type="screw", style="knurled"),
    dims=dict(
        face_dia=rr(6.95, "inside the bevel"), stands_out=top(9.5, "end of the head from the wall"), axis_z=rr(17.82, "centre")
    ),
    material="nickel-plated brass or steel",
    colour=C["nickel"],
    finish="fine straight knurl, face turned; bright on the 2021 unit, dark nickel on the Pro+",
    standard="ground_terminal_knurled_din464_m4",
    refs=[
        ("S9r", "head from behind"),
        ("U7", "knurled head from above"),
        ("GR", "sister unit: knurled head close up"),
        ("D_REAR", "sister unit straight on: silver head"),
        ("REAR", "head straight on"),
        ("R_REAR1", "sister unit close up"),
    ],
    build=["Cylinder with a straight knurl, 0.5 mm bevel at the face."],
    unknown=["thread"],
)
P.part(
    "dc_jack",
    "DC power socket",
    "socket",
    dict(
        w=rr(9.63, "black block; 9.55 on the photo"),
        hgt=rr(11.66, "black block; 11.8 on the photo"),
        recess=est(0.1, "level with the wall", 0.1),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=rr(6.26, "opening"),
        hole_above_middle=rr(1.02, "centre of the opening above the middle of the block"),
        pin_dia=est(2.5, "the two usual pins are 2.1 and 2.5 mm; 19 V packs mostly use 2.5", 0.5),
    ),
    material="black plastic block, metal pin",
    colour="#0d0d0e",
    finish="satin",
    refs=[
        ("S9r", "block and opening"),
        ("D_REAR", "sister unit straight on"),
        ("B18", "sister unit close up"),
        ("REAR", "socket straight on"),
        ("R_REAR1", "sister unit close up"),
    ],
    build=["Rectangular black block level with the wall, round 6.3 mm opening 1 mm above its middle, bright pin inside."],
    unknown=["pin size"],
)
P.part(
    "power_button",
    "Power button",
    "button",
    dict(dia=rr(9.28, "body, x 56.71 to 65.99"), protrude=top(5.4, "y -5.40")),
    look=dict(type="button", style="metal round_icon", cap_icon="power", cap_color="#c3c5c8"),
    dims=dict(
        ring_dia=rr(10.76, "edge of the opening"),
        face_dia=top(8.02, "flat face"),
        chamfer=top(0.55, "edge of the face"),
        icon_dia=pic(4.0, "R_REAR1", "power sign on the real unit; drawn 4.77", 0.4),
    ),
    profile=dict(
        kind="revolve",
        rz=[[4.64, 0], [4.5, 4.86], [4.01, 5.4], [0, 5.4]],
        base="rear wall; the axis points backwards",
        c="drw",
        src="U7",
        tol=0.15,
    ),
    material="plastic or metal, silver",
    colour="#c3c5c8",
    finish="satin silver, sign engraved",
    motion=dict(kind="press", axis="y", travel_mm=est(0.7, "soft power key", 0.5)),
    refs=[
        ("S9r", "rings and sign"),
        ("U7", "side outline"),
        ("D_REAR", "sister unit straight on"),
        ("B18", "sister unit close up"),
        ("REAR", "button straight on"),
        ("R_REAR1", "sister unit close up"),
    ],
    detail=[
        "On the one sharp photo of the real rear it stands out 3.7 to 5.0 mm, a little less than drawn; it may be pressed there."
    ],
    build=["Revolve the profile, axis to the rear.", "Engrave the power sign 4 mm wide.", "Dark gap 0.7 mm wide round it."],
)
P.part(
    "charging_led",
    "CHARGING lamp",
    "led",
    dict(
        dia=photo(
            4.9, "DCHARGE+MREAR", "4.8 and 4.9 on two real units; 5.3 with its dark edge on the straight maker picture", 0.4
        ),
        h=est(0.8, "low dome in front of the wall", 0.5),
    ),
    look=dict(type="lamp", style="round dome"),
    dims=dict(opening_dia=photo(5.3, "REAR", "dark edge round the lamp", 0.4)),
    material="clear red plastic",
    colour="#5a1014",
    finish="gloss; dark red when off",
    light=dict(
        colour=C["red"], where="the whole dome; lit while the battery charges, off when it is full (guide p.9, number 10)"
    ),
    refs=[
        ("CREAR", "lit red"),
        ("REAR", "place, straight on"),
        ("DCHARGE", "real unit"),
        ("MREAR", "used unit"),
        ("S9r", "word and lamp"),
    ],
    detail=["Only the battery model has it: it sits 19.9 mm to the outside of the power button, under the word CHARGING."],
    build=["Round hole 5.3 mm, clear red dome 4.9 mm wide in it."],
    unknown=["how far the dome stands out"],
)
P.part(
    "rear_vent",
    "Vent slot in the rear wall",
    "other",
    dict(w=rr(1.5, "one slot"), hgt=rr(8.45, "z 39.79 to 48.24"), depth=est(2.0, "wall of the case", 0.7)),
    look=dict(type="vent", style="slot"),
    dims=dict(count=rr(26, "slots counted", 0.1), pitch=rr(6.5, "slot to slot", 0.05)),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    refs=[
        ("S9r", "26 slots"),
        ("GR", "sister unit: all 26 slots"),
        ("D_REAR", "sister unit straight on"),
        ("REAR", "slots straight on"),
        ("R_REAR1", "sister unit close up"),
    ],
    detail=["Photos read 1.75 to 1.95 mm across the slightly rounded edges of a slot; the clear width is the drawn 1.5."],
    build=["Cut 26 slots with round ends through the wall, edges rounded about 0.2 mm."],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
cx, cy = float(W) / 2, float(D) / 2
P.place("case", "body", cx, cy, FOOT)
P.place("bottom_tray", "tray", cx, cy, FOOT)
P.place(
    "mixer_plate",
    "mixer.plate",
    top(283.0, "x 195.2 to 370.8"),
    top(199.18, "y 114.5 to 283.86"),
    FOOT,
    note="z is the lower edge of its front face; the top lies level with the decks",
)
P.place("grille_left", "grille_left", top(100.73, "x 6.55 to 194.9"), top(258.16, "y 232.45 to 283.86"), fr(6.0, "lower edge"))
P.place(
    "grille_right",
    "grille_right",
    top(465.2, "x 371.0 to 559.4"),
    top(258.16, "y 232.45 to 283.86"),
    fr(6.0, "lower edge"),
    note="mirror image of the left one",
)
P.place("screen_glass", "mixer.screen_glass", top(282.9, "x 196.0 to 369.8"), top(58.95, "y 3.4 to 114.5"), H - 1.1)
for i, fx in enumerate((39.35, 283.3, 527.0)):
    for j, fy in enumerate((23.6, 257.5)):
        P.place(
            "foot",
            f'foot_{"lcr"[i]}{("rear", "front")[j]}',
            pic(fx, "T_BOTTOM", "centre of the foot", 0.3),
            pic(fy, "T_BOTTOM", "centre of the foot", 0.3),
            0 if i != 1 else fr(0.47, "the middle feet end above the desk", 0.15),
            parent="tray",
        )
# wells: centre, width, height of the screw head above the desk (seen only in number 2, 7, 8, 11 and 12)
WELL_AT = [
    (376.5, 13.5, 9.15, 11),
    (239.8, 9.4, 6.75, 5),
    (367.0, 120.8, 9.15, 11),
    (199.6, 120.7, 9.15, 11),
    (366.9, 227.1, 9.15, 11),
    (200.6, 227.0, 9.15, 11),
    (369.9, 272.2, 8.1, 11),
    (196.55, 272.1, 8.1, 11),
    (8.9, 9.1, 9.15, 19),
    (557.1, 9.1, 9.15, 19),
    (8.9, 273.9, 8.1, 19),
    (557.1, 273.9, 8.1, 19),
    (11.2, 117.3, 7.45, 33),
    (11.2, 164.4, 7.45, 33),
    (554.8, 117.3, 7.45, 33),
    (554.8, 164.4, 7.45, 33),
]
for i, (sx, sy, dia, sz) in enumerate(WELL_AT):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        pic(sx, "T_BOTTOM", "centre of the well", 0.25),
        pic(sy, "T_BOTTOM", "centre of the well", 0.25),
        (
            pic(
                sz,
                "T_BOTTOM",
                "the head sits nearly at the opening" if i == 1 else "head about 9 mm deep, read from the light on it",
                3,
            )
            if i in (1, 6, 7)
            else est(
                sz,
                "deep in the well, too dark to see" if i not in (10, 11) else "the head can be seen, its depth cannot be read",
                5,
            )
        ),
        parent="tray",
        face="bottom",
        note=f"well {dia:g} mm wide"
        + (", in the ceiling of the hand grip" if i > 11 else ", in the hollow end" if i > 7 else ""),
    )
for part, lx, ly in (("rating_label", 334.75, 200.98), ("fcc_label", 258.0, 208.65), ("serial_label", 202.93, 199.55)):
    P.place(
        part,
        part,
        pic(lx, "T_BOTTOM", "middle of the label", 0.3),
        pic(ly, "T_BOTTOM", "middle of the label", 0.3),
        FOOT,
        parent="tray",
        face="bottom",
    )
for s, m in (("left", 0), ("right", 1)):
    X = lambda x: 566 - x if m else x
    P.place(
        "speaker_round",
        f"{s}.speaker_round",
        pic(X(65.4), "EXPL", "centre of the hole and of the driver, both sides fitted at once", 0.8),
        pic(262.1, "EXPL", "middle of the front of the frame", 1.0),
        pic(40.4, "EXPL", "middle of the front of the frame", 1.0),
        axis=(0, 0.6157, 0.788),
        note="x, y, z are the middle of the front of its frame; it faces up and forward, 52 degrees above the front",
    )
    P.place(
        "speaker_square",
        f"{s}.speaker_square",
        pic(X(147.7), "EXPL+P_FRONT", "centre of the frame, 147.6 and 148.0", 0.5),
        pic(276.0, "EXPL", "front of the frame: 2.9 mm in front of its wall", 1.0),
        pic(33.0, "EXPL+P_FRONT", "centre of the frame, 32.7 and 33.2", 0.6),
        face="front",
        note="y is the front of its frame, z its centre",
    )
    for i, (u, v) in enumerate(((-17.45, 50.45), (17.45, 50.45), (-17.45, 15.55), (17.45, 15.55))):
        P.place(
            "speaker_screw",
            f"{s}.speaker_square_screw_{i + 1}",
            pic(X(147.7) + u, "EXPL+P_FRONT", "corner of the frame", 0.5),
            pic(275.0, "EXPL", "floor of the pocket", 1.0),
            pic(v, "EXPL+P_FRONT", "corner of the frame", 0.6),
            face="front",
        )
    for i, (u, v) in enumerate(((-17.1, 17.1), (17.1, 17.1), (-17.1, -17.1), (17.1, -17.1))):
        P.place(
            "speaker_screw",
            f"{s}.speaker_round_screw_{i + 1}",
            pic(X(65.4) + u, "EXPL", "hole in the lug", 0.7),
            pic(round(262.1 - 0.788 * v, 1), "EXPL", "hole in the lug", 1.0),
            pic(round(40.4 + 0.616 * v, 1), "EXPL", "hole in the lug", 1.0),
            axis=(0, 0.6157, 0.788),
            note="points the same way as the driver",
        )

# ---- placement: decks (the right deck repeats the left one at +369.49 mm; the parts round the screen are mirrored) -----------
for s, m, n in (("deck_left", 0, 1), ("deck_right", 1, 2)):
    dx = float(DX) * m
    at = lambda b: (b.x + (DX if m else 0), b.y)
    pt = lambda x, y, how: (top(x, how) + (DX if m else 0), top(y, how))
    P.put("jog_rim", f"{s}.jog", pt(98.25, 101.13, "centre of 12 circles"), s, f"Jog wheel, deck {n}", manual_ref="top 21")
    P.place(
        "jog_plate",
        f"{s}.jog_plate",
        top(98.25, "centre") + (DX if m else 0),
        top(101.13, "centre"),
        H + 13.15,
        parent=f"{s}.jog",
    )
    P.put(
        "key_scratch",
        f"{s}.scratch",
        pt(22.7, 159.7, "centre of the key"),
        s,
        "Scratch mode",
        cap_text="SCRATCH",
        light=C["white"],
        manual_ref="top 22",
    )
    P.put("key_sync", f"{s}.sync", at(K_SYNC[1]), s, "Sync", cap_text="SYNC", sublabel="SYNC OFF", manual_ref="top 23")
    P.put(
        "key_transport",
        f"{s}.cue",
        at(K_CUE[1]),
        s,
        "Cue",
        cap_text="CUE",
        sublabel="◄◄",
        light=C["blue"],
        w=K_CUE[1].w,
        d=K_CUE[1].d,
        manual_ref="top 24",
    )
    P.put(
        "key_transport",
        f"{s}.play",
        at(K_PLAY[1]),
        s,
        "Play / pause",
        cap_icon="play triangle and two pause bars",
        sublabel="STUTTER",
        light=C["green"],
        manual_ref="top 25",
    )
    P.put("key_shift", f"{s}.shift", at(K_SHIFT[1]), s, "Shift", cap_text="SHIFT", manual_ref="top 9")
    for i, (k, t, q) in enumerate(
        (("cue", "CUE", 29), ("saved_loop", "SAVED LOOP", 30), ("auto_loop", "AUTO LOOP", 31), ("roll", "ROLL", 32))
    ):
        step = top(29.02, "pitch of the pads and mode keys", 0.1) * i
        P.put(
            "key_mode",
            f"{s}.mode_{k}",
            (at(K_MODE[1])[0] + step, K_MODE[1].y),
            s,
            f"{t.title()} mode",
            cap_text=t,
            manual_ref=f"top {q}",
        )
        P.put("pad", f"{s}.pad{i + 1}", (at(K_PAD[1])[0] + step, K_PAD[1].y), s, f"Pad {i + 1}", manual_ref="top 28")
    P.put(
        "key_round_small",
        f"{s}.pitch_bend_down",
        pt(134.7, 185.7, "centre of the key"),
        s,
        "Pitch bend down",
        cap_text="−",
        group_label="PITCH BEND",
        sublabel="PITCH RANGE",
        manual_ref="top 27",
    )
    P.put(
        "key_round_small",
        f"{s}.pitch_bend_up",
        pt(148.72, 185.7, "centre of the key"),
        s,
        "Pitch bend up",
        cap_text="+",
        manual_ref="top 27",
    )
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        pt(173.6, 195.7, "centre of the scale; the drawing shows the cap at y 173.2 and 218.2"),
        s,
        "Pitch fader",
        slot=dict(x=173.63 + dx, y0=169.0, y1=222.4, w=2.05),
        scale=dict(x0=164.3 + dx, x1=183.3 + dx, y0=173.2, y1=218.2, ticks=9, major_every=4, color=C["print"]),
        manual_ref="top 26",
    )
    a, b = ((18.1, 43.1), (522.9, 547.9))[m]
    ids = (
        (("headphone_mix", "Headphone mix", "MIX", 19), ("headphone_volume", "Headphone volume", "VOLUME", 20)),
        (("main_level", "Main level", "MAIN", 34), ("speaker_level", "Speaker level", "SPEAKER", 35)),
    )[m]
    for x, (i, t, l, q) in zip((a, b), ids):
        P.put("knob_small", f"{s}.{i}", (top(x, "centre"), top(17.55, "centre")), s, t, sublabel=l, manual_ref=f"top {q}")
    P.put(
        "knob_filter",
        f"{s}.filter",
        (top((180.4, 385.6)[m], "centre"), top(20.1, "centre")),
        s,
        f"Filter, channel {n}",
        sublabel="FILTER",
        manual_ref="top 12",
    )
P.put(
    "key_icon",
    "deck_left.lighting",
    (top(180.38, "centre"), top(51.46, "centre")),
    "deck_left",
    "Lighting",
    cap_icon="dot",
    sublabel="LIGHTING",
    manual_ref="top 7",
)
P.put(
    "key_icon",
    "deck_right.control_center",
    (top(385.58, "centre"), top(51.46, "centre")),
    "deck_right",
    "Control centre",
    cap_icon="gear",
    sublabel="WIFI",
    manual_ref="top 8",
)

# ---- placement: mixer ----------------------------------------------------------------------------------------------------
P.part(
    "screen",
    "Display",
    "display",
    dict(w=top(151.48, "x 207.24 to 358.72"), d=top(94.96, "y 11.44 to 106.4")),
    look=dict(type="display", style="lcd"),
    dims=dict(diagonal=pub(178, "SPEC"), below_glass=est(1.0, "bonded or close behind the cover glass", 0.6)),
    material="LCD with LED back light behind the touch glass",
    colour="#0b0c10",
    finish="gloss",
    light=dict(colour="full colour"),
    refs=[("U7", "lit area"), ("SPEC", "full colour, 7 inch, touch"), ("T_MID", "lit screen"), ("TOUCHBAN", "maker close-up")],
    build=[
        "Emissive rectangle under the glass.",
        "Show a neutral drawing of two waveforms and a track list, never the maker's screen.",
    ],
    unknown=["pixel count: not stated in the guide"],
)
P.put(
    "screen",
    "mixer.screen",
    (top(282.98, "middle of the lit area"), top(58.92, "middle of the lit area")),
    "mixer",
    "Touchscreen",
    manual_ref="top 1",
)
P.put(
    "knob_browse",
    "mixer.browse",
    (top(283.0, "centre"), top(125.2, "centre")),
    "mixer",
    "Browse, press to load",
    sublabel="BROWSE",
    manual_ref="top 2",
)
P.put("key_nav", "mixer.back", (K_BACK[1].x, K_BACK[1].y), "mixer", "Back", cap_text="BACK", manual_ref="top 5")
P.put("key_nav", "mixer.view", (K_VIEW[1].x, K_VIEW[1].y), "mixer", "View", cap_text="VIEW", manual_ref="top 6")
for c, x, kx, fx, lx, hx, mx in (
    (1, 262.13, 208.49, 246.5, 246.45, 270.43, 270.45),
    (2, 303.82, 357.5, 319.5, 319.5, 295.5, 295.55),
):
    P.put(
        "key_round_small",
        f"mixer.load_{c}",
        (top(x, "centre"), top(125.14, "centre")),
        "mixer",
        f"Load to deck {c}",
        cap_text=str(c),
        sublabel="LOAD",
        manual_ref=f"top {c + 2}",
    )
    P.put(
        "knob_small",
        f"mixer.level_{c}",
        (top(kx, "centre"), top(128.8, "centre")),
        "mixer",
        f"Level, channel {c}",
        sublabel="LEVEL",
        manual_ref="top 10",
    )
    for i, y in (("treble", 156.8), ("mid", 184.8), ("bass", 212.85)):
        P.put(
            "knob_eq",
            f"mixer.{i}_{c}",
            (top(kx, "centre"), top(y, "centre")),
            "mixer",
            f"{i.title()}, channel {c}",
            sublabel=i.upper(),
            manual_ref="top 11",
        )
    P.put(
        "fx_lever",
        f"mixer.fx_toggle_{c}",
        (top(lx, "middle of the well"), top(157.8, "middle of the well")),
        "mixer",
        f"FX toggle, channel {c}",
        side_labels=["HOLD", "ON"],
        manual_ref="top 14",
    )
    P.place(
        "fx_drum",
        f"mixer.fx_drum_{c}",
        top(lx, "middle of the well"),
        pic(158.0, "GC", "between y 149.1 and 167.5", 0.5),
        pic(H - 20.7, "GB+GC+GD", "lowest line: axis 11.5 below the panel, radius 9.2", 0.8),
        parent=f"mixer.fx_toggle_{c}",
    )
    P.place(
        "fx_frame",
        f"mixer.fx_frame_{c}",
        top(lx, "middle of the frame"),
        top(157.83, "middle of the frame"),
        H,
        parent=f"mixer.fx_toggle_{c}",
    )
    P.put(
        "key_cue_phones",
        f"mixer.cue_{c}",
        (top(hx, "centre"), top(186.3, "centre")),
        "mixer",
        f"Headphone preview, channel {c}",
        cap_icon="headphones",
        manual_ref="top 18",
    )
    P.put(
        "fader_cap",
        f"mixer.channel_fader_{c}",
        (
            top(fx, "centre of the cap"),
            pic(
                209.1, "TOP+ANGLE+EXPL", "where the maker pictures put it, near the fifth line; it moves from 188.7 to 233.7", 0.4
            ),
        ),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=fx, y0=184.6, y1=236.7, w=2.0),
        scale=dict(x0=fx - 11.06, x1=fx + 10.94, y0=188.7, y1=233.68, ticks=10, major_every=0, color=C["print"]),
        manual_ref="top 15",
    )
    P.put(
        "meter",
        f'mixer.meter_{"lr"[c - 1]}',
        (top(mx, "middle of the trough"), top(213.75, "middle of the trough")),
        "mixer",
        f'Main level, {("left", "right")[c - 1]}',
        leds=dict(count=5, pitch=7.0, y0=199.75, columns=[mx], w=1.9, d=4.9, colors=["#ffffff"] + [C["meter"]] * 4, shape="rect"),
        manual_ref="top 17",
    )
for i, t, x, y in (
    ("echo", "ECHO", 274.97, 151.63),
    ("flanger", "FLNGR", 290.97, 151.63),
    ("delay", "DELAY", 274.97, 163.68),
    ("phaser", "PHSR", 290.97, 163.68),
):
    P.put(
        "key_fx",
        f"mixer.fx_{i}",
        (top(x, "centre"), top(y, "centre")),
        "mixer",
        f"FX select: {i}",
        cap_text=t,
        group_label="FX SELECT",
        manual_ref="top 13",
    )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (
        pic(283.0, "TOP+ANGLE+EXPL", "in the middle, as on the maker pictures and on photos; it moves from 260.5 to 305.45", 0.4),
        top(260.15, "centre of the slot"),
    ),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    cap=dict(
        w=top(8.96, "x 256.02 to 264.98"),
        d=top(19.95, "y 250.2 to 270.15"),
        h=fr(17.23, "top of the crossfader cap, z 73.76"),
        color=C["cap"],
        finish="satin",
        shape="fin",
        line=True,
        line_color=C["pointer"],
    ),
    z_base=round(float(H) + 0.91, 2),
    slot=dict(y=260.1, x0=257.4, x1=308.5, w=2.0),
    scale=dict(x0=260.24, x1=305.66, y0=249.43, y1=270.42, ticks=3, color=C["print"]),
    manual_ref="top 16",
    note="the same cap as the channel faders, turned by 90 degrees and 0.9 mm higher; the drawing shows it at the left end",
)
for i, (x, y, r, z) in enumerate(
    (
        (246.55, 209.1, 0, 1.0),
        (319.55, 209.1, 0, 1.0),
        (283.0, 260.1, 90, 1.0),
        (173.7, 195.75, 0, 1.0),
        (173.7 + dx_, 195.75, 0, 1.0),
    )
):
    P.place(
        "fader_tongue",
        f"fader_tongue_{i + 1}",
        top(x, "middle of the slot") if i != 2 else pic(x, "TOP+ANGLE+EXPL", "under the cap", 0.4),
        top(y, "under the cap") if i > 1 else pic(y, "TOP+ANGLE+EXPL", "under the cap", 0.4),
        H - z,
        rot=r or None,
        note="stands under the middle of the cap and moves with it"
        + (
            "; the drawing shows it bare at the front end, y 233.85"
            if i < 2
            else "; the drawing shows it bare at the right end, x 305.45" if i == 2 else ""
        ),
    )

# ==== REAR and front: places ================================================================================================
REAR = (
    ("xlr_male", "rear.main_xlr_l", 257.02, 23.45, "Main out balanced, left", dict(label="L", manual_ref="rear 1")),
    ("xlr_male", "rear.main_xlr_r", 284.53, 23.45, "Main out balanced, right", dict(label="R", manual_ref="rear 1")),
    ("rca_white", "rear.main_rca_l", 214.18, 19.05, "Main out, left", dict(label="L", manual_ref="rear 2")),
    ("rca_red", "rear.main_rca_r", 229.17, 19.05, "Main out, right", dict(label="R", manual_ref="rear 2")),
    ("sd_slot", "rear.sd", 187.23, 12.48, "SD card", dict(label="SD", manual_ref="rear 3")),
    ("usb_a", "rear.usb_1", 157.96, 15.0, "USB drive", dict(label="USB", manual_ref="rear 4")),
    ("usb_a", "rear.usb_2", 133.43, 15.0, "USB drive", dict(label="USB", manual_ref="rear 4")),
    ("usb_b", "rear.usb_pc", 110.25, 16.42, "USB to a computer", dict(label="USB", manual_ref="rear 5")),
    ("dc_jack", "rear.dc_in", 76.49, 16.59, "DC power input", dict(label="DC IN", sublabel="19.0V ⎓ 3.42A", manual_ref="rear 7")),
    ("power_button", "rear.power", 61.33, 16.55, "Power", dict(label="POWER", manual_ref="rear 8")),
)
P.put(
    "charging_led",
    "rear.charging",
    (
        rr(41.4, "middle of the word CHARGING; 41.4 on the straight picture too", 0.3),
        photo(
            14.1,
            "REAR+DCHARGE+MREAR",
            "14.26 on the straight maker picture, 14.1 and 13.9 on two real units; the drawing shows only its upper edge, at 17.7",
            0.5,
        ),
    ),
    "rear",
    "Charging lamp",
    face="rear",
    label="CHARGING",
    manual_ref="rear 10",
    light=C["red"],
)
for part, i, x, z, t, kw in REAR:
    P.put(
        part,
        i,
        tuple(rr(v, "centre; the same within 0.3 on the straight photos of two sister units") for v in (x, z)),
        "rear",
        t,
        face="rear",
        **kw,
    )
for i, (x, z) in enumerate(((266.93, 33.95), (247.28, 14.0), (294.7, 33.95), (274.78, 14.0))):
    P.place(
        "xlr_screw",
        f"rear.xlr_screw_{i + 1}",
        pic(x, "D_REAR+T_REAR", "centre, mean of both units", 0.25),
        behind(z),
        pic(z, "D_REAR+T_REAR", "centre, mean of both units; drawn 0.4 to 0.5 lower", 0.25),
        face="rear",
        note="y is the wall at this height",
    )
P.place(
    "restraint_clamp",
    "rear.restraint_clamp",
    rr(91.15, "x 86.58 to 95.73"),
    0,
    rr(14.97, "z 5.75 to 24.18"),
    face="rear",
    note="rear 6 in the guide",
)
P.place(
    "restraint_screw",
    "rear.restraint_screw",
    rr(91.03, "centre"),
    top(-3.3, "back of the head"),
    rr(17.82, "centre"),
    face="rear",
)
for i in range(26):
    P.place(
        "rear_vent",
        f"rear.vent_{i + 1}",
        rr(17.6, "first slot") + i * rr(6.502, "pitch", 0.02),
        behind(44),
        rr(39.79, "lower end"),
        face="rear",
        note="y is the wall at this height",
    )
P.put(
    "jack_635",
    "front.phones_635",
    (fr(218.34, "centre"), fr(30.3, "centre")),
    "front",
    "Headphones 6.35 mm",
    face="front",
    manual_ref="front 1",
)
P.put(
    "jack_35",
    "front.phones_35",
    (fr(233.67, "centre"), fr(28.82, "centre")),
    "front",
    "Headphones 3.5 mm",
    face="front",
    manual_ref="front 1",
)
P.put(
    "jack_635",
    "front.mic",
    (fr(323.12, "centre"), fr(30.26, "centre")),
    "front",
    "Microphone 6.35 mm",
    face="front",
    label="MIC",
    manual_ref="front 2",
)
P.put(
    "mic_knob",
    "front.mic_level",
    (fr(347.59, "centre"), fr(30.26, "centre")),
    "front",
    "Microphone level",
    face="front",
    manual_ref="front 3",
)

# ---- printing: every word, scale, line and frame, read as shapes on the drawings (+-0.1 mm); colours from the pictures ----------
WHITE, RED, DARK = C["print"], C["print_red"], "#141415"


def say(t, x0, x1, y0, y1, src="V7", dx=0.0, color=WHITE, **k):
    P.print(
        "printed_text", [round(x0 + dx, 2), y0, round(x1 + dx, 2), y1], src, text=t, size_mm=round(y1 - y0, 2), color=color, **k
    )


def mark(t, x0, x1, y0, y1, src="V7", dx=0.0, color=WHITE, **k):
    P.print("printed_icon", [round(x0 + dx, 2), y0, round(x1 + dx, 2), y1], src, icon=t, color=color, **k)


# outlines of the signs, read off the vector drawings: mm from the middle of the sign, first the shape, then what is cut out of it
SIGNS = dict(
    previous=[
        [
            [-2.25, -1.18],
            [-2.25, 1.18],
            [-1.53, 1.18],
            [-1.53, 0.14],
            [-1.42, 0.14],
            [0.33, 1.18],
            [0.33, 0.25],
            [2.26, 1.18],
            [2.26, -1.18],
            [0.44, -0.24],
            [0.33, -0.24],
            [0.33, -1.18],
            [-1.42, -0.24],
            [-1.53, -0.24],
            [-1.53, -1.18],
            [-2.25, -1.18],
        ]
    ],
    headphones=[
        [
            [2.0, 1.54],
            [1.56, 1.54],
            [1.56, 1.97],
            [1.31, 2.23],
            [0.69, 2.26],
            [0.69, 0.33],
            [1.18, 0.33],
            [1.47, 0.49],
            [1.56, 0.71],
            [1.56, 1.1],
            [1.62, 1.1],
            [1.86, 0.59],
            [1.89, 0.22],
            [1.57, -0.86],
            [0.81, -1.49],
            [-0.03, -1.7],
            [-0.83, -1.49],
            [-1.57, -0.86],
            [-1.89, 0.22],
            [-1.73, 1.1],
            [-1.57, 1.1],
            [-1.56, 0.71],
            [-1.47, 0.49],
            [-1.31, 0.36],
            [-0.69, 0.33],
            [-0.69, 2.26],
            [-1.35, 2.21],
            [-1.57, 1.93],
            [-1.57, 1.54],
            [-2.06, 1.54],
            [-2.38, 0.66],
            [-2.44, 0.22],
            [-2.07, -1.08],
            [-1.17, -1.94],
            [-0.03, -2.25],
            [1.13, -1.94],
            [2.06, -1.08],
            [2.44, 0.22],
            [2.38, 0.66],
            [2.0, 1.54],
        ]
    ],
    headphones_small=[
        [
            [1.15, 0.96],
            [0.93, 0.96],
            [0.92, 1.16],
            [0.8, 1.26],
            [0.38, 1.29],
            [0.38, 0.25],
            [0.86, 0.29],
            [0.93, 0.69],
            [0.99, 0.69],
            [1.1, 0.14],
            [0.98, -0.37],
            [0.7, -0.73],
            [0.05, -1.02],
            [-0.31, -0.94],
            [-0.69, -0.73],
            [-0.98, -0.37],
            [-1.1, 0.14],
            [-0.94, 0.69],
            [-0.89, 0.32],
            [-0.39, 0.25],
            [-0.39, 1.29],
            [-0.84, 1.23],
            [-0.94, 1.13],
            [-0.94, 0.96],
            [-1.1, 0.96],
            [-1.15, 0.89],
            [-1.34, 0.48],
            [-1.36, -0.08],
            [-1.16, -0.62],
            [-0.79, -1.02],
            [-0.3, -1.25],
            [0.21, -1.28],
            [0.66, -1.12],
            [1.06, -0.77],
            [1.31, -0.27],
            [1.37, 0.21],
            [1.15, 0.96],
        ]
    ],
    gear=[
        [
            [0.42, -2.6],
            [-0.49, -2.6],
            [-0.49, -2.08],
            [-1.08, -1.86],
            [-1.53, -2.08],
            [-2.19, -1.43],
            [-1.92, -1.1],
            [-2.13, -0.59],
            [-2.58, -0.39],
            [-2.58, 0.46],
            [-2.19, 0.46],
            [-1.96, 1.05],
            [-2.19, 1.57],
            [-1.53, 2.15],
            [-1.21, 1.89],
            [-0.62, 2.12],
            [-0.49, 2.61],
            [0.42, 2.61],
            [0.49, 2.15],
            [1.0, 1.93],
            [1.46, 2.15],
            [2.05, 1.57],
            [1.79, 1.18],
            [2.02, 0.58],
            [2.57, 0.46],
            [2.57, -0.39],
            [2.05, -0.52],
            [1.85, -1.0],
            [2.05, -1.43],
            [1.46, -2.08],
            [1.07, -1.82],
            [0.59, -2.04],
            [0.42, -2.6],
        ],
        [
            [-0.03, 1.24],
            [0.47, 1.15],
            [0.89, 0.9],
            [1.17, 0.53],
            [1.27, 0.07],
            [1.17, -0.45],
            [0.89, -0.88],
            [0.47, -1.19],
            [-0.03, -1.3],
            [-0.53, -1.19],
            [-0.92, -0.88],
            [-1.18, -0.45],
            [-1.27, 0.07],
            [-1.18, 0.53],
            [-0.92, 0.9],
            [-0.53, 1.15],
            [-0.03, 1.24],
        ],
    ],
    wifi=[
        [
            [2.99, -0.95],
            [2.08, -1.6],
            [1.58, -1.83],
            [0.54, -2.09],
            [-0.53, -2.09],
            [-1.56, -1.83],
            [-2.51, -1.31],
            [-2.94, -0.95],
            [-3.46, -1.41],
            [-2.96, -1.84],
            [-1.83, -2.47],
            [-0.59, -2.78],
            [0.68, -2.78],
            [1.89, -2.47],
            [2.98, -1.84],
            [3.45, -1.41],
            [2.99, -0.95],
        ],
        [
            [2.6, -0.49],
            [2.08, -0.04],
            [1.76, -0.31],
            [1.07, -0.69],
            [0.35, -0.87],
            [-0.39, -0.87],
            [-1.09, -0.67],
            [-2.02, -0.04],
            [-2.55, -0.49],
            [-1.82, -1.1],
            [-1.4, -1.31],
            [-0.51, -1.56],
            [-0.05, -1.59],
            [0.42, -1.57],
            [1.35, -1.33],
            [2.21, -0.84],
            [2.6, -0.49],
        ],
        [
            [1.69, 0.35],
            [1.23, 0.81],
            [0.66, 0.48],
            [0.0, 0.35],
            [-0.66, 0.48],
            [-1.18, 0.81],
            [-1.7, 0.29],
            [-1.49, 0.09],
            [-0.97, -0.19],
            [-0.05, -0.34],
            [0.89, -0.16],
            [1.69, 0.35],
        ],
        [
            [0.0, 2.83],
            [-0.32, 2.77],
            [-0.57, 2.61],
            [-0.73, 2.36],
            [-0.79, 2.05],
            [-0.73, 1.73],
            [-0.57, 1.49],
            [-0.12, 1.27],
            [0.21, 1.29],
            [0.48, 1.42],
            [0.68, 1.64],
            [0.78, 2.05],
            [0.72, 2.36],
            [0.56, 2.61],
            [0.31, 2.77],
            [0.0, 2.83],
        ],
    ],
    laptop=[
        [[2.19, 2.21], [-2.19, 2.21], [-2.19, -0.81], [2.19, -0.81], [2.19, 2.21]],
        [[1.84, 1.86], [-1.84, 1.86], [-1.84, -0.45], [1.84, -0.45], [1.84, 1.86]],
        [[-2.19, -1.04], [2.19, -1.04], [3.01, -2.21], [-3.01, -2.21], [-2.19, -1.04]],
        [[0.71, -1.86], [0.51, -1.51], [-0.55, -1.51], [-0.7, -1.86], [0.71, -1.86]],
    ],
    play=[[[-2.17, -3.24], [2.17, 0], [-2.17, 3.24], [-2.17, -3.24]]],
    pause=[
        [[-2.09, -2.96], [-0.6099999999999999, -2.96], [-0.6099999999999999, 2.97], [-2.09, 2.97], [-2.09, -2.96]],
        [[0.6, -2.96], [2.08, -2.96], [2.08, 2.97], [0.6, 2.97], [0.6, -2.96]],
    ],
)
HOLES = dict(gear=(1,), laptop=(1, 3))


def sign(name, x, y, src, color=WHITE, k=1.0, face="top", **kw):
    """a printed sign: closed filled outlines; a hole is joined to its outline by a cut, so that one line runs round both"""
    L = []
    for i, q in enumerate(SIGNS[name]):
        pts = [[round(x + k * a, 2), round(y + k * b, 2)] for a, b in q]
        if i in HOLES.get(name, ()):
            L[-1] += [L[-1][0]] * (L[-1][-1] != L[-1][0]) + pts + [pts[0]] * (pts[-1] != pts[0]) + [L[-1][0]]
        else:
            L.append(pts)
    A = [p for q in L for p in q]
    P.print(
        "printed_icon",
        [min(p[0] for p in A), min(p[1] for p in A), max(p[0] for p in A), max(p[1] for p in A)],
        src,
        face=face,
        icon=name,
        outlines=L,
        color=color,
        **kw,
    )


def bar(x0, x1, y0, y1, src="V7", dx=0.0, color=WHITE, **k):
    P.print(
        "printed_line",
        [round(x0 + dx, 2), y0, round(x1 + dx, 2), y1],
        src,
        color=color,
        line_mm=round(min(x1 - x0, y1 - y0), 2),
        **k,
    )


def path(points, src, line_mm, color=WHITE, **k):
    P.print(
        "printed_lines",
        [min(q[0] for q in points), min(q[1] for q in points), max(q[0] for q in points), max(q[1] for q in points)],
        src,
        points=[list(q) for q in points],
        line_mm=line_mm,
        color=color,
        **k,
    )


def knob_marks(x, y, lo, hi, centre=False, src="V7", **k):
    """short radial marks at the end positions: thin at MIN, thick at MAX; EQ knobs also carry one at the middle"""
    path(
        [(round(x - 3.27, 2), round(y + 5.09, 2)), (round(x - 4.44, 2), round(y + 7.11, 2))],
        src,
        0.43,
        note="thin mark at the lower end, about 7 o'clock; round ends, tip to tip",
        **k,
    )
    path(
        [(round(x + 3.36, 2), round(y + 5.1, 2)), (round(x + 4.68, 2), round(y + 7.39, 2))],
        src,
        1.0,
        note="thick mark at the upper end, about 5 o'clock; round ends, tip to tip",
        **k,
    )
    if centre:
        bar(round(x - 0.35, 2), round(x + 0.35, 2), round(y - 8.14, 2), round(y - 5.76, 2), src, note="middle mark, round ends")
    say(lo[0], *lo[1:], src=src)
    say(hi[0], *hi[1:], src=src)


for m, src in ((0, "V7"), (1, "V6")):  # the same on both decks
    dx = dx_ * m
    say("SCRATCH MODE", 13.15, 27.87, 142.49, 144.19, src, dx)
    say("SMART", 15.79, 22.43, 145.51, 147.16, src, dx)
    say("NORMAL", 15.9, 23.64, 148.09, 149.74, src, dx)
    P.print(
        "printed_dots",
        [round(13.04 + dx, 2), 145.4, round(14.85 + dx, 2), 147.16],
        src,
        icon="dot",
        points=[[round(13.94 + dx, 2), 146.28]],
        dot_mm=1.78,
        color=WHITE,
    )
    path(
        [
            (round(13.94 + dx + 0.77 * math.sin(math.radians(a)), 2), round(148.86 - 0.77 * math.cos(math.radians(a)), 2))
            for a in range(0, 361, 20)
        ],
        src,
        0.25,
        icon="open circle",
    )
    bar(13.27, 14.75, 148.48, 148.68, src, dx, icon="two lines across the open circle")
    bar(13.27, 14.75, 149.03, 149.23, src, dx, icon="two lines across the open circle")
    path(
        [(round(30.72 + dx, 2), 153.63), (round(33.69 + dx, 2), 150.89)],
        src,
        0.75,
        note="white dash between the SCRATCH key and the jog",
    )
    say(
        "SCRATCH",
        18.09,
        27.15,
        158.74,
        160.5,
        src,
        dx,
        C["white"],
        on=f'deck_{("left", "right")[m]}.scratch',
        note="on the key, lights white",
    )
    say("SYNC", 15.95, 29.4, 176.48, 180.6, src, dx, C["blue"], on="key")
    say("SYNC OFF", 16.5, 29.02, 184.44, 186.8, src, dx, RED)
    say("CUE", 16.77, 28.75, 194.99, 200.04, src, dx, C["blue"], on="key")
    sign("previous", 22.7 + dx, 207.31, src, RED)
    sign("play", 19.27 + dx, 219.09, src, C["green"], on="key")
    sign("pause", 26.34 + dx, 219.03, src, C["green"], on="key")
    say("STUTTER", 16.88, 28.53, 227.93, 230.29, src, dx, RED)
    say("SHIFT", 50.66, 58.95, 184.44, 187.08, src, dx, RED, on="key")
    for t, a, b in (("CUE", 51.53, 57.25), ("SAVED LOOP", 74.71, 92.72), ("AUTO LOOP", 105.13, 121.55), ("ROLL", 138.63, 145.6)):
        say(t, a, b, 201.08, 203.72, src, dx, C["warm"], on="key", note="lights warm white")
    for i in range(4):
        P.print(
            "printed_frame",
            [round(54.775 + 29.02 * i - 10.8 + dx, 2), 211.95, round(54.775 + 29.02 * i + 10.8 + dx, 2), 226.05],
            "DSPK+MTOP",
            corner_r=0.3,
            line_mm=0.9,
            on="key",
            color=C["white"],
            note="clear line round the top of the pad, lights; +-0.3 mm",
        )
    say("PITCH BEND", 133.91, 149.39, 177.47, 179.72, src, dx)
    say("−", 133.19, 136.16, 185.54, 186.2, src, dx, on="key")
    say("+", 147.19, 150.22, 184.33, 187.41, src, dx, on="key")
    say("PITCH RANGE", 133.08, 150.38, 191.63, 194.05, src, dx, RED)
    say("−%", 156.47, 160.7, 173.4, 175.22, src, dx)
    say("+%", 156.47, 160.59, 217.17, 218.98, src, dx)
    for y, a, b, w in (
        (173.38, 164.66, 182.94, 0.7),
        (179.17, 165.65, 181.84, 0.25),
        (184.74, 165.65, 181.84, 0.27),
        (190.29, 165.65, 181.84, 0.27),
        (195.78, 164.33, 183.27, 0.71),
        (201.33, 165.65, 181.84, 0.27),
        (206.87, 165.65, 181.84, 0.27),
        (212.42, 165.65, 181.84, 0.27),
        (218.21, 164.66, 182.94, 0.68),
    ):
        bar(a, b, round(y - w / 2, 2), round(y + w / 2, 2), src, dx, note="pitch scale; the slot cuts it in the middle")
    fx = (180.39, 385.6)[m]
    for i in range(25):
        a = round(16.1 + 5.37 * i, 1)
        r1 = round(11.0 + 2.2 * i / 24, 2)
        P.print(
            "printed_dots",
            [round(fx - r1, 2), round(20.1 - r1, 2), round(fx + r1, 2), round(20.1 + r1, 2)],
            src,
            centre=[fx, 20.1],
            points=[],
            dot_mm=0.57,
            end_dashes=dict(angles_deg=[-a, a], r0=10.47, r1=r1, w=0.57),
            color=WHITE,
            **(
                {}
                if i
                else dict(
                    note="scale of the FILTER knob: 50 short radial dashes, 25 on each side, 5.37 degrees apart, 0.57 mm wide; the inner end stays at 10.47 mm, the outer end grows evenly from 11.0 mm near the top to 13.2 mm at LO and HI; angles from the rear edge, clockwise"
                )
            ),
        )
    say("LO", round(fx - 6.5, 2), round(fx - 3.3, 2), 29.9, 32.05, src, note="turned along the ring, at -157 degrees")
    say("HI", round(fx + 3.75, 2), round(fx + 6.2, 2), 29.9, 32.11, src, note="turned along the ring, at 155 degrees")
    say("FILTER", round(fx - 3.98, 2), round(fx + 4.2, 2), 34.42, 36.72, src)
P.print(
    "printed_dots",
    [178.94, 50.01, 181.84, 52.92],
    "V7",
    icon="dot",
    points=[[180.39, 51.46]],
    dot_mm=2.91,
    color="#ffffff",
    on="key",
    note="white dot on the LIGHTING key",
)
say("LIGHTING", 174.43, 186.29, 59.62, 62.04, "V7", color=RED)
sign("gear", 385.6, 51.45, "V6", on="key")
sign("wifi", 385.57, 62.57, "V6")
say("WIFI", 382.76, 388.3, 67.03, 69.31, "V6")
sign("headphones", 30.75, 17.5, "V7")
bar(25.61, 27.43, 17.36, 17.76)
bar(33.85, 35.72, 17.36, 17.76)
sign("headphones_small", 11.45, 25.0, "V7")
knob_marks(18.1, 17.55, ("MAIN", 24.02, 28.42, 23.98, 25.52), ("MIX", 15.79, 20.67, 26.45, 28.76), centre=True)
knob_marks(43.1, 17.55, ("MIN", 33.96, 37.31, 23.93, 25.52), ("MAX", 48.9, 52.91, 23.93, 25.52))
say("VOLUME", 37.86, 48.51, 26.45, 28.87)
knob_marks(522.9, 17.55, ("MIN", 513.68, 517.07, 23.89, 25.45), ("MAX", 528.61, 532.65, 23.89, 25.45), src="V6")
say("MAIN", 519.68, 526.33, 26.3, 28.58, "V6")
knob_marks(547.9, 17.55, ("MIN", 538.71, 542.1, 23.89, 25.45), ("MAX", 553.63, 557.67, 23.89, 25.45), src="V6")
say("SPEAKER", 542.16, 554.02, 26.3, 28.64, "V6")
say(
    NAMES["top"],
    422.7,
    508.6,
    9.1,
    17.8,
    "TOP+TOPS",
    note="measured on two straight pictures laid on the printed words, within 0.3 mm; " + "thin wide-set capitals, line 0.85 mm",
)
P.brand([71.96, 6.69, 128.96, 16.57], "V7", "maker logo behind the left jog")
for x, jog in ((98.13, "deck_left.jog"), (98.13 + dx_, "deck_right.jog")):
    P.brand(
        [round(x - 16.7, 2), 84.3, round(x + 16.7, 2), 117.7],
        "V7",
        "maker emblem in the middle of the jog plate (a dot 6.3 mm wide lies in its centre)",
        on=jog,
    )
# mixer
for t, *b in (
    ("BACK", 234.44, 242.0, 123.79, 126.46),
    ("1", 261.03, 262.55, 122.95, 127.47),
    ("2", 302.42, 305.32, 122.8, 127.27),
    ("VIEW", 324.11, 331.61, 123.86, 126.46),
):
    say(t, *b, "V6" if t in ("BACK", "VIEW") else "U7", on="key")
for t, *b in (
    ("LOAD", 259.01, 265.35, 131.45, 133.8),
    ("LOAD", 300.65, 306.99, 131.45, 133.8),
    ("BROWSE", 276.99, 289.16, 133.46, 136.11),
    ("HOLD", 226.8, 233.33, 145.19, 147.5),
    ("HOLD", 332.67, 339.1, 145.19, 147.5),
    ("ON", 228.42, 231.76, 167.88, 170.24),
    ("ON", 334.24, 337.48, 167.88, 170.24),
    ("FX SELECT", 276.3, 289.8, 171.07, 173.33),
):
    say(t, *b, "U7")
for t, *b in (
    ("ECHO", 271.73, 278.26, 150.3, 152.61),
    ("FLNGR", 287.15, 295.0, 150.3, 152.61),
    ("DELAY", 271.29, 278.95, 162.38, 164.59),
    ("PHSR", 287.69, 294.46, 162.33, 164.59),
):
    say(t, *b, "U7", color=C["warm"], on="key", note="lights warm white")
bar(268.74, 273.74, 171.9, 172.5, "U7+T_MIX", note="line beside FX SELECT, thickness from the photo")
bar(292.26, 297.26, 171.9, 172.5, "U7+T_MIX", note="line beside FX SELECT")
for x in (270.4, 295.47):
    sign("headphones", x + 0.03, 186.18, "U7", C["white"], on="key", note="lights white")
for x, a in ((208.49, 0.0), (357.5, 148.83)):
    knob_marks(
        x, 128.8, ("MIN", 200.73 + a, 204.26 + a, 137.19, 138.76), ("MAX", 213.05 + a, 217.23 + a, 137.19, 138.76), src="U7"
    )
    say("LEVEL", 204.85 + a, 212.37 + a, 139.45, 141.76, "U7")
    for y, t, u, v, w in (
        (156.8, "TREBLE", 203.82, 213.35, 167.44),
        (184.8, "MID", 206.28, 211.04, 195.57),
        (212.85, "BASS", 205.2, 211.93, 223.56),
    ):
        knob_marks(
            x,
            y,
            ("−∞", 200.88 + a, 204.26 + a, round(y + 8.33, 2), round(y + 9.56, 2)),
            ("+6dB", 212.71 + a, 217.57 + a, round(y + 8.25, 2), round(y + 10.0, 2)),
            centre=True,
            src="U7",
        )
        say(t, u + a, v + a, w, round(w + 2.31, 2), "U7")
for x in (246.44, 319.49):
    for y, w in (
        (188.7, 0.7),
        (193.68, 0.36),
        (198.66, 0.34),
        (203.7, 0.34),
        (208.71, 0.34),
        (213.67, 0.34),
        (218.68, 0.34),
        (223.73, 0.34),
        (228.64, 0.34),
        (233.68, 0.69),
    ):
        for u, v in ((-11.0, -1.27), (1.28, 11.0)):
            bar(
                round(x + u, 2),
                round(x + v, 2),
                round(y - w / 2, 2),
                round(y + w / 2, 2),
                "U7",
                note="fader scale, open at the slot",
            )
for t, x0, x1, u0, u1 in (("1", 242.71, 250.18, 245.41, 246.94), ("2", 315.73, 323.19, 318.08, 320.93)):
    P.print("printed_frame", [x0, 240.65, x1, 248.26], "U7", corner_r=1.29, line_mm=0.54, color=WHITE)
    say(t, u0, u1, 242.22, 246.64, "U7")
for x, w in ((260.41, 0.33), (283.0, 0.72), (305.48, 0.39)):
    for y0, y1 in ((249.43, 258.88), (261.1, 270.42)):
        bar(
            round(x - w / 2, 2),
            round(x + w / 2, 2),
            y0,
            y1,
            "V6",
            note=("middle" if w > 0.5 else "end") + " mark of the crossfader, open at the slot",
        )
P.brand(
    [199.5, 270.75, 241.63, 275.51],
    "U7",
    "software name with its sign, front left of the mixer (it differs between the family members)",
)
P.brand([323.73, 270.11, 327.81, 276.3], "U7", "sign of the lighting partner")
say("SMART LIGHTING CONTROL", 329.03, 366.94, 271.88, 274.43, "U7")
# front
sign("headphones", 226.43, 37.77, "G9f", k=-0.71, face="front")
path([(218.55, 35.83), (218.55, 37.7), (223.19, 37.7)], "G9f", 0.42, face="front", note="bracket to the 6.35 mm jack")
path([(229.48, 37.7), (233.67, 37.7), (233.67, 32.3)], "G9f", 0.42, face="front", note="bracket to the 3.5 mm jack")
say("MIC", 333.05, 337.95, 36.87, 39.3, "D_FRONT+T_FRONT", face="front", note="real units; drawn 0.6 higher")
path(
    [(322.97, 36.2), (322.97, 38.2), (331.48, 38.2)],
    "D_FRONT+T_FRONT",
    0.42,
    face="front",
    note="bracket to the jack; on real units a little lower than drawn (38.44)",
)
path(
    [(339.21, 38.2), (347.51, 38.2), (347.51, 36.8)],
    "D_FRONT+T_FRONT",
    0.42,
    face="front",
    note="bracket to the knob; on real units a little lower than drawn (38.44)",
)
say("MIN", 338.3, 342.4, 22.65, 24.65, "D_FRONT+T_FRONT", face="front", note="real units; drawn 1.57 high and 0.5 higher")
say("MAX", 353.15, 358.0, 22.6, 24.65, "D_FRONT+T_FRONT", face="front", note="real units; drawn 1.57 high and 0.5 higher")
path([(344.55, 24.67), (344.08, 23.88)], "D_FRONT+T_FRONT", 0.45, face="front", note="thin mark at MIN")
path([(350.63, 24.6), (351.08, 23.98)], "D_FRONT+T_FRONT", 0.95, face="front", note="thick mark at MAX")
P.brand([254.44, 26.01, 311.37, 35.83], "G9f", "maker logo", face="front")
# rear: white outlines with rounded corners, a filled white strip on top of each field, words dark on the strips and white elsewhere
P.print(
    "printed_frame",
    [101.56, 3.79, 118.94, 34.31],
    "S9r",
    face="rear",
    corner_r=1.22,
    line_mm=0.37,
    color=WHITE,
    note="frame of the computer socket",
)
P.print(
    "printed_frame",
    [121.24, 3.99, 204.3, 34.12],
    "S9r",
    face="rear",
    corner_r=2.08,
    line_mm=0.36,
    color=WHITE,
    note="frame SOURCES",
)
path(
    [(206.79, 4.2), (305.02, 4.2), (305.02, 43.79), (236.52, 43.79), (236.52, 33.9), (206.79, 33.9), (206.79, 4.2)],
    "S9r",
    0.43,
    face="rear",
    corner_r=2.08,
    note="frame OUTPUTS: one outline with a step; middle of the line, outer corners rounded 2.08, the inner corner at x 236.5, z 34 is sharp",
)
for x0, z0, x1, z1, r, what in (
    (101.56, 30.87, 118.94, 34.31, 1.22, "USB"),
    (121.24, 30.67, 145.75, 34.12, 2.08, "USB"),
    (145.95, 30.67, 170.02, 34.12, 0, "USB"),
    (170.22, 30.67, 204.3, 34.12, 2.08, "SD"),
    (206.57, 30.67, 236.5, 34.12, 2.08, "MAIN"),
    (236.3, 40.57, 305.24, 44.01, 2.08, "MAIN (BALANCED)"),
):
    P.print(
        "printed_fill",
        [x0, z0, x1, z1],
        "S9r",
        face="rear",
        color=WHITE,
        corner_r=0.1,
        **(dict(outer_top_corner_r=r) if r else {}),
        note=f"white strip behind the dark word {what}; it follows the rounded outer corners of the frame, the lower edge is straight"
        + ("; a dark hairline 0.2 mm wide parts it from the next strip" if 121 < x0 < 171 else ""),
    )
bar(145.6, 146.05, 8.15, 30.67, "S9r", face="rear", note="upright line between the fields USB and USB")
bar(169.95, 170.35, 8.15, 30.67, "S9r", face="rear", note="upright line between the fields USB and SD")
bar(236.3, 236.73, 8.15, 34.12, "S9r", face="rear", note="upright line between the fields MAIN and MAIN (BALANCED)")
bar(121.24, 204.3, 7.95, 8.33, "S9r", face="rear", note="line above the word SOURCES")
bar(206.57, 305.24, 7.92, 8.36, "S9r", face="rear", note="line above the word OUTPUTS")
for t, *b in (
    ("USB", 108.02, 112.4, 31.49, 33.61),
    ("USB", 131.3, 135.8, 31.3, 33.41),
    ("USB", 155.71, 160.21, 31.3, 33.41),
    ("SD", 185.76, 188.69, 31.3, 33.41),
    ("MAIN", 218.74, 224.57, 31.38, 33.41),
    ("MAIN (BALANCED)", 260.37, 281.18, 41.0, 43.31),
):
    say(t, *b, "S9r", face="rear", color=DARK, note="dark on the white header")
for t, *b in (
    ("SOURCES", 157.47, 168.15, 5.12, 7.24),
    ("OUTPUTS", 250.66, 261.35, 5.12, 7.24),
    ("L", 213.46, 214.51, 25.39, 27.43),
    ("R", 228.29, 229.62, 25.39, 27.43),
    ("L", 255.95, 257.12, 36.23, 38.54),
    ("R", 283.84, 285.33, 36.23, 38.54),
    ("DC IN", 73.44, 79.54, 28.13, 30.24),
):
    say(t, *b, "S9r", face="rear")
say("POWER", 57.35, 65.55, 24.06, 26.21, "D_REAR+T_REAR", face="rear")
say("19.0V", 79.35, 85.2, 7.6, 9.7, "REAR", face="rear")
say("3.42A", 67.7, 73.9, 7.6, 9.7, "REAR", face="rear")
say("CHARGING", 35.52, 47.26, 21.0, 23.0, "S9r", face="rear")
DCS = dict(face="rear", icon="direct current: a line over three dashes", note="between 19.0V and 3.42A")
bar(74.6, 78.65, 8.85, 9.3, "REAR", **DCS)
for x in (74.6, 76.08, 77.55):
    bar(x, round(x + 1.1, 2), 7.7, 8.15, "REAR", **DCS)
sign("laptop", 110.21, 26.9, "S9r", face="rear")
POL = dict(face="rear", icon="polarity: plus in the middle")
for u in (73.04, 79.97):
    path(
        [(round(u - 1.3, 2), 25.18), (u, 26.48), (round(u + 1.3, 2), 25.18), (u, 23.88), (round(u - 1.3, 2), 25.18)],
        "S9r",
        0.35,
        **POL,
    )
bar(72.36, 73.72, 25.03, 25.32, "S9r", **POL)
bar(72.92, 73.17, 24.52, 25.86, "S9r", **POL)
bar(79.26, 80.6, 25.03, 25.32, "S9r", **POL)
path(
    [
        (round(76.48 + 1.03 * math.cos(math.radians(a)), 2), round(25.17 + 1.03 * math.sin(math.radians(a)), 2))
        for a in range(-158, 159, 20)
    ],
    "S9r",
    0.33,
    **POL,
)
path([(74.35, 25.18), (76.3, 25.18)], "S9r", 0.29, **POL)
path([(77.6, 25.18), (78.65, 25.18)], "S9r", 0.29, **POL)
P.print("printed_dots", [75.98, 24.68, 76.96, 25.66], "S9r", points=[[76.47, 25.17]], dot_mm=0.98, color=WHITE, **POL)
P.brand([465.3, 24.5, 552.0, 39.5], "REAR", "maker logo", face="rear")
say(NAMES["rear"], 346.1, 453.4, 24.4, 35.1, "REAR", face="rear", note="thin wide-set capitals")
say("POWERED BY", 394.6, 411.8, 18.2, 20.4, "REAR", face="rear")
P.brand([346.5, 16.7, 393.4, 21.9], "REAR", "software name with its sign", face="rear")
# the holes of the grilles are no printing: listed here with their middles, so that every flat picture of the top and the front has them
for s_, (x0, x1) in dict(left=(6.55, 194.9), right=(371.1, 559.45)).items():
    P.print(
        "printed_dots",
        [x0, 232.45, x1, 283.86],
        "T_TOP+GE",
        points=GRILLE_HOLES[s_][0],
        dot_mm=1.3,
        color="#050506",
        note=f"NOT PRINTED: the holes of grille_{s_} seen from above, rows 0 to 31",
    )
    P.print(
        "printed_dots",
        [x0, 6.0, x1, 56.53],
        "T_FRONT",
        face="front",
        points=GRILLE_HOLES[s_][1],
        dot_mm=1.3,
        color="#050506",
        note=f"NOT PRINTED: the holes of grille_{s_} seen from the front, rows 32 to 62",
    )
# ends
for f in ("left", "right"):
    P.brand([93.0, 35.0, 191.6, 52.5], "D_END", "maker logo", face=f)

# ---- print on the jog plates: rings and ticks (the plate can stand at any angle) ---------------------------------------------
for x, jog in ((98.25, "deck_left.jog"), (98.25 + dx_, "deck_right.jog")):

    def band(r0, r1, src, colour, note):
        P.print(
            "printed_arc",
            [round(x - r1, 2), round(101.13 - r1, 2), round(x + r1, 2), round(101.13 + r1, 2)],
            src,
            centre=[round(x, 2), 101.13],
            r_outer=r1,
            arcs=[dict(a0=0, a1=360, w0=round(r1 - r0, 2), w1=round(r1 - r0, 2))],
            on=jog,
            color=colour,
            note=note,
        )

    band(63.5, 65.9, "V6", C["jog_edge"], "bright edge ring, not a light")
    band(28.2, 28.8, "U7", C["jog_edge"], "fine outer ring")
    band(19.4, 19.94, "V7", C["jog_edge"], "ring inside the ticks")
    for first, w, what in (
        (1.5, 1.33, "60 wide ticks, 3.15 degrees each"),
        (4.5, 0.455, "60 thin ticks between them, 1.08 degrees each"),
    ):
        P.print(
            "printed_dots",
            [round(x - 25.94, 2), round(101.13 - 25.94, 2), round(x + 25.94, 2), round(101.13 + 25.94, 2)],
            "V7",
            centre=[round(x, 2), 101.13],
            points=[],
            dot_mm=w,
            end_dashes=dict(angles_deg=[first + 6 * i for i in range(60)], r0=22.36, r1=25.94, w=w),
            on=jog,
            color=C["jog_edge"],
            note=what,
        )

# ==== SHAPES: every piece as bodies that Blender can build at once (the words are explained in SHAPES.md of the kit) ==========
# In a piece's own mm: x right, y toward the player (on a wall: down), z out of the level it stands on. The numbers repeat the measured
# size and dims. What no picture shows (depth behind a panel, walls, floors) is an estimate that only closes the body.
sin, cos = (lambda a: math.sin(math.radians(a))), (lambda a: math.cos(math.radians(a)))
S_, V_ = (lambda i, n: float(P.parts[i]["size"][n])), (lambda i, n: float(P.parts[i]["dims"][n]))
at_ = lambda *q: [round(float(a), 2) for a in q]
polar = lambda r, a, z=0.0: at_(r * sin(a), -r * cos(a), z)  # a point at angle a from the rear edge, clockwise
side = lambda pts, w, **k: dict(
    pts=[at_(*q) for q in pts], d=w, turn=90, **k
)  # outline seen from the end: [y, height], w wide along x
ring = lambda pts, **k: dict(rz=[at_(*q) for q in pts] + [at_(*pts[0])], **k)  # turned ring with a hole
cut = lambda **k: dict(k, cut=True)


def shape(id, *bodies, **kw):
    P.parts[id]["profile"] = dict(
        P.parts[id]["profile"]
        or dict(kind="solids", c="est" if kw.get("hidden") else "drw", src=next(iter(P.parts[id]["references"]))["source"]),
        solids=[b for g in bodies for b in (g if isinstance(g, list) else [g])],
    )


DARK_IN, WELL = "#050506", "#0b0b0c"

# case: a hollow shell with every opening; the walls are 1.9 mm thick
ox, oy, oz = (
    (lambda x: round(float(x) - 283.0, 2)),
    (lambda y: round(float(y) - 141.93, 2)),
    (lambda z: round(float(z) - 2.03, 2)),
)
PLAY_X = lambda x: 195.2 < x < 370.8


def openings(keep, mx, my, z0, deep):
    """cut-outs for the controls whose middle passes keep(x, y), in the axes of a plate whose middle is mx, my"""
    out = []
    for it in P.items:
        if it["face"] not in (None, "top") or it.get("points") or it.get("axis") or it["part"] == "jog_rim":
            continue
        x, y = (float(it[k]) for k in (("a", "b") if it["face"] else ("x", "y")))
        if not keep(x, y):
            continue
        q, slot = P.parts[it["part"]]["dims"], (it.get("kw") or {}).get("slot")
        if "opening_dia" in q:
            out.append(cut(cyl=at_(q["opening_dia"], deep), at=at_(x - mx, y - my, z0)))
        elif "opening_w" in q:
            out.append(
                cut(
                    box=at_(q["opening_w"], q["opening_d"], deep),
                    r=plain(q.get("opening_corner_r", 0.5)),
                    at=at_(x - mx, y - my, z0),
                )
            )
        if slot and "y0" in slot:
            out.append(
                cut(
                    box=at_(slot["w"], slot["y1"] - slot["y0"], deep),
                    r=0.3,
                    at=at_(slot["x"] - mx, (slot["y0"] + slot["y1"]) / 2 - my, z0),
                )
            )
        elif slot:
            out.append(
                cut(
                    box=at_(slot["x1"] - slot["x0"], slot["w"], deep),
                    r=0.3,
                    at=at_((slot["x0"] + slot["x1"]) / 2 - mx, slot["y"] - my, z0),
                )
            )
    return out


EDGE = [[-141.93, 0], [141.93, 0]] + arc(138.05) + arc(-138.15, -1)[::-1]
case = [
    dict(pts=[[ox(a), oz(b)] for a, b in OUT[:-1]], d=283.86, within=[side(EDGE, 580), dict(box=[566, 283.86, 60], r=2)]),
    cut(box=[580, 279.06, 16.07], at=[0, 0, -1]),
    cut(**side([[-139.4, 14.5], [139.4, 14.5], [138.4, 52.6], [-138.4, 52.6]], 560.2)),
]
case += [
    cut(box=[176.4, 279.0, 5], r=0.3, at=[0, 0.97, 53.4]),
    cut(**side([[140.83, -1], [150, -1], [150, 60], [136, 60], [136, 53.4]] + arc(138.05, r=1.35)[::-1], 176.4)),
]  # bed of the glass and the mixer plate
for m in (-1, 1):  # left and right side
    case += [
        cut(box=[188.75, 50.0, 5], at=[182.27 * m, 115.5, 53.5]),
        cut(
            pts=[
                [round(m * (182.27 + (100.73 - a) * 1.001), 2), round(oz(b) - (0.2 if b < 50 else -2), 2)]
                for a, b in [(6.55, 56.53)] + _g + [(194.9, 6.0), (194.9, 56.53)]
            ],
            d=2,
            at=[0, 141.93, 0],
            axis=[0, -0.0265, 0.99965],
        ),
    ]  # bed of the grille
    # sound openings behind the grille: a leaning wall in a scoop for the round driver, an upright wall in a recess for the square one
    u, n = 217.6 * m, (0, 0.6157, 0.788)
    case += [
        cut(box=[78, 6, 40], at=[u, 141, 14]),
        cut(xy=[[u - 12.5, 96.1], [u + 12.5, 96.1], [u + 39, 141], [u - 39, 141]], h=8, at=[0, 0, 49]),
        cut(box=[60.5, 6, 38], at=[135.4 * m, 141, 11.7]),
    ]
    case += [
        dict(box=[78, 56, 2], at=[u, 117.14, 34.49], axis=list(n)),
        dict(box=[60.5, 2, 38], at=[135.4 * m, 130.17, 11.7]),
    ] + [
        dict(xy=[[u + k * a, b] for a, b in ((12.5, 96.1), (39, 140), (41, 140), (14.5, 96.1))], h=38, at=[0, 0, 15.4])
        for k in (-1, 1)
    ]
    case += [
        cut(cyl=[40.9, 9], at=[u, 115.3, 32.1], axis=list(n)),
        cut(cyl=[40.5, 9], at=[135.4 * m, 126, 30.67], axis=[0, 1, 0]),
        cut(box=[8, 84.0, 24.37], at=[283 * m, -0.03, -1]),
    ]  # the last one: hand grip in the end wall
for x in (98.25, 98.25 + dx_):
    case += [
        cut(rz=[[0, 48], [79.28, 48], [79.28, 53.75], [80.03, 54.5], [80.03, 57], [0, 57]], at=[ox(x), oy(101.13), 0]),
        dict(rz=[[0, 48.6], [81.2, 48.6], [81.2, 52.7], [79.28, 52.7], [79.28, 50.5], [0, 50.5]], at=[ox(x), oy(101.13), 0]),
    ]
for x in (22.7, 22.7 + dx_):
    case.append(
        cut(rz=[[0, 50], [6.48, 50], [6.48, 53.7], [8.25, 54.3], [8.74, 54.5], [8.74, 57], [0, 57]], at=[ox(x), oy(159.7), 0])
    )  # dished ring of the SCRATCH key
case += (
    openings(lambda x, y: not PLAY_X(x), 283.0, 141.93, 50, 8)
    + openings(lambda x, y: PLAY_X(x) and y > 114.5, 283.0, 141.93, 50, 8)
    + [cut(box=[153, 96.5, 8], r=0.5, at=[ox(282.98), oy(58.92), 50])]
)
REAR_HOLE = dict(
    charging_led=(5.3,),
    xlr_male=(22.5,),
    rca_white=(9.0,),
    rca_red=(9.0,),
    sd_slot=(29.0, 6.1, 2.13),
    usb_a=(15.1, 7.6, 0.4),
    usb_b=(12.6, 11.31, 0.5),
    dc_jack=(10.0, 12.0, 0.8),
    power_button=(10.76,),
    rear_vent=(1.5, 8.45, 0.74),
    jack_635=(12.5,),
    jack_35=(8.5,),
    mic_knob=(13.4,),
)
for it in P.items:
    q = REAR_HOLE.get(it["part"])
    if not q:
        continue
    x, z, back = (it["a"], it["b"], it["face"] == "rear") if it["face"] else (it["x"], it["z"] + 4.225, True)
    at, axis = at_(ox(x), oy(4.5 if back else 278.5), oz(z)), [0, -1, 0] if back else [0, 1, 0]
    case.append(cut(cyl=[q[0], 8], at=at, axis=axis) if len(q) == 1 else cut(box=[q[0], q[1], 8], r=q[2], at=at, axis=axis))
shape("case", case)

# mixer plate with its openings, and what stands in it
shape(
    "mixer_plate",
    side(P.parts["mixer_plate"]["profile"]["pts"][:-1], 175.6, colour=C["plate"]),
    openings(lambda x, y: PLAY_X(x) and y > 114.5, 283.0, 199.18, 52, 5),
    [
        cut(cyl=[d, 5], at=at_(ox(x), 81.3, oz(z)), axis=[0, 1, 0])
        for d, x, z in ((10.9, 218.34, 30.3), (6.6, 233.67, 28.82), (10.9, 323.12, 30.26), (12.3, 347.59, 30.26))
    ],
)
SHEET = (
    [[-25.51, 49.4], [-25.51, 49.9], [-25.3, 50.35], [-24.73, 50.53]]
    + arc(21.82, h=48.08)[::-1]
    + [[25.6, 0], [25.2, 0]]
    + arc(21.82, r=2.05, h=48.08)
    + [[-24.7, 50.13], [-25.11, 49.9], [-25.11, 49.4]]
)
for i in ("grille_left", "grille_right"):
    shape(i, side(SHEET, 188.35, colour=C["grille"], within=dict(pts=P.parts[i]["profile"]["pts"][:-1], d=60)))
shape(
    "screen_glass",
    dict(box=[173.8, 111.1, 1.1], r=2, colour=C["glass"]),
    cut(box=[151.48, 94.96, 3], r=0.2, at=[0, 0, -1]),
    dict(box=[151.48, 94.96, 1.08], at=[0, 0, 0], colour="#101216", alpha=0.18),
)
shape("screen", dict(box=[151.48, 94.96, 0.1], at=[0, 0, -1.25], colour="#0b1020", glow=0.6))
shape(
    "fx_frame",
    dict(box=[20.03, 30.45, 1.3], r=0.3, at=[0, 0, -1.0], colour=C["plate"]),
    dict(box=[18.7, 28.0, 6.4], at=[0, 0, -6.4], colour=WELL),
    cut(inset=[[2.2, -7], [0, 0.1], [0, 1]], w=17.7, d=27.01, r=0.3),
)
shape(
    "meter",
    dict(box=[4.9, 35.9, 1.6], at=[0, 0, -1.6], colour=C["plate"]),
    cut(inset=[[1.5, -1.4], [0.1, 0], [0, 0.2]], w=4.9, d=35.9, r=0.2),
    [
        dict(box=[1.9, 4.9, 0.05], at=[0, -14 + 7 * i, -1.4], colour="#ffffff" if i == 0 else C["meter"], glow=1.0)
        for i in range(5)
    ],
)

# underside: a shallow tub with the hollow ends, the two hand grips and the screw wells
TUB = [
    (2.2, 17.1),
    (2.2, 15.25),
    (4.0, 14.48),
    (6.75, 12.71),
    (9.11, 10.68),
    (11.33, 8.32),
    (13.1, 5.57),
    (14.41, 2.69),
    (14.87, 2.16),
    (15.26, 2.03),
]
TUBI = [(4.2, 18.2), (4.2, 16.7), (7.9, 14.4), (10.5, 12.1), (12.9, 9.6), (14.8, 6.6), (16.2, 4.03)]
mir = lambda L: [at_(ox(a), oz(b)) for a, b in L] + [at_(-ox(a), oz(b)) for a, b in reversed(L)]
HULL = lambda: dict(
    pts=mir([(2.2, 40), (2.2, 15.25)] + TUB[2:]), d=279.0
)  # what stands in the hollow ends is trimmed by their curve
tray = [dict(pts=mir(TUB), d=279.0), cut(pts=mir(TUBI), d=275.0)]
WELLS = [
    (float(it["x"]), float(it["y"]), oz(it["z"]), w[2])
    for it, w in zip([it for it in P.items if it["part"] == "case_screw"], WELL_AT)
]
for m in (-1, 1):
    f = lambda L: [[round(m * (283 - a), 2), round(b - 141.93, 2)] for a, b in L]
    tray += [
        dict(xy=f([(2.2, 98.4), (45.3, 104.3), (45.3, 179.5), (2.2, 186.3)]), h=26.27, within=HULL()),
        cut(xy=f([(-3, 99.7), (43.3, 106.3), (43.3, 177.5), (-3, 185.1)]), h=25.27, at=[0, 0, -1]),
    ]
    tray += [
        dict(
            pts=[
                [round(m * (283 - a), 2), round(b - 2.03, 2)] for a, b in [(43.3, 2.03)] + GRIP[1:] + [(45.2, 26.3), (45.2, 2.03)]
            ],
            d=71.2,
            at=[0, -0.03, 0],
        )
    ]
    tray += [
        cut(box=[22.0, 1.7, 20], r=0.8, at=[round(m * (283 - 35.7), 2), round(108.6 + 3.244 * i - 141.93, 2), 7.67])
        for i in range(21)
    ]
    tray += [
        dict(box=[1.0, 71.2, 11.0], at=[round(m * (283 - 47.2), 2), -0.03, 2.0], colour="#3c3c3f")
    ]  # the lighter wall behind the slots
    tray += [
        dict(cyl=[2.0, 0.6], at=[round(m * (283 - a), 2), round(105.5 + 5.884 * k - 141.93, 2), 23.87])
        for a in (6.2, 11.2, 16.2)
        for k in range(13)
        if a != 11.2 or k not in (2, 10)
    ]
tray += [
    dict(
        cyl=[round(dia + 2.4, 2), round(z + 2 - (24.3 if z > 24 else 1), 2)],
        at=at_(ox(x), oy(y), 24.3 if z > 24 else 1),
        within=HULL(),
    )
    for x, y, z, dia in WELLS
] + [
    cut(
        rz=[
            [0, -2],
            [round(dia / 2 + 0.5, 2), -2],
            [round(dia / 2 + 0.5, 2), 0],
            [round(dia / 2, 2), 0.4],
            [round(dia / 2, 2), round(z, 2)],
            [0, round(z, 2)],
        ],
        at=at_(ox(x), oy(y), 0),
    )
    for x, y, z, dia in WELLS
]
shape("bottom_tray", tray, hidden=True)


def pan_head(id, colour):
    r, h = S_(id, "dia") / 2, S_(id, "h")
    c = V_(id, "cross_w") if "cross_w" in P.parts[id]["dims"] else 1.1 * r
    shape(
        id,
        dict(
            rz=[at_(*q) for q in ((0, 0), (r, 0), (r, 0.4 * h), (0.9 * r, 0.7 * h), (0.62 * r, 0.93 * h), (0, h))],
            colour=colour,
            metal=True,
        ),
        [cut(box=at_(a, b, h), at=at_(0, 0, 0.35 * h)) for a, b in ((c, 0.2 * c), (0.2 * c, c))],
    )


for i, q in (("case_screw", "#26262a"), ("speaker_screw", "#2a2a2d"), ("xlr_screw", "#2a2a2d")):
    pan_head(i, q)


# knobs: turned body, flutes with a flat floor, white rib
def flutes(r0, z0, r1, z1, floor, mouth, deep, over, places):
    """grooves with a flat floor and sloped flanks along the side of a knob: the floor runs from radius r0 at height z0 to r1 at z1 and on by
    over; floor = half its width, mouth = half the width of the groove at the distance deep above the floor"""
    n = math.hypot(r1 - r0, z1 - z0)
    u, v = (r1 - r0) / n, (z1 - z0) / n
    L = n + over
    r, z = r0 + u * L / 2, z0 + v * L / 2
    return [
        cut(
            pts=[[-floor, 0], [floor, 0], [mouth, deep], [-mouth, deep]],
            d=round(L, 2),
            at=polar(r, a, z),
            axis=[round(v * sin(a), 5), round(-v * cos(a), 5), round(-u, 5)],
        )
        for a in (360 / 11 * k for k in places)
    ]


for i, up, colour in (("knob_small", 1.0, C["knob"]), ("knob_eq", 1.5, C["knob_eq"]), ("knob_browse", 0.0, C["knob"])):
    h, rib = S_(i, "h"), i != "knob_browse"
    body = [dict(rz=[[0, -2], [5.93, -2]] + P.parts[i]["profile"]["rz"], colour=colour)] + flutes(
        5.0, 4.77 + up, 4.28, 16.3 + up, 0.34, 1.53, 1.0, 0.6, range(1 if rib else 0, 11)
    )
    if rib:
        body.append(
            side(
                [
                    (0.2, h - 0.5),
                    (0.2, h + 0.2),
                    (-0.2, h + 0.54),
                    (-4.3, h + 0.54),
                    (-4.8, h + 0.1),
                    (-5.0, h - 1.2),
                    (-5.33, 4.75 + up),
                    (-6.17, 2.6 + up),
                    (-6.2, 0),
                    (-5.6, 0),
                    (-5.6, 2.4 + up),
                    (-4.7, 4.5 + up),
                    (-4.3, h - 1.6),
                    (-3.6, h - 0.5),
                ],
                0.72,
                colour=C["pointer"],
            )
        )
    shape(i, body)
h = S_("knob_filter", "h")
shape(
    "knob_filter",
    dict(rz=[[0, -2], [8.97, -2]] + P.parts["knob_filter"]["profile"]["rz"], colour=C["knob"]),
    flutes(8.73, 4.65, 8.08, 16.6, 0.66, 1.57, 1.2, 0.8, range(1, 11)),
    dict(rz=[[0, h - 0.55], [6.4, h - 0.55], [6.4, h - 0.47], [0, h - 0.47]], colour="#4a4b4e", metal=True),
    side(
        [
            (0.75, h - 0.55),
            (0.75, h + 0.3),
            (-8.2, h + 0.3),
            (-8.8, h - 0.2),
            (-9.25, 1.5),
            (-9.25, 0),
            (-8.6, 0),
            (-8.6, 1.5),
            (-8.3, h - 1.6),
            (-7.2, h - 0.55),
        ],
        1.55,
        colour=C["pointer"],
    ),
)


# keys: body with a small bevel, the printed field on top
def key(id, colour, field=None, **k):
    h, b, foot = S_(id, "h"), V_(id, "top_bevel"), -1.5
    if "dia" in P.parts[id]["size"]:
        r = S_(id, "dia") / 2
        body = [
            dict(rz=[at_(*q) for q in ((0, foot), (r, foot), (r, 0), (V_(id, "top_dia") / 2, h), (0, h))], colour=colour, **k)
        ]
        if field:
            body.append(dict(cyl=[V_(id, "top_print_dia"), 0.03], at=at_(0, 0, h - 0.02), colour=field))
    else:
        body = [
            dict(
                inset=[[0, foot], [0, round(h - b, 2)], [round((S_(id, "w") - V_(id, "top_w")) / 2, 2), h]],
                w=S_(id, "w"),
                d=S_(id, "d"),
                r=S_(id, "corner_r"),
                colour=colour,
                **k,
            )
        ]
        if field:
            body.append(
                dict(box=[V_(id, "top_print_w"), V_(id, "top_print_d"), 0.03], r=0.6, at=at_(0, 0, h - 0.02), colour=field)
            )
    shape(id, body)


for i in ("key_sync", "key_transport"):
    key(i, C["gloss_key"])
key("key_shift", C["silver_key"], metal=True)
for i in ("key_mode", "pad", "key_fx", "key_scratch", "key_cue_phones"):
    key(i, C["key_top"])
for i in ("key_nav", "key_round_small", "key_icon"):
    key(i, C["dark_key"])

# toggles and fader caps
f = P.parts["fx_lever"]["profile"]
shape(
    "fx_lever",
    dict(pts=f["wide"], d=8, at=[0, -0.7, 0], round=0.5, colour=C["lever"], within=side(f["narrow"], 20, at=[0, -0.7, 0])),
)
shape("fx_drum", dict(cyl=[18.4, 15.5], at=[-7.75, 0, 9.2], axis=[1, 0, 0], colour=C["lever"]))
f = P.parts["fader_cap"]["profile"]
shape(
    "fader_cap",
    dict(pts=f["wide"][:-1], d=12, within=side(f["narrow"][:-1], 24), colour=C["cap"]),
    [cut(box=[5.4, 2.0, 1.4], at=[7.6 * m, 0, 15.92]) for m in (-1, 1)]
    + [cut(box=[1.2, 2.0, 18], at=[10.0 * m, 0, 0]) for m in (-1, 1)],
    [dict(box=[4.6, 1.1, 0.1], at=[7.1 * m, 0, 15.9], colour=C["pointer"]) for m in (-1, 1)]
    + [dict(box=[0.1, 1.1, 14.6], at=[9.42 * m, 0, 1.4], colour=C["pointer"]) for m in (-1, 1)],
)
shape(
    "pitch_cap",
    side(
        SADDLE[:-1],
        24,
        colour=C["cap"],
        within=dict(pts=[[-10.02, 1.5], [10.02, 1.5], [9.83, 11.0], [9.5, 11.7], [-9.5, 11.7], [-9.83, 11.0]], d=20),
    ),
    [cut(box=[5.4, 1.9, 1.4], at=[7.6 * m, 0, 11.26]) for m in (-1, 1)]
    + [cut(box=[1.2, 1.9, 13], at=[10.1 * m, 0, 0]) for m in (-1, 1)],
    [dict(box=[4.6, 1.1, 0.1], at=[7.1 * m, 0, 11.24], colour=C["pointer"]) for m in (-1, 1)]
    + [dict(box=[0.1, 1.1, 9.8], at=[9.52 * m, 0, 1.7], colour=C["pointer"]) for m in (-1, 1)],
)


# jog wheel: the ring with 27 raised drops; each is a round bar of 5.3 mm radius that follows the measured ridge and dips into the wall
def bump_bar(a, p, q, over):
    """a round bar of the measured cross radius whose outermost line runs from ridge point p to q (radius, height), at angle a"""
    n = math.dist(p, q)
    u = ((q[0] - p[0]) / n, (q[1] - p[1]) / n)
    o = (abs(u[1]), u[0] * (1 if u[1] < 0 else -1))
    return dict(
        cyl=[10.6, round(n + over, 2)],
        at=polar(p[0] - 5.3 * o[0], a, p[1] - 5.3 * o[1]),
        axis=[round(u[0] * sin(a), 5), round(-u[0] * cos(a), 5), round(u[1], 5)],
        colour=C["jog_rim"],
    )


shape(
    "jog_rim",
    dict(rz=[[0, -3.5]] + RIM + [[65.9, 13.15], [0, 13.15]], colour=C["jog_rim"]),
    [
        bump_bar(270 + 360 / 27 * k, p, q, o)
        for k in range(27)
        for p, q, o in (((72.55, 5.17), (69.1, 10.4), 1.6), ((72.55, 5.17), (74.6, 0), 1.7))
    ],
)

# speaker drivers: height 0 is the front of the frame, everything behind it is negative
lug = [(s, t) for s in (-1, 1) for t in (-1, 1)]
roll = lambda a, b, z, up: ring(
    [(a, z), (b, z)] + [((a + b) / 2 + (b - a) / 2 * cos(q), z + up * sin(q)) for q in range(0, 181, 20)], colour="#1c1c1d"
)
shape(
    "speaker_round",
    ring([(18.2, -2.9), (23.25, -2.9), (23.25, 0), (19.7, 0), (19.7, -0.6), (18.2, -0.6)], colour="#151516"),
    [dict(cyl=[6.4, 2.9], at=[17.1 * s, 17.1 * t, -2.9], colour="#151516") for s, t in lug],
    [cut(cyl=[2.9, 6], at=[17.1 * s, 17.1 * t, -4]) for s, t in lug],
    roll(12.7, 18.2, -0.7, 2.0),
    dict(rz=[[0, -1.4], [12.9, -1.4], [12.9, -1.0], [0, -1.0]], colour="#19191b"),
    dict(rz=[[0, -12], [13.5, -12], [18.2, -2.9], [0, -2.9]], colour="#101011"),
    dict(cyl=[27, 6], at=[0, 0, -17.9], colour="#3a3a3c", metal=True),
)
shape(
    "speaker_square",
    dict(box=[42.8, 42.8, 2.9], r=3.2, at=[0, 0, -2.9], colour="#151516"),
    cut(cyl=[36.4, 5], at=[0, 0, -4]),
    [cut(cyl=[5.4, 3], at=[17.45 * s, 17.45 * t, -1.4]) for s, t in lug],
    roll(12.6, 18.3, -0.7, 2.0),
    dict(rz=[[0, -1.0], [12.7, -1.0], [12.35, 1.6], [0, 1.6]], colour="#19191b"),
    dict(cyl=[34, 8], at=[0, 0, -10.9], colour="#101011"),
    dict(cyl=[26, 2], at=[0, 0, -12.4], colour="#3a3a3c", metal=True),
)


# front and rear parts: height 0 is the face of the wall, y runs down
def jack(id, r, bevel, hole, out, nut):
    shape(
        id,
        ring(
            [(hole, -3), (r, -3), (r, out - 0.2), (r - 0.2, out), (bevel + 0.2, out), (bevel, out - 0.2), (hole, -0.6)],
            colour=nut,
            metal=True,
        ),
        dict(rz=at__([(0, -14), (r - 0.4, -14), (r - 0.4, -3), (hole, -3), (hole, -13.6), (0, -13.6)]), colour=DARK_IN),
    )


at__ = lambda L: [at_(*q) for q in L]
jack("jack_35", 3.21, 2.2, 1.8, 0.65, C["nickel"])
shape(
    "jack_635",
    ring([(4.5, -3), (5.37, -3), (5.37, 0.25), (5.28, 0.41), (5.12, 0.5), (4.5, 0.5)], colour="#141415"),
    ring([(3.2, -0.7), (4.52, -0.7), (4.52, 0.45), (4.44, 0.55), (4.3, 0.52), (3.2, -0.4)], colour=C["nickel"], metal=True),
    dict(
        rz=at__([(0, -14), (4.97, -14), (4.97, -3), (4.52, -3), (4.52, -0.7), (3.2, -0.7), (3.2, -13.6), (0, -13.6)]),
        colour=DARK_IN,
    ),
)
shape(
    "mic_knob",
    dict(rz=[[0, -3], [5.24, -3]] + P.parts["mic_knob"]["profile"]["rz"], colour=C["knob"]),
    side([(-1.18, 6.5), (-1.18, 6.7), (-4.28, 6.7), (-5.3, 5.62), (-5.15, 5.45), (-4.2, 6.5)], 0.92, colour=C["pointer"]),
    ring([(5.3, -1.6), (6.15, -1.6), (6.15, -1.4), (5.3, -1.4)], colour=DARK_IN),
)
shape(
    "xlr_male",
    ring([(8.2, -12), (11.01, -12), (11.01, 0), (10.8, 0.2), (8.5, 0.2), (8.2, -0.1)], colour="#121213"),
    cut(cyl=[2.2, 12.4], at=[5.87, -5.87, -12]),
    dict(cyl=[17.4, 1.5], at=[0, 0, -13], colour="#0a0a0b"),
    dict(box=[2.6, 2.3, 9], at=[-0.7, 6.25, -12], colour="#050505"),
    dict(box=[1.5, 1.1, 9.1], at=[-0.6, 6.9, -12], colour="#b9b7b0", metal=True),
    [
        dict(rz=[[0, -12], [1.2, -12], [1.2, -3.0], [0.9, -2.5], [0, -2.4]], at=[a, b, 0], colour=C["gold"], metal=True)
        for a, b in ((-4.06, 0), (4.06, 0), (0, 3.95))
    ],
)
for i, q in (("rca_white", "#e8e8e8"), ("rca_red", "#c8202a")):
    shape(
        i,
        ring(
            [(3.15, -3), (4.32, -3), (4.32, 4.4), (4.2, 4.85), (3.85, 5.15), (3.45, 5.3), (3.15, 5.15)],
            colour=C["gold"],
            metal=True,
        ),
        ring([(2.04, -3), (3.15, -3), (3.15, 4.5), (2.04, 4.5)], colour=q),
        dict(cyl=[4.1, 0.5], at=[0, 0, -3], colour=DARK_IN),
    )
shape(
    "sd_slot",
    dict(box=[28.99, 6.1, 3], r=2.13, at=[0, 0, -3], colour=C["case"]),
    cut(inset=[[1.55, -1.5], [0, 0.02]], w=28.99, d=6.1, r=2.13),
    cut(box=[24.96, 3.0, 9], r=0.3, at=[0, 0, -8]),
    dict(box=[26, 4, 0.5], at=[0, 0, -9], colour=DARK_IN),
)
shape(
    "usb_a",
    dict(inset=[[0.55, -9.5], [0.55, -1.5], [0.1, -0.55], [0, -0.5]], w=14.15, d=6.6, r=1.2, colour="#a9a7a0", metal=True),
    cut(inset=[[0.82, -9.2], [0.82, -1.6], [0.4, -0.5], [0.35, 0.1]], w=14.15, d=6.6, r=1.0),
    dict(box=[12.4, 4.9, 0.2], at=[0, 0, -9.2], colour=DARK_IN),
    dict(box=[11.1, 1.84, 8.1], r=0.32, at=[0, -0.98, -9.18], colour="#141416"),
    [dict(box=[2.0, 0.5, 3.0], r=0.2, at=[2.95 * m, 2.1, -5.2], colour="#a9a7a0", metal=True) for m in (-1, 1)],
)
H_B, H_M = [[-4.225, 3.89], [4.225, 3.89], [4.225, -2.26], [2.595, -3.89], [-2.595, -3.89], [-4.225, -2.26]], [
    [-4.95, 4.35],
    [4.95, 4.35],
    [4.95, -2.1],
    [2.95, -4.1],
    [-2.95, -4.1],
    [-4.95, -2.1],
]
shape(
    "usb_b",
    dict(box=[11.7, 10.9, 9.0], r=0.6, at=[0, 0, -9.9], colour="#a9a7a0", metal=True),
    cut(xy=H_M, h=8.7, at=[0, 0, -9.6]),
    dict(xy=H_M, holes=[H_B], h=8.3, at=[0, 0, -9.6], colour="#141416"),
    dict(box=[8.3, 7.6, 0.2], at=[0, 0, -9.6], colour=DARK_IN),
    dict(box=[5.6, 3.18, 8.0], r=0.2, at=[0, -0.8, -9.58], colour="#141416"),
)
shape(
    "dc_jack",
    dict(box=[9.63, 11.66, 9], r=0.7, at=[0, 0, -9.1], colour="#0d0d0e"),
    cut(cyl=[6.26, 8.6], at=[0, -1.02, -8.6]),
    dict(rz=[[0, -8.6], [1.0, -8.6], [1.0, -1.4], [0.7, -1.0], [0, -1.0]], at=[0, -1.02, 0], colour="#c4c6c9", metal=True),
)
arch = [[-4.575, 3.5], [4.575, 3.5]] + [at_(4.575 * cos(q), -4.64 - 4.575 * sin(q)) for q in range(0, 181, 15)]
shape(
    "restraint_clamp",
    dict(xy=arch, h=1.4, at=[0, 0, -0.4], colour="#111112", metal=True),
    side(
        [(3.07, 0), (3.07, 3.0), (3.5, 4.2), (4.6, 4.7), (7.8, 4.7), (8.8, 4.2), (9.21, 3.2), (9.21, 0)],
        9.15,
        colour="#111112",
        metal=True,
    ),
    cut(pts=[[4.07, -0.1], [4.07, 2.9], [4.9, 3.7], [7.5, 3.7], [8.21, 3.0], [8.21, -0.1]], d=12, turn=90),
    hidden=True,
)
shape(
    "restraint_screw",
    dict(rz=[[0, 0], [4.0, 0], [4.0, 5.7], [3.48, 6.2], [0, 6.2]], colour=C["nickel"], metal=True),
    [cut(cyl=[0.5, 8], at=polar(4.12, 360 / 42 * k, -1)) for k in range(42)],
    dict(cyl=[4.0, 4.3], at=[0, 0, -4.3], colour=C["steel"], metal=True),
)
shape(
    "power_button",
    dict(rz=[[0, -3], [4.64, -3]] + P.parts["power_button"]["profile"]["rz"], colour="#c3c5c8", metal=True),
    cut(
        xy=at__(
            [(2.0 * sin(a), -2.0 * cos(a)) for a in range(35, 326, 10)]
            + [(1.62 * sin(a), -1.62 * cos(a)) for a in range(325, 34, -10)]
        ),
        h=1,
        at=[0, 0, 5.25],
    ),
    cut(box=[0.43, 2.3, 1], r=0.21, at=[0, -1.25, 5.25]),
)
shape(
    "charging_led",
    dict(rz=[[0, -6], [2.45, -6], [2.45, 0], [2.2, 0.45], [1.4, 0.7], [0, 0.8]], colour=C["red"], glow=0.8),
    ring([(2.45, -1.5), (2.75, -1.5), (2.75, -0.4), (2.45, -0.4)], colour=DARK_IN),
)
shape("rear_vent", dict(box=[1.5, 8.45, 0.2], r=0.74, at=[0, 0, -2.2], colour=DARK_IN))

# the walls lean in: whatever hangs in a wall sits deeper by behind(z). Pieces that the plan shows (RCA, power button, clamp and its screw) keep their drawn y
for i, z in dict(
    xlr_male=23.45,
    sd_slot=12.48,
    usb_a=15.0,
    usb_b=16.42,
    dc_jack=16.59,
    charging_led=14.1,
    jack_635=30.3,
    jack_35=28.82,
    mic_knob=30.26,
).items():
    for b in P.parts[i]["profile"]["solids"]:
        a = b.get("at") or [0, 0, 0]
        b["at"] = [a[0], a[1], round(a[2] - behind(z), 2)]

# every print says how high it lies above the top face: 0.01 on the panel, the height of the key or plate it stands on
_keys = [it for it in P.items if it["face"] == "top" and P.parts[it["part"]]["kind"] in ("button", "pad")]
for q in P.prints["top"]:
    if str(q.get("on")).endswith(".jog"):
        q["level"] = 14.15
    elif q.get("on"):
        x, y = (q["rect"][0] + q["rect"][2]) / 2, (q["rect"][1] + q["rect"][3]) / 2
        it = min(_keys, key=lambda it: math.hypot(float(it["a"]) - x, float(it["b"]) - y))
        q["on"], q["level"] = it["id"], float(P.parts[it["part"]]["size"]["h"])
    else:
        q["level"] = 0.01

# ---- gaps, brief, cameras ------------------------------------------------------------------------------------------------
WHEEL = "https://instrumentalparts.com/wheel-plate-numark-np311mar280/"
P.spare(
    "jog_plate",
    "NP311MAR280",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/778815/116909/NP311MAR280__20528.1680026860.png?c=2",
    WHEEL,
    "jog wheel plate on its own; the page says it fits the Mixstream Pro and the Pro Go",
)
P.spare(
    "jog_plate",
    "NP311MAR280",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/500x659/products/778815/116908/NP311MAR280_2__16990.1680026859.png?c=2",
    WHEEL,
    "jog wheel plate, second picture",
)
P.spare(
    ["screen", "screen_glass"],
    "OTUMOH9522MD-T",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/778937/116496/0TUM0H9522MD-T__35613.1664310961.png?c=2",
    "https://instrumentalparts.com/7-inch-ctp-tft-assembly-lcd-display-otumoh9522md-t/",
    "7 inch touch glass and display in one piece; the shop lists it for the Pro Go",
)
# this unit's own pictures first: every piece that a picture of the Pro Go shows
OWN = dict(
    case=[
        ("ANGLES", "top, front and right end"),
        ("MTOP", "used unit from above: metallic grey"),
        ("MDECK", "sparkle of the paint close up"),
        ("DBACK", "rear wall and edge"),
    ],
    bottom_tray=[("CSPK", "lower left corner with the hollow end")],
    mixer_plate=[("BEACH", "hairlines and edges close up"), ("CMIX", "plate from above")],
    grille_left=[("MDECK", "round holes, close up"), ("CSPK", "left grille; the render draws the holes six-sided")],
    grille_right=[("ANGLES", "right grille"), ("DSPK", "right grille from above")],
    screen_glass=[("BEACH", "glass at an angle"), ("DSCREEN", "glass close up"), ("CSCREEN", "from above")],
    knob_small=[("BEACH", "LEVEL knobs close up"), ("MDECK", "LEVEL knob")],
    knob_eq=[("BEACH", "grey knobs close up"), ("MDECK", "grey knobs close up")],
    knob_browse=[("BEACH", "close up"), ("CMIX", "from above")],
    knob_filter=[("BEACH", "both knobs close up"), ("DSCREEN", "left knob")],
    key_nav=[("BEACH", "BACK and VIEW close up"), ("MTOP", "from above")],
    key_round_small=[("BEACH", "LOAD keys close up"), ("MDECK", "PITCH BEND keys close up")],
    key_icon=[("BEACH", "both keys close up"), ("DSCREEN", "LIGHTING key")],
    fader_cap=[("BEACH", "channel caps close up"), ("MDECK", "all three caps")],
    pitch_cap=[("MDECK", "saddle close up"), ("MTOP", "from above")],
    fx_frame=[("BEACH", "frame close up")],
    jog_rim=[("MDECK", "rim and raised drops close up"), ("ANGLES", "both wheels"), ("CDECK", "from above")],
    xlr_male=[("CREAR", "both sockets"), ("DBACK", "both sockets")],
    rca_white=[("CREAR", "both sockets")],
    rca_red=[("CREAR", "both sockets")],
    sd_slot=[("CREAR", "slot")],
    usb_a=[("CREAR", "both sockets")],
    usb_b=[("CREAR", "socket")],
    dc_jack=[("CREAR", "socket")],
    restraint_clamp=[("CREAR", "clamp")],
    restraint_screw=[("CREAR", "silver screw")],
    power_button=[("CREAR", "button"), ("DCHARGE", "button beside the lamp")],
    rear_vent=[("CREAR", "slots"), ("DBACK", "slots")],
    jack_35=[("FRONT", "straight on")],
    jack_635=[("FRONT", "straight on")],
    foot=[("FRONT", "feet from the front")],
    screen=[("CSCREEN", "lit")],
)
for id, q in OWN.items():
    P.parts[id]["references"] = [P.ref(r) for r in q] + P.parts[id]["references"]
# heights that come from the drawing or from the sister units, read again on four solved pictures of this unit (rays of one mark meet within 0.1 mm)
for what, taken, seen_ in (
    ("BACK and VIEW", 1.77, 1.90),
    ("ECHO, FLNGR, DELAY, PHSR", 2.3, 2.40),
    ("CUE and PLAY", 2.03, 1.97),
    ("SYNC", 2.2, 1.96),
    ("mode keys", 2.3, 2.42),
    ("LOAD", 1.44, 1.47),
    ("headphone keys", 1.44, 1.50),
    ("LIGHTING and control centre", 1.71, 1.88),
    ("SCRATCH", 1.7, 1.62),
    ("jog plate", 14.15, 14.37),
):
    P.check(
        f"height above the panel, {what}: taken over, against the same mark in four solved pictures",
        taken,
        seen_,
        "ANGLE",
        15 if taken < 3 else 3,
    )
P.gaps = [
    "bottom: no picture of the underside of a Pro Go was found: tray, hand grips, screws, feet and labels are taken from studio photos of the sister units (Mixstream Pro and Pro+). The Pro Go has a battery inside, so its label texts and screw places may differ.",
    "No straight picture of the left or right end of a Pro Go was found: the grips come from the sister units. The three-quarter pictures and a photo in blue light show the same outline.",
    "inside: the battery, its size and its place were not found; no service manual is public.",
    "front: only the maker's straight pictures show the front of the Pro Go; the jacks were measured on real sister units.",
    "The weight of 3.68 kg stands in the common guide for all three models; whether it is right for the Pro Go with its battery is not known.",
    "The maker's renders of the Pro Go show SYNC, CUE and PLAY in brushed metal; the three real units seen close up are gloss black.",
    "The colours are read off photos in different light: the metallic grey runs from #535358 in room light to #77787c in daylight.",
    "CHARGING lamp: height above the desk 14.1 mm from pictures; the drawing shows only its upper edge at 17.7 mm.",
]
P.brief = dict(
    summary="Two-deck standalone player and mixer in metallic dark grey with a battery: 7 inch touchscreen, two 155 mm jog wheels with raised finger bumps, brushed mixer plate, black keys that light blue, green and warm white, and a speaker pair behind a bent grille on each side.",
    start_from="The Mixstream Pro build: same case, layout, knobs, keys, jogs and sockets. Change: every black surface to metallic grey, keys to solid black with lit letters only, pads with one thin lit frame line, FX levers and drums to gloss black, meters to one white and four blue windows, longer names on top and rear, 19.0V 3.42A, CHARGING lamp.",
    new_shapes=[
        "Pads: black body with a clear line 0.9 mm wide, 1.2 mm inside the edge, that lights like a picture frame.",
        "Red lamp dome 4.9 mm wide in the rear wall under the word CHARGING.",
        "Metallic paint with a fine light sparkle on case, walls and ends.",
        "Perforated grille bent over the front edge.",
        "Jog wheel with 27 raised drops and a gloss black plate.",
    ],
)
P.play = [
    "The charging lamp is red while the power pack charges the battery and goes dark when it is full; the unit also plays without a cable.",
    "Touchscreen: library, waveforms, settings. BROWSE turns through lists, LOAD 1 and 2 put a track on a deck.",
    "SCRATCH: jog plate scratches (smart or normal) or only nudges; the word is lit when it is on.",
    "SYNC and CUE light blue, PLAY green. SHIFT gives the functions printed in red.",
    "CUE, SAVED LOOP, AUTO LOOP, ROLL choose what the four pads do; the chosen word is lit.",
    "PITCH fader with PITCH BEND keys: tempo.",
    "LEVEL, TREBLE, MID, BASS, FILTER and a channel fader for each channel, crossfader between them.",
    "FX SELECT picks one effect; the lever holds it when pushed away and springs back when pulled.",
    "LIGHTING starts the light show; the gear key opens the control centre.",
    "MAIN and SPEAKER set the outputs and the built-in speakers on their own; MIX and VOLUME are for headphones.",
]
P.flat_file(
    "TOP", "work/flat.json", note="scale from the printed words; keys and knobs shift a little outward because they stand higher"
)
MARKS = "solved from printed words: each word of the straight picture was found again in this one by matching; every mark was left out once as the test"
for key, f in (
    ("ANGLE", "angle"),
    ("ANGLES", "angles"),
    ("ANGLEL", "anglel"),
    ("ANGLEW", "anglew"),
    ("BEACH", "beach"),
    ("MDECK", "mdeck"),
):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(key, f"work/cam-{f}.json", note=MARKS)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
